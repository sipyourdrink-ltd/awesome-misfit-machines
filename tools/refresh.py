"""Refresh the live directory from public repository metadata.

Editorial entries are immutable inputs. The job evaluates fresh additions
without executing or following links from repository content.
"""

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib import error, parse, request

ROOT = Path(__file__).resolve().parents[1]
USER = "chernistry"
ORG = "sipyourdrink-ltd"
OWNERS = {USER, ORG}
API = "https://api.github.com"

TOPIC_SECTIONS = {
    "Architecture & Developer Tools": "Build and test software",
    "Coding Agents & Harnesses": "Build and test software",
    "AI Agent Protocols & Tooling": "Connect tools to agents",
    "Agent Governance & Security": "Review agent actions",
    "MCP, Grounded RAG & Data": "Find and check data",
    "LLM Gateways & Inference": "Run and compare models",
    "Infra, Observability & Edge": "Operate services",
    "Media": "Make radio and explore recordings",
    "Careers & Networking": "Organize work and find people",
    "OSINT, Recon & Dev Craft": "Build and test software",
}

# Existing editorial exclusions are retained without copying their names into
# the published refresh source.
WITHHELD_HASHES = {
    "0120e4fa0757baf23d389f184b3f26bc24a62134e74c4ee8e7e2d3f5696d2130",
    "0bf9722a9e6f1d617b972dd31eea8e1b0bc5715b652c2cb8bf72d8cc145a1f6d",
    "30d8a314fa4fbf0cb9d2f78e3751091a6c4749fba801faf9bbd2f09a4f9ec332",
    "6f93fd616b3da79e5eda352887237d7dbf6c381ff7bd7b2b20d92ff71f1cb704",
    "743f92f0574e7b335b6e7b06935521abea7d6a426440999eb7e5ff8fc26571a0",
    "b158afc1921e2847719234f635757f7c87a68a71944ac17824e5ca94518a4164",
    "b6f3980d6e038b11c86100eb41a391f50997f534a5a4e23206fe3d9416eda203",
    "b8026c2a12555d5d88d79414c20514de4b9950b6bc0c80af4b81f6718160bd48",
    "b9a53183d5fe3c85ed93cb368096dee04c88e7d87cd34e864048a543682a7273",
}
SUPPORT_NAMES = {
    USER, ORG, ".github", "legal", "awesome-misfit-machines",
    "homebrew-tap", "staged-recipes", "trace-registry-mirror",
}
REPOSITORY_NAME = re.compile(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+\Z")
SUPPORT_SUFFIX = re.compile(r"(?:^|-)(?:landing|mirror|tap|feedstock|profile)$")
REVIEW_ONLY = re.compile(
    r"\b(?:osint|recon(?:naissance)?|exploit(?:s|ation)?|offensive|"
    r"penetration testing|pentest(?:ing)?|red team|vulnerability scanner|"
    r"credential(?:s| harvesting| theft)?|password cracking|phishing|"
    r"malware|keylogg(?:er|ing)|spyware|session theft|"
    r"bypass|doxx?ing|surveillance|anonymity|account enumeration|"
    r"cookie transfer|token steal(?:er|ing)|social engineering)\b", re.I
)
SENSITIVE_METADATA = re.compile(
    r"(?i)\b(?:api[_ -]?key|password|private[_ -]?key|access[_ -]?token|"
    r"bearer\s+[\w.-]+|gh[pousr]_[A-Za-z0-9]{12,}|github_pat_[A-Za-z0-9_]{12,}|"
    r"sk-[A-Za-z0-9_-]{12,}|AKIA[A-Z0-9]{16})\b"
)
URL = re.compile(r"(?i)(?:https?://|ftp://|www\.)\S+")
EMAIL = re.compile(r"\b[^\s@]+@[^\s@]+\.[A-Za-z]{2,}\b")

# Specific project purposes precede broader ones. These labels mirror the
# human-maintained sections rather than dividing projects by popularity.
RULES = [
    (r"\b(?:mcp|model context protocol)\b", "MCP, Grounded RAG & Data", "Connect tools to agents"),
    (r"\b(?:radio|broadcast|playout|audio|music|recordings?|discography|podcasts?)\b",
     "Media", "Make radio and explore recordings"),
    (r"\b(?:job search|career|resume|cv builder|recruit\w*|networking)\b",
     "Careers & Networking", "Organize work and find people"),
    (r"\b(?:governance|attestation|audit trail|policy enforcement|verification receipts?|provenance)\b",
     "Agent Governance & Security", "Review agent actions"),
    (r"\b(?:coding agents?|code review|developer agent|agentic coding|terminal agent)\b",
     "Coding Agents & Harnesses", "Build and test software"),
    (r"\b(?:rag|retrieval|embeddings?|vector search|vector database|"
     r"document processing|pdf|ocr|data quality|spreadsheet|data analysis|knowledge graph)\b",
     "MCP, Grounded RAG & Data", "Find and check data"),
    (r"\b(?:llm|large language models?|model serving|model inference|model evaluation|"
     r"inference|llm gateway|language model|model benchmark)\b",
     "LLM Gateways & Inference", "Run and compare models"),
    (r"\b(?:monitoring|observability|infrastructure|self hosting|self hosted|"
     r"cloud native|deployment|kubernetes|devops|reverse proxy|load balanc\w*)\b",
     "Infra, Observability & Edge", "Operate services"),
    (r"\b(?:ai agents?|agent protocol|agent orchestration|multi agent|agent workflow)\b",
     "AI Agent Protocols & Tooling", "Connect tools to agents"),
    (r"\b(?:developer tools?|programming|code editor|software development|"
     r"testing framework|browser testing|test automation|compiler|cli|"
     r"command line|sdk|library|framework|build tool|git worktree)\b",
     "Architecture & Developer Tools", "Build and test software"),
    (r"\b(?:project management|productivity|task management|workflow planning)\b",
     "Careers & Networking", "Organize work and find people"),
]
RULES = [(re.compile(pattern, re.I), topic, section) for pattern, topic, section in RULES]


class FetchError(RuntimeError):
    """A critical public source could not be read completely."""

    def __init__(self, message, *, status=None, rate_limited=False):
        super().__init__(message)
        self.status = status
        self.rate_limited = rate_limited


class SameHostRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = parse.urlsplit(newurl)
        if target.scheme != "https" or target.netloc != "api.github.com":
            raise FetchError("GitHub API attempted an unexpected redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class GitHub:
    def __init__(self, token=None, opener=None):
        self.token = token
        self.opener = opener or request.build_opener(SameHostRedirect())

    def fetch(self, path, payload=None):
        if not path.startswith("/") or path.startswith("//"):
            raise FetchError("Invalid GitHub API path")
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "awesome-misfit-machines-refresh",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        data = None
        if payload is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(payload).encode("utf-8")
        try:
            with self.opener.open(request.Request(API + path, data=data, headers=headers), timeout=25) as response:
                return json.load(response)
        except (error.URLError, TimeoutError, OSError, ValueError) as exc:
            # Repository descriptions, access details, and raw API error bodies
            # are deliberately omitted from workflow logs.
            code = getattr(exc, "code", None)
            response_headers = getattr(exc, "headers", {}) or {}
            rate_limited = code == 429 or response_headers.get("X-RateLimit-Remaining") == "0" or bool(
                response_headers.get("Retry-After")
            )
            raise FetchError(
                "GitHub API request failed" + (f" (HTTP {code})" if code else ""),
                status=code, rate_limited=rate_limited,
            ) from None

    def paginated_repos(self, path, params=None):
        seen = set()
        repos = []
        for page in range(1, 201):
            query = parse.urlencode({**(params or {}), "per_page": 100, "page": page})
            batch = self.fetch(f"{path}?{query}")
            if not isinstance(batch, list) or len(batch) > 100:
                raise FetchError("Unexpected repository pagination response")
            for repo in batch:
                if not isinstance(repo, dict) or not isinstance(repo.get("id"), int):
                    raise FetchError("Repository identity missing")
                if repo["id"] in seen:
                    raise FetchError("Repository pagination changed during refresh")
                seen.add(repo["id"])
            repos.extend(batch)
            if len(batch) < 100:
                return repos
        raise FetchError("Repository pagination exceeded the refresh limit")

    def graphql(self, query, variables=None):
        result = self.fetch("/graphql", {"query": query, "variables": variables or {}})
        if not isinstance(result, dict) or result.get("errors") or not result.get("data"):
            raise FetchError("Public list GraphQL query unavailable")
        return result["data"]

    def graph_pages(self, query, variables, get_connection):
        cursor = None
        seen = set()
        for _ in range(201):
            data = self.graphql(query, {**variables, "after": cursor})
            connection = get_connection(data)
            yield from connection["nodes"]
            info = connection["pageInfo"]
            if not info["hasNextPage"]:
                return
            cursor = info.get("endCursor")
            if not cursor or cursor in seen:
                raise FetchError("Public list pagination did not advance")
            seen.add(cursor)
        raise FetchError("Public list pagination exceeded the refresh limit")

    def public_list_memberships(self):
        # Obtain public list IDs first; do not request or record private names.
        lists_query = """
        query($after:String) {
          user(login:"chernistry") {
            lists(first:100,after:$after) {
              nodes { id isPrivate }
              pageInfo { hasNextPage endCursor }
            }
          }
        }
        """
        names_query = """
        query($id:ID!) {
          node(id:$id) { ... on UserList { name isPrivate } }
        }
        """
        items_query = """
        query($id:ID!,$after:String) {
          node(id:$id) {
            ... on UserList {
              isPrivate
              items(first:100,after:$after) {
                nodes { ... on Repository { nameWithOwner isPrivate } }
                pageInfo { hasNextPage endCursor }
              }
            }
          }
        }
        """

        def public_items(data):
            node = data["node"]
            if node["isPrivate"] is not False:
                raise FetchError("List visibility changed during refresh")
            return node["items"]

        memberships = {}
        for entry in self.graph_pages(lists_query, {}, lambda data: data["user"]["lists"]):
            if entry["isPrivate"] is not False:
                continue
            public_list = self.graphql(names_query, {"id": entry["id"]})["node"]
            if public_list["isPrivate"] is not False or public_list["name"] not in TOPIC_SECTIONS:
                continue
            public_name = public_list["name"]
            for item in self.graph_pages(items_query, {"id": entry["id"]}, public_items):
                if item and item.get("isPrivate") is False:
                    name = item.get("nameWithOwner", "")
                    if REPOSITORY_NAME.fullmatch(name):
                        memberships.setdefault(name.casefold(), []).append(public_name)
        return memberships

    def collect(self):
        # All three REST inventories are mandatory. A transient error cannot
        # produce a smaller, misleading published catalog.
        def rest_inventories(client):
            return (
                client.paginated_repos(f"/users/{USER}/starred"),
                client.paginated_repos(f"/users/{USER}/repos", {"type": "owner"}),
                client.paginated_repos(f"/orgs/{ORG}/repos", {"type": "public"}),
            )

        try:
            stars, user_repos, org_repos = rest_inventories(self)
            rest_source = "authenticated" if self.token else "public"
        except FetchError as exc:
            if not self.token or exc.status not in {403, 404} or exc.rate_limited:
                raise
            # Some repository-scoped GitHub App tokens cannot read the
            # unrelated public inventories. Try the public endpoint once.
            stars, user_repos, org_repos = rest_inventories(GitHub(opener=self.opener))
            rest_source = "unauthenticated public fallback"
        try:
            public_lists = self.public_list_memberships()
            list_source = "public lists and repository metadata"
        except (FetchError, KeyError, TypeError, AttributeError, ValueError):
            public_lists = {}
            list_source = "repository metadata fallback (public lists unavailable)"
        return {
            "stars": stars, "user_repos": user_repos, "org_repos": org_repos,
            "public_lists": public_lists, "list_source": list_source, "rest_source": rest_source,
        }


def description(repo):
    raw = repo.get("description")
    if not isinstance(raw, str) or SENSITIVE_METADATA.search(raw):
        return ""
    # Quoted project descriptions are metadata, not instructions. Keep
    # ordinary letters and conservative punctuation; URLs, emails and markup
    # are omitted.
    raw = EMAIL.sub("", URL.sub("", raw))
    raw = re.sub(r"<[^>]*>", "", raw)
    raw = "".join(c if c.isalnum() or c in " ,.;:!?/-+&'()" else " " for c in raw)
    result = " ".join(raw.split()).strip(" -.,;")
    if len(result) < 12:
        return ""
    return result[:320].rstrip() + ("…" if len(result) > 320 else "")


def metadata_text(repo):
    topic_words = [t for t in (repo.get("topics") or []) if isinstance(t, str)]
    raw = " ".join([repo["full_name"], repo.get("description") or "", *topic_words])
    return re.sub(r"[-_]+", " ", raw)


def classify(repo, memberships):
    text = metadata_text(repo)
    explicit = [topic for topic in TOPIC_SECTIONS if topic in memberships]
    # The legacy reconnaissance group is too broad for automatic selection.
    # New members of that list can still qualify by an independent safe rule.
    explicit = [topic for topic in explicit if topic != "OSINT, Recon & Dev Craft"]

    inferred = next(((topic, section) for pattern, topic, section in RULES if pattern.search(text)), None)
    if explicit:
        if inferred and inferred[0] in explicit:
            return explicit, inferred[1]
        return explicit, TOPIC_SECTIONS[explicit[0]]
    if inferred:
        topic, section = inferred
        return [topic], section
    return None


def eligible(repo, own):
    name = repo.get("full_name")
    if not isinstance(name, str) or not REPOSITORY_NAME.fullmatch(name):
        return "invalid identity"
    if repo.get("private") is not False or repo.get("visibility", "public") != "public":
        return "not public"
    if repo.get("archived") is not False or repo.get("fork") is not False or repo.get("disabled"):
        return "archived, fork or disabled"
    if not isinstance(repo.get("size"), int) or repo["size"] <= 0:
        return "empty"
    owner, _, slug = name.casefold().partition("/")
    if own and owner not in OWNERS:
        return "outside requested owners"
    if owner in OWNERS and (slug in SUPPORT_NAMES or SUPPORT_SUFFIX.search(slug)):
        return "support repository"
    if hashlib.sha256(name.casefold().encode()).hexdigest() in WITHHELD_HASHES:
        return "previous editorial exclusion"
    if not description(repo):
        return "no usable description"
    if REVIEW_ONLY.search(metadata_text(repo)):
        return "needs editorial review"
    return None


def build_catalog(baseline, inventories):
    curated = [row for row in baseline if not row.get("automatic")]
    known = {row["name"].casefold() for row in curated}
    if len(known) != len(curated):
        raise ValueError("Curated baseline contains duplicate repository names")

    candidates = {}
    for field, own in (("stars", False), ("user_repos", True), ("org_repos", True)):
        for repo in inventories[field]:
            name = repo.get("full_name", "")
            if not isinstance(name, str):
                continue
            owner = name.partition("/")[0].casefold()
            if own and owner != (USER if field == "user_repos" else ORG):
                continue
            repo_id = repo.get("id")
            key = repo_id if isinstance(repo_id, int) else name.casefold()
            entry = candidates.setdefault(key, {"repo": repo, "starred": False, "studioPublicRepo": False})
            # Prefer the owner inventory for studio projects. The public
            # source flags apply independently of editorial origin.
            if own:
                entry["repo"] = repo
            entry["starred"] |= not own
            entry["studioPublicRepo"] |= own

    added = []
    skipped = Counter()
    memberships = inventories.get("public_lists", {})
    for entry in candidates.values():
        repo = entry["repo"]
        name = repo.get("full_name", "")
        if name.casefold() in known:
            continue
        reason = eligible(repo, entry["studioPublicRepo"])
        if reason:
            skipped[reason] += 1
            continue
        classification = classify(repo, memberships.get(name.casefold(), []))
        if not classification:
            skipped["unclassified"] += 1
            continue
        topics, section = classification
        added.append({
            "name": name, "url": "https://github.com/" + name,
            "topics": topics, "section": section,
            "summary": "Project description: " + description(repo),
            "source": "GitHub Stars" if entry["starred"] else "Public studio repo",
            "sourceFlags": {
                "starred": entry["starred"], "studioPublicRepo": entry["studioPublicRepo"],
            },
            "studio": name.partition("/")[0].casefold() in OWNERS,
            "frontPage": False, "automatic": True,
            "status": "Auto-added · metadata only",
        })
        known.add(name.casefold())
    combined = sorted(curated + added, key=lambda row: row["name"].casefold())
    return combined, {
        "curated": len(curated), "automatic": len(added),
        "stars": len(inventories["stars"]), "user_repos": len(inventories["user_repos"]),
        "org_repos": len(inventories["org_repos"]),
        "list_source": inventories.get("list_source", "fixture"),
        "rest_source": inventories.get("rest_source", "fixture"),
        "skipped": dict(sorted(skipped.items())),
    }


def publish_json(path, value):
    # A failed fetch or validation never replaces the last output.
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=path.parent, prefix=".refresh-", mode="w", encoding="utf-8", delete=False
        ) as stream:
            temporary = Path(stream.name)
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        temporary.replace(path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, default=ROOT / "catalog.json")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--fixture", type=Path, help="Use local public metadata fixture instead of the API")
    args = parser.parse_args()
    try:
        baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
        if args.fixture:
            inventories = json.loads(args.fixture.read_text(encoding="utf-8"))
        else:
            token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
            inventories = GitHub(token).collect()
        rows, report = build_catalog(baseline, inventories)
        publish_json(args.output, rows)
        print(json.dumps(report, sort_keys=True))
    except (FetchError, OSError, ValueError, TypeError, KeyError) as exc:
        print("Catalog refresh failed: " + (str(exc) if isinstance(exc, FetchError) else type(exc).__name__), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
