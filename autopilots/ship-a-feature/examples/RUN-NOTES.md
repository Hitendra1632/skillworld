# RUN-NOTES: ship-a-feature

Result: ran end to end. Real code: tests written first, failed (RED, 5 of 7), then passed (GREEN, 7/7), via python3 unittest. Evidence in tdd-red-run.txt and tdd-green-run.txt; project in `project/`.

## Broken handoffs / skills that did not fit
1. **to-spec (step 1)**: marked `disable-model-invocation: true`; says "do NOT interview", must "publish to the project issue tracker" with a `ready-for-agent` label, and tells the user to run `/setup-matt-pocock-skills` if tracker config is missing. In a plain folder with no tracker this cannot complete as written; I saved spec.md locally. It also expects a prior conversation to synthesize from; with only a one-line `feature_request` it would need to ask questions, which it forbids. Biggest mismatch in this autopilot.
2. **writing-plans (step 2)**: saves to `docs/superpowers/plans/...` and mandates a header pointing to `superpowers:subagent-driven-development` / `executing-plans`, which are not in the autopilot. Plan saved as plan.md instead; header sub-skill line is dead weight.
3. **test-driven-development (step 3)**: fits well. Its output is a directory plus run logs, not one file; the autopilot's `code-and-tests` is a pseudo-output (I wrote code-and-tests.md as an index). Note the skill demands deleting code written before tests; not triggered.
4. **code-review-and-quality (step 4)** fits. It references `security-and-hardening`, not in the autopilot (graceful).
5. **pr (step 5)**: template wants "Use the user's domain language from GLOSSARY.md" and screenshots; neither exists. Fine. It expects Evidence from the run; worked because review/tests are available.
6. **shipping-and-launch (step 6)**: web-app oriented (CWV, CDN, DNS, a11y); most items N/A for a CLI. I marked N/A rather than padding.
7. Handoff check: spec.md -> plan.md -> tests -> review.md -> pr/launch all linked without breakage once 1-2 were localized.

## Recommended autopilot.json changes
- Step `spec`: goal -> "Turn the request into a spec, saved as spec.md in the output folder (not an issue tracker). Ask up to 3 clarifying questions first if the request is thin." Add fallback `spec: ["spec"]` or a skill that interviews (e.g. a brainstorming/PRD skill) because to-spec forbids interviewing and is not model-invocable.
- Step `plan`: goal -> add "Save as plan.md; ignore the docs/superpowers path and the superpowers sub-skill header".
- Step `build`: produces "code-and-tests" -> change to "code-and-tests.md" (summary + changed files + test run output) so the contract is a file.
- Step `launch`: goal -> add "Skip sections that do not apply to this kind of project (mark N/A)."
- Inputs: add optional `project_path` (where the code lives) and `test_command`; currently the autopilot never asks where the repo is.
- needs: keep "a terminal"; add "an existing code project".
