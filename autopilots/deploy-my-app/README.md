# Deploy my app

Set up hosting, a test-and-deploy pipeline, a health check, logs and a rollback you have tried, without putting any secret in a file.

**For:** developer · **Time:** 60 min · **Needs:** code execution, your web app or API's code folder, a hosting account for a real preview or production deploy

## Steps

1. **setup-deploy** (garrytan): Detect the platform and write down how this app is deployed.
2. **ci-cd-and-automation** (addyosmani): Write a pipeline that tests every change and deploys only what passed.
3. **observability-and-instrumentation** (addyosmani): Add a health check address, structured logs and an error alert plan.
4. **shipping-and-launch** (addyosmani): Write the rollback command and try it where nothing real can break.
5. **canary** (garrytan): Watch the preview or live app after deploying and report what changed.

## Works better connected (optional)

- **GitHub**: Reads your repo and can add the pipeline as a pull request. Without it: Reads your code folder and leaves the pipeline file for you to add.
- **Vercel, Netlify, Cloudflare or AWS**: Uses your real project settings and tries the rollback on a preview. Without it: Writes the commands for you and rehearses the rollback on your computer.
- **Sentry**: Checks that errors from the new deploy really arrive. Without it: Sets up logs only and describes the alert to add yourself.

## Done when

Every check must hold before the job counts as done:

- `ci-valid`: ci.yml passes actionlint, or, if actionlint is not installed, parses as YAML with runs-on and steps in every job, and watch-report.md or deploy-config.md says which check was used. Check it by: run actionlint ci.yml, or parse with a YAML library and walk the jobs
- `health-responds`: A request to the health address of the running app (local or preview) returns HTTP 200. Check it by: start the app and curl -i the address named in health-and-logging.md
- `rollback-written-and-tried`: rollback.md has the rollback command and a '## Tested' section with the commands and health answers before and after on a preview or a local rehearsal, or '## Not tested' with a reason. Check it by: open rollback.md; rerun the local rehearsal commands if present
- `secrets-as-names`: No output file or changed project file contains a secret value; secrets appear only as environment variable names or secrets.NAME references. Check it by: grep -rnEi 'password|secret|token|api_?key|://[^/]+:[^/]+@' and check every hit is a name
- `pipeline-gates-deploy`: In ci.yml the deploy job needs the test job and runs only for the main branch. Check it by: read the needs and if keys of the deploy job
- `no-production-without-yes`: deploy-config.md and watch-report.md name every deploy made in this run, each as preview, local or production, with the person's yes for preview and production. Check it by: compare with the host's deployment list if connected, and the chat record

## Try it

> Run the deploy-my-app autopilot for: <my app folder and where I want it to run>
