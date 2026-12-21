# One-Page PRD: Reschedule a delivery

**Date:** 2026-12-20  **Author:** [PM NAME]  **Status:** Draft

## Problem
Customers whose plans change must call support or cancel the order. This costs support time and orders.

## Solution
A "Change day" button on the order page showing the available slots for the next 7 days. Picking one moves the order and sends a confirmation message.

## Why now
- Rescheduling is the top support reason.
- Cancelled orders cost revenue (amount unknown).
- Team has 6 weeks of capacity.

## Success metrics
| Metric | Current | Target (EXAMPLE) |
|---|---|---|
| Reschedule calls to support per week | [unknown: measure first] | down by half |
| Orders cancelled instead of moved | [unknown: measure first] | down by a third |
| Share of customers who use the button | 0 | 15% of orders within 8 weeks |

## Scope
In: slot list, move order, confirmation, a cutoff time (set by warehouse, [to confirm]).
Out of scope: item changes, address changes, payment changes, new slots.

## Open questions
1. Cutoff time per warehouse?
2. Is a fee ever charged? (assume no)
3. Which slots are full on peak days?
4. Do substitutions already made stay unchanged?
5. Share of support calls that are reschedules?
