# RUN-NOTES: deploy-my-app

A made-up example, written by hand to the autopilot's steps; the skills themselves were not run end to end.

## Tested
- ci-valid: actionlint not installed; PyYAML parse, both jobs have runs-on and steps. Pass by the stated fallback.
- health-responds: started server.js, `curl -i /health` returned HTTP 200. Pass.
- rollback-written-and-tried: local rehearsal v1, v2, back to v1 run; three 200 answers. Pass (local only).
- secrets-as-names: grep hits are only the name DEPLOY_TOKEN and `secrets.DEPLOY_TOKEN`. Pass.
- pipeline-gates-deploy: deploy needs test and runs only on a push to main. Pass.
- no-production-without-yes: files state no preview or production deploy. Pass.

## Not tested here
The workflow on GitHub, `./deploy.sh` (not written until a host is chosen), any host deploy or rollback, Sentry, a browser console check.
