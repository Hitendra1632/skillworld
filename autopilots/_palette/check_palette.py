#!/usr/bin/env python3
"""Contrast check for a three-colour palette. Standard library only.

  python3 check_palette.py palette.json

The file holds "light" and "dark" sets of #rrggbb values:
  base, surface, ink, muted, support, accent, accent_ink (text on the accent), accent_text (the accent as text on the base), field (input border), focus
Prints every pair with its ratio. Exits 1 if any pair fails, 2 if the file is unreadable or a value is missing.
"""
import json, re, sys

# (foreground, background, minimum): 4.5 for body text and button labels, 3 for large text, icons, input borders and the focus ring
PAIRS = [("ink", "base", 4.5), ("ink", "surface", 4.5), ("muted", "base", 4.5), ("muted", "surface", 4.5), ("accent_ink", "accent", 4.5),
         ("accent_text", "base", 4.5), ("accent_text", "surface", 4.5), ("support", "base", 3.0), ("support", "surface", 3.0),
         ("accent", "base", 3.0), ("field", "surface", 3.0), ("focus", "base", 3.0)]
# Simple matrices for the two common kinds of red-green colour blindness.
BLIND = {"protanopia": ((0.152, 1.053, -0.205), (0.115, 0.786, 0.099), (-0.004, -0.048, 1.052)),
         "deuteranopia": ((0.367, 0.861, -0.228), (0.280, 0.673, 0.047), (-0.012, 0.043, 0.969))}


def rgb(h):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", h or ""): raise ValueError(f"not a #rrggbb colour: {h!r}")
    return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]


def linear(c):
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]


def luminance(lin):
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a, b):
    la, lb = sorted((luminance(linear(rgb(a))), luminance(linear(rgb(b)))), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def seen_ratio(a, b, kind):
    """The ratio as someone with that colour blindness would get it."""
    def lum(h):
        lin = linear(rgb(h))
        return luminance([min(1, max(0, sum(m * v for m, v in zip(row, lin)))) for row in BLIND[kind]])
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def check(palette):
    """[(mode, what, ratio, needed, ok)]"""
    out = []
    for mode in ("light", "dark"):
        c = palette[mode]
        for fg, bg, need in PAIRS:
            r = ratio(c[fg], c[bg]); out.append((mode, f"{fg} on {bg}", r, need, r >= need))
        for kind in BLIND:
            r = seen_ratio(c["accent"], c["base"], kind); out.append((mode, f"accent on base, {kind}", r, 3.0, r >= 3.0))
    return out


def main(argv):
    try:
        with open(argv[0], encoding="utf-8") as f: rows = check(json.load(f))
    except (IndexError, OSError, ValueError, KeyError) as e:
        print(f"cannot check: {e}"); return 2
    for mode, what, r, need, ok in rows:
        print(f"{'pass' if ok else 'FAIL'}  {mode:5}  {what:32} {r:5.2f}  needs {need}")
    bad = sum(1 for x in rows if not x[4])
    print(f"{len(rows) - bad} pass, {bad} fail")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
