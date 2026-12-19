# Release checklist (PREPARED ONLY; nothing run, pushed or published)
## CI sketch (ci-cd-and-automation; skill is GitHub Actions oriented, so file is a draft, NOT created in any repo)
    name: ci
    on: [push, pull_request]
    jobs: {test: {runs-on: ubuntu-latest, steps: [{uses: actions/checkout@v4}, {uses: actions/setup-python@v5, with: {python-version: "3.9"}}, {run: python3 -m unittest}]}}
## Pre-launch (shipping-and-launch; web items N/A)
- [x] Tests pass (5/5)    - [ ] Tag v0.1.0 (person does)   - [ ] Publish to PyPI / git push (person decides; N/A for personal use)
- N/A: feature flags, staged rollout, CDN, DB migrations, error tracking SaaS.
## Rollback: delete tag / reinstall previous version; data file format unchanged so no migration.
