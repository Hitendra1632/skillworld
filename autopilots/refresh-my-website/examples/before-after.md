# Before and after

## What changed

- Look: dark purple with glows is now warm paper, near black text and one green.
- Top of page: your headline now says what you do, with a job ticket beside it showing the full service.
- Buttons: the main one everywhere says "Book a repair".
- Prices: three cards are now one list.
- Removed, with your yes: the stars and "Loved by 500+ riders", emoji, hype words, the pulsing button.
- Booking form: each field has a visible label.

## Checks

| Check | Before | After |
| --- | --- | --- |
| Page width at 375 px screen | 701 px (scrolls sideways) | 375 px |
| Page width at 768 px screen | 897 px (scrolls sideways) | 768 px |
| Page width at 1280 px screen | 1280 px | 1280 px |
| Lowest text contrast | 2.75 to 1 (footer) | 6.05 to 1 (small text on the sand strip) |
| Links and form address | 9 | the same 9, none added or lost |
| Form fields, names and required marks | | same as before |
| Prices and numbers | | none added; "500+" removed |
| Keyboard focus | hidden on form fields | 3 px green outline on every link, field and button |

Measured in headless Chromium, with contrast worked out from the colours. Footer links are 37 px tall: above the 24 px minimum, a little under the 44 px comfort size.

Not checked: real phones, other browsers, screen readers, and whether the form address receives bookings (nothing was sent). Impeccable's own setup command and detector were not run; the checks above were done directly.

Before you use it: the file is on your computer only; nothing was published. Check that "New: E-bike servicing" and "within 48 hours" are still true.

Want a second opinion? Run the design-critique-fix-list autopilot. For a bigger new look, `/hallmark redesign index.html` is the next thing to run if Hallmark is installed.
