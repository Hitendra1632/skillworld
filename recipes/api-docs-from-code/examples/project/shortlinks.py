"""A tiny in-memory link shortener (invented example library)."""
import re

_links = {}


def create_link(url, slug=None):
    if not url.startswith(("http://", "https://")):
        raise ValueError("url must start with http:// or https://")
    if slug is None:
        slug = "l" + str(len(_links) + 1)
    if not re.fullmatch(r"[a-z0-9-]{1,32}", slug):
        raise ValueError("bad slug")
    if slug in _links:
        raise KeyError(slug)
    _links[slug] = url
    return slug


def resolve(slug):
    return _links.get(slug)


def delete_link(slug):
    del _links[slug]


def list_links():
    return sorted(_links.items())
