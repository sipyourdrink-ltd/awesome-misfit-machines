"""Render an offline-capable directory and its data from one catalog snapshot."""

import argparse
from collections import defaultdict
from datetime import date
import html
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


TEMPLATE = Path(__file__).with_name("directory.template.html")
REPO_NAME = re.compile(r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+")
escape = html.escape


def validate(projects):
    if not isinstance(projects, list):
        raise ValueError("Catalog must be a list")
    names = set()
    for project in projects:
        name = project["name"]
        if not REPO_NAME.fullmatch(name) or name.lower() in names:
            raise ValueError("Invalid or duplicate repository name")
        if project["url"] != f"https://github.com/{name}":
            raise ValueError("Repository URL does not match its name")
        names.add(name.lower())
        for field in ("summary", "section", "source"):
            if not isinstance(project[field], str) or not project[field].strip():
                raise ValueError(f"Missing catalog field: {field}")
        if not isinstance(project["topics"], list) or not project["topics"]:
            raise ValueError("Missing topics")
        if not all(isinstance(topic, str) and topic.strip() for topic in project["topics"]):
            raise ValueError("Invalid topic")
        if not all(isinstance(project[key], bool) for key in ("frontPage", "studio")):
            raise ValueError("Invalid collection flag")
        if "automatic" in project and not isinstance(project["automatic"], bool):
            raise ValueError("Invalid automatic collection flag")
        if project.get("automatic") and project["frontPage"]:
            raise ValueError("Automatic additions cannot become editorial picks")


def anchor(label, url):
    link = urlsplit(url)
    if (link.scheme != "https" or link.netloc != "github.com"
            or not link.path.startswith("/") or link.query):
        raise ValueError("Unsupported catalog link")
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def row(project):
    owner, name = project["name"].split("/")
    owner_label = escape(owner) + (" · Studio" if project["studio"] else "")
    repo = anchor(name, project["url"])
    summary = escape(project["summary"])
    evidence = ""
    if project.get("evidence"):
        notes = project.get("note") or project.get("caseNote")
        document = f"<p>{escape(notes)}</p>" if notes else ""
        links = [anchor("Source", project["evidence"])]
        if project.get("checks"):
            links.append(anchor("Workflows", project["checks"]))
        rights = project.get("license", "")
        if rights:
            links.append(anchor(rights, project["licenseUrl"]) if project.get("licenseUrl") else escape(rights))
        if project.get("release"):
            links.append(escape(project["release"]))
        evidence = (
            f'<details><summary>{escape(project["evidenceLevel"])} · evidence</summary>'
            f'{document}<p class="meta">{" · ".join(links)}</p></details>'
        )
    status_text = project.get("status", "")
    if project.get("automatic"):
        status_text = f'Auto-added · metadata only · {project["source"]}'
    status = f'<p class="caption">{escape(status_text)}</p>' if status_text else ""
    return (
        f'<tr data-project="{escape(project["name"], quote=True)}">'
        f'<td>{repo}<span class="owner">{owner_label}</span></td>'
        f"<td>{summary}{status}{evidence}</td></tr>"
    )


def section(name, projects, number):
    heading = escape(name)
    ordered = sorted(projects, key=lambda project: (not project["frontPage"], project["name"].lower()))
    rows = "\n".join(row(project) for project in ordered)
    return (
        f'<section class="directory-group" aria-labelledby="group-{number}">'
        f'<h3 id="group-{number}">{heading}</h3><table>'
        f'<caption class="sr-only">{heading} projects</caption>'
        '<thead><tr><th scope="col">Repository</th><th scope="col">What it helps with</th></tr></thead>'
        f"<tbody>\n{rows}\n</tbody></table></section>"
    )


def options(choices):
    return "".join(f"<option>{escape(choice)}</option>" for choice in sorted(set(choices)))


def field_note(project):
    evidence = project.get("caseEvidence") or project["evidence"]
    stage = project.get("caseLevel") or project["evidenceLevel"]
    name = project["name"].split("/")[1] + (" · Studio" if project["studio"] else "")
    links = [anchor("Read source", evidence)]
    if project.get("review"):
        links.append(anchor("Read review", project["review"]))
    if project.get("licenseUrl"):
        links.append(anchor(project["license"], project["licenseUrl"]))
    return (
        f'<article><h3>{escape(name)}</h3><p>{escape(project["caseNote"])}</p>'
        f'<p class="meta">{escape(stage)} · {" · ".join(links)}</p></article>'
    )


def render(projects, as_of=None):
    validate(projects)
    grouped = defaultdict(list)
    for project in projects:
        grouped[project["section"]].append(project)
    names = sorted(grouped)
    automatic = sum(bool(project.get("automatic")) for project in projects)
    noun = "addition" if automatic == 1 else "additions"
    snapshot = f"{automatic} automatic {noun} in this edition."
    if as_of is not None:
        snapshot += f" Public sources checked {date.fromisoformat(as_of).isoformat()} (UTC)."
    updates = {
        "TOTAL_COUNT": str(len(projects)),
        "SNAPSHOT_NOTE": f'<p class="meta snapshot">{snapshot}</p>',
        "TASK_OPTIONS": options(names + [project["task"] for project in projects if project.get("task")]),
        "TOPIC_OPTIONS": options(topic for project in projects for topic in project["topics"]),
        "STATIC_DIRECTORY": "\n".join(section(name, grouped[name], index)
                                      for index, name in enumerate(names, 1)),
        "FIELD_NOTE": "\n".join(field_note(project)
                                for project in sorted(projects, key=lambda item: item["studio"])
                                if project.get("caseNote")),
        # Prevent a description containing an HTML closing tag from terminating the JSON script.
        "CATALOG_JSON": json.dumps(projects, ensure_ascii=False, indent=2).replace("<", "\\u003c"),
    }
    template = TEMPLATE.read_text(encoding="utf-8")
    for placeholder in updates:
        if template.count(placeholder) != 1:
            raise ValueError(f"Expected one occurrence of {placeholder} in template")
    pattern = re.compile("|".join(updates))
    return pattern.sub(lambda match: updates[match.group(0)], template)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--as-of", metavar="YYYY-MM-DD", help="Date public sources were checked (UTC)")
    args = parser.parse_args()
    projects = json.loads(args.catalog.read_text(encoding="utf-8"))
    rendered = render(projects, args.as_of)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "index.html").write_text(rendered, encoding="utf-8")
    (args.output / "catalog.json").write_text(
        json.dumps(projects, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
