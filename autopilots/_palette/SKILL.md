---
name: three-colour-palette
description: Gives a website or page three colours that suit what it is about - a base, a support colour and one accent - with light and dark values and a contrast check by script. Use when someone asks for colours, a palette, or says their site's colours look wrong.
license: MIT
metadata:
  version: "1.0"
---

# Three colours

Two colours set the mood. A third makes the one thing you want noticed stand out. More than three and nothing stands out.

| Part | Job | Roughly how much |
|---|---|---|
| Base | Background and large areas, with its own light and dark steps | 60 to 70% |
| Support | Sets the mood: headings, bands, pictures | 20 to 30% |
| Accent | The one thing to click or notice | Under 10% |

Text, borders and greys are steps of the base, not extra colours. Green, amber and red are allowed only to show status, always with an icon or a word.

## Steps

1. **Ask**, one at a time: what the page is for, who it is for, and any colour that must stay (a logo, for example).
2. **Offer three clearly different directions.** Give each a name and one line on why it suits the subject. Avoid the usual machine look: purple-to-blue gradients, and cream with terracotta.
3. **Give each one light and dark values** as CSS variables, and as JSON for the check:
   `{"light": {"base","surface","ink","muted","support","accent","accent_ink","accent_text","field","focus"}, "dark": {...}}`
4. **Check contrast with the script, never by eye:** `python3 check_palette.py palette.json`. It needs 4.5 to 1 for body text and button labels, and 3 to 1 for large text, icons, input borders and the focus ring. Change a value and run it again until it says `0 fail`. If you cannot run code, say the contrast is unchecked.
5. **Colour blindness:** the script also checks that the accent still stands out for the two common kinds. Never use colour alone to carry meaning.
6. **List where the accent is used.** If it is on more than the main action and one highlight per screen, cut it back.

Ask the person to pick one before changing their files.
