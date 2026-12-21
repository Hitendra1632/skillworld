"""Runs every example from api-reference.md against the real code."""
import sys
sys.path.insert(0, "project")
from shortlinks import create_link, resolve, delete_link, list_links

assert create_link("https://example.com/a") == "l1"
assert create_link("https://example.com/b", slug="docs") == "docs"
assert resolve("docs") == "https://example.com/b"
assert resolve("nope") is None
assert list_links() == [("docs", "https://example.com/b"), ("l1", "https://example.com/a")]
for bad, exc in [(("ftp://x",), ValueError), (("https://x", "Bad Slug"), ValueError), (("https://y", "docs"), KeyError)]:
    try:
        create_link(*bad); raise SystemExit("expected " + exc.__name__)
    except exc:
        pass
delete_link("docs")
try:
    delete_link("docs"); raise SystemExit("expected KeyError")
except KeyError:
    pass
print("all documented examples behave as written")
