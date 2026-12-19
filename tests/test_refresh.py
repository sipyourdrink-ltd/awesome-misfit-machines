import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("refresh", ROOT / "tools/refresh.py")
refresh = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(refresh)


def repo(name, number=1, desc="A developer tool for browser testing.", **overrides):
    return {
        "id": number, "full_name": name, "description": desc, "size": 100,
        "private": False, "visibility": "public", "fork": False, "archived": False,
        "topics": [], **overrides,
    }


def inventories(stars=None, user=None, org=None, public_lists=None):
    return {
        "stars": stars or [], "user_repos": user or [], "org_repos": org or [],
        "public_lists": public_lists or {},
    }


class RefreshTests(unittest.TestCase):
    def test_preserve_editorial_and_merge_source_flags(self):
        baseline = [{
            "name": "someone/editorial", "summary": "Careful human-written summary.",
            "frontPage": True, "evidence": "editorial evidence",
        }]
        old = copy.deepcopy(baseline)
        star = repo("sipyourdrink-ltd/Example", 2)
        own = repo("sipyourdrink-ltd/example", 2)
        rows, report = refresh.build_catalog(
            baseline,
            inventories([repo("Someone/Editorial"), star], org=[own]),
        )
        by_name = {row["name"]: row for row in rows}
        self.assertEqual(by_name[old[0]["name"]], old[0])
        self.assertEqual(baseline, old)
        added = by_name[own["full_name"]]
        self.assertEqual(added["sourceFlags"], {"starred": True, "studioPublicRepo": True})
        self.assertTrue(added["automatic"])
        self.assertTrue(added["studio"])
        self.assertFalse(added["frontPage"])
        self.assertIn("Project description:", added["summary"])
        self.assertEqual(report["automatic"], 1)

    def test_selection_and_no_popularity_threshold(self):
        stars = [
            repo("owner/empty", 1, size=0),
            repo("owner/private", 2, private=True),
            repo("owner/archived", 3, archived=True),
            repo("owner/fork", 4, fork=True),
            repo("owner/zero-star", 5, stargazers_count=0),
            repo("owner/unclassified", 6, desc="A small miscellaneous novelty."),
            repo("owner/secret-shaped", 7, desc="Developer tool password example"),
        ]
        own = [
            repo("chernistry/independent", 8, desc="PDF document processing in a browser."),
            repo("chernistry/homebrew-tap", 9),
            repo("sipyourdrink-ltd/wrong-owner", 10),
        ]
        rows, report = refresh.build_catalog([], inventories(stars, own))
        self.assertEqual({r["name"] for r in rows}, {"owner/zero-star", "chernistry/independent"})
        self.assertEqual(report["skipped"]["unclassified"], 1)

    def test_classification_prefers_allowlisted_lists_and_uses_mcp_metadata(self):
        star = repo(
            "mcpHQ/awesome-mcp-servers", desc="A curated catalog of Model Context Protocol servers.",
            topics=["mcp", "model-context-protocol"],
        )
        rows, _ = refresh.build_catalog([], inventories([star]))
        self.assertEqual(rows[0]["topics"], ["MCP, Grounded RAG & Data"])
        self.assertEqual(rows[0]["section"], "Connect tools to agents")
        rows, _ = refresh.build_catalog([], inventories(
            [repo("owner/example", desc="Repository for a personal collection.")],
            public_lists={"owner/example": ["Media", "unknown private list"]},
        ))
        self.assertEqual(rows[0]["topics"], ["Media"])
        self.assertEqual(rows[0]["section"], "Make radio and explore recordings")
        self.assertNotIn("unknown private list", json.dumps(rows))

    def test_description_metadata_is_not_a_link(self):
        star = repo("someone/tool", desc="<b>Developer tool</b> https://example.test/path hello@example.test")
        rows, _ = refresh.build_catalog([], inventories([star]))
        self.assertEqual(rows[0]["summary"], "Project description: Developer tool")

    def test_recomputes_automatic_rows_and_keeps_curated_rows(self):
        old = {"name": "owner/old", "automatic": True}
        curated = {"name": "owner/editorial", "summary": "Reviewed."}
        rows, _ = refresh.build_catalog([old, curated], inventories())
        self.assertEqual(rows, [curated])

    def test_rest_pages_and_duplicate_detection(self):
        github = refresh.GitHub()
        first_page = [repo(f"owner/r{i}", i) for i in range(100)]
        last_page = [repo("owner/last", 101)]
        with patch.object(github, "fetch", side_effect=[first_page, last_page]) as fetch:
            self.assertEqual(len(github.paginated_repos("/users/chernistry/starred")), 101)
            self.assertIn("page=2", fetch.call_args.args[0])
        with patch.object(github, "fetch", side_effect=[first_page, first_page]):
            with self.assertRaises(refresh.FetchError):
                github.paginated_repos("/users/chernistry/starred")

    def test_partial_critical_fetch_aborts(self):
        github = refresh.GitHub()
        with patch.object(github, "paginated_repos", side_effect=[[], refresh.FetchError("failed")]):
            with self.assertRaises(refresh.FetchError):
                github.collect()

    def test_public_rest_fallback_only_for_access_errors(self):
        github = refresh.GitHub("dummy")
        with patch.object(github, "paginated_repos", side_effect=refresh.FetchError("denied", status=403)):
            with patch.object(refresh.GitHub, "paginated_repos", side_effect=[[], [], []]):
                with patch.object(github, "public_list_memberships", return_value={}):
                    value = github.collect()
        self.assertEqual(value["rest_source"], "unauthenticated public fallback")
        for status in [403, 429]:
            with patch.object(github, "paginated_repos", side_effect=refresh.FetchError(
                "limit", status=status, rate_limited=True
            )):
                with self.assertRaises(refresh.FetchError):
                    github.collect()

    def test_lists_are_optional(self):
        github = refresh.GitHub()
        with patch.object(github, "paginated_repos", side_effect=[[], [], []]):
            with patch.object(github, "public_list_memberships", side_effect=refresh.FetchError("denied")):
                value = github.collect()
        self.assertEqual(value["public_lists"], {})
        self.assertIn("fallback", value["list_source"])

    def test_graphql_list_items_are_paginated_and_private_lists_not_named(self):
        github = refresh.GitHub("dummy")
        def graph(query, variables):
            if "user(login:" in query:
                return {"user": {"lists": {
                    "nodes": [{"id": "hidden", "isPrivate": True}, {"id": "public", "isPrivate": False}],
                    "pageInfo": {"hasNextPage": False},
                }}}
            self.assertEqual(variables["id"], "public")
            if "name isPrivate" in query:
                return {"node": {"name": "Media", "isPrivate": False}}
            if variables["after"] is None:
                return {"node": {"isPrivate": False, "items": {
                    "nodes": [{"nameWithOwner": "a/b", "isPrivate": False},
                              {"nameWithOwner": "c/d", "isPrivate": True}],
                    "pageInfo": {"hasNextPage": True, "endCursor": "next"},
                }}}
            return {"node": {"isPrivate": False, "items": {
                "nodes": [{"nameWithOwner": "e/f", "isPrivate": False}],
                "pageInfo": {"hasNextPage": False},
            }}}
        with patch.object(github, "graphql", side_effect=graph):
            self.assertEqual(github.public_list_memberships(), {"a/b": ["Media"], "e/f": ["Media"]})

    def test_cli_does_not_replace_output_on_fetch_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "catalog.json"
            target.write_text("previous")
            with patch.object(refresh.GitHub, "collect", side_effect=refresh.FetchError("failed")):
                with patch("sys.argv", ["refresh.py", "--output", str(target)]):
                    self.assertEqual(refresh.main(), 1)
            self.assertEqual(target.read_text(), "previous")


if __name__ == "__main__":
    unittest.main()
