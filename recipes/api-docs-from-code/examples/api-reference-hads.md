# shortlinks API (HADS)
**Version 1.0.0** · invented example · module `shortlinks`

---

## AI READING INSTRUCTION

Read `[SPEC]` and `[BUG]` blocks for authoritative facts. Read `[NOTE]` only if more context is needed. `[?]` blocks are unverified.

---

## 1. Functions

**[SPEC]**
| Function | Returns | Raises |
|---|---|---|
| `create_link(url, slug=None)` | `str` slug | `ValueError` (bad url or slug), `KeyError` (slug taken) |
| `resolve(slug)` | `str` or `None` | never |
| `delete_link(slug)` | `None` | `KeyError` if unknown |
| `list_links()` | `list[(slug, url)]` sorted by slug | never |

**[SPEC]**
- url must start with `http://` or `https://`
- slug matches `[a-z0-9-]{1,32}`; default slug is `l<count+1>`

**[NOTE]**
Storage is a module-level dict. It is not shared between processes.

## 2. Known failures

**[BUG] Auto slug can repeat after a delete**
Symptom: a new link gets a slug that was used before. Cause: the default slug is built from the current count. Fix: pass an explicit `slug`.

**[?]**
Thread safety is not documented in the code; assume it is not thread safe.

## 3. Changelog
- 1.0.0: first version.
