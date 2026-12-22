# 30-day plan (proposed; nothing has been changed)

| Week | Day | Gap id | Owner | Smallest fix | Done when |
|---|---|---|---|---|---|
| 1 | 2 | G-1 | [ADD] | Add sign-in and a per-user filter on bookings | A request without a session gets 401 in a test |
| 1 | 4 | G-3 | [ADD] | Refuse to start without SESSION_SECRET | Starting without it exits with an error |
| 1 | 6 | G-2 | [ADD] | Move password hashing to scrypt with salts | A test shows two users with one password get different hashes |
| 2 | 9 | G-4 | [ADD] | Remove the cookie header from logs | A test run's log holds no cookie value |
| 3 | 16 | G-5 | [ADD] | Add dependency audit and secret scan to CI | Both jobs appear and pass on a push |
| 3 | 19 | G-6 | [ADD] | Write a one-page security policy | SECURITY.md exists and an owner approved it |
| 4 | 24 | G-7 | [ADD] | Decide backup schedule and try one restore | A written note of a successful restore |

## After day 30

Nothing moved here.
