# shortlinks API reference

In-memory link shortener. Slugs are 1 to 32 characters: a-z, 0-9, "-". Data is lost when the program stops.

## create_link(url, slug=None) -> str
Stores `url` and returns its slug. With no `slug`, one is made up (`l1`, `l2`, ...).
```python
create_link("https://example.com/a")             # "l1"
create_link("https://example.com/b", slug="docs") # "docs"
```
Raises `ValueError` if the url does not start with http:// or https://, or the slug breaks the rule above. Raises `KeyError` if the slug is already taken.

## resolve(slug) -> str | None
Returns the stored url, or `None` if the slug is unknown (does not raise).
```python
resolve("docs")   # "https://example.com/b"
resolve("nope")   # None
```

## delete_link(slug) -> None
Removes a link. Raises `KeyError` if the slug does not exist.

## list_links() -> list[tuple[str, str]]
All `(slug, url)` pairs sorted by slug.
```python
list_links()  # [("docs", "https://example.com/b"), ("l1", "https://example.com/a")]
```

## Known quirks
- Missing slugs: `resolve` returns `None`, `delete_link` raises `KeyError`.
- A taken slug raises `KeyError`, not a dedicated error.
- After a delete, a new auto slug can repeat an old one.

*All examples above were run against the code: see check_examples.py.*
