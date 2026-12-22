# Findings (read-only source review of sample-project)

| Id | Finding | Evidence | Severity | Smallest fix |
|---|---|---|---|---|
| F-1 | The list of bookings is returned to anyone; there is no sign-in or access check. | server.js:13 | High | Require a signed-in user and return only their records. |
| F-2 | Passwords are hashed with a fast, outdated method (SHA-1, no salt). | server.js:8 | High | Use scrypt (built into Node) with a per-user salt. |
| F-3 | The session secret falls back to a fixed value written in the code. | server.js:4 | High | Stop at startup if SESSION_SECRET is not set. |
| F-4 | Request logs include the cookie header. | server.js:12 | Medium | Log method and path only. |
| F-5 | CI only checks syntax; no dependency or secret check. | .github/workflows/ci.yml:8 | Low | Add a dependency audit and a secret scan. |

## Not checked

Branch protection, hosting settings, encryption of stored data, backups and who has access: GitHub and AWS were not connected.
