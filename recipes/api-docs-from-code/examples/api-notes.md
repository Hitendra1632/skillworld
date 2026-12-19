# API notes: shortlinks (what the code really does)

| Function | Returns | Errors |
|---|---|---|
| `create_link(url, slug=None)` | the slug | `ValueError` bad url or bad slug; `KeyError` slug taken |
| `resolve(slug)` | the url, or `None` if unknown | none |
| `delete_link(slug)` | nothing | `KeyError` if unknown |
| `list_links()` | list of `(slug, url)` sorted by slug | none |

## Inconsistencies a caller will trip over
1. **Missing slug is handled three ways:** `resolve` returns `None`, `delete_link` raises `KeyError`, and `create_link` raises `KeyError` for a slug that already exists (a taken slug is not a missing key).
2. **`ValueError("bad slug")` does not say what is allowed.** Rule in the code: 1 to 32 characters of a-z, 0-9 and "-".
3. **Auto slugs are `l` + count + 1.** After a delete, the count drops and a new link can reuse an old auto slug (`l1`). Callers may depend on this (Hyrum's law).
4. Storage is a module-level dict: not shared between processes, lost on restart.

## Not changed
The skill's job here is to document, not redesign. Items 1 to 3 are listed in the reference as "known quirks" and as suggestions for the owner.
**Please check the quirks list before the reference is written.**
