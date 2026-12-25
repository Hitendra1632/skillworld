# Ship a mobile release

Release notes from what you actually changed, a build pipeline, store screenshots at the right sizes, a listing within the limits, then build and submit only when you say yes.

**For:** developer · **Time:** 60 min · **Needs:** code execution, an Expo / React Native app or an iOS / Android project, an Expo account and store developer accounts for a real build or submission

## Steps

1. **git-workflow-and-versioning** (addyosmani): List what was merged since the last release and write release notes from it.
2. **eas-workflows** (expo): Write the build and submit workflow file.
3. **app-store-screenshots** (ParthJadhav): Plan the store screenshots and export them at each required size from real captures.
4. **app-store-optimization** (alirezarezvani): Write the store listing text within each store's limits.
5. **eas-app-stores** (expo): Run the local checks, then build and submit only with a yes.

## Works better connected (optional)

- **GitHub**: Writes release notes from your real merged pull requests. Without it: Reads your local git history, or asks you to list the changes.
- **Expo / EAS**: Checks your project and runs real builds and submissions. Without it: Writes the workflow and the commands for you to run.
- **App Store Connect**: Uses your current listing and version history. Without it: Asks you to paste your current listing text, or writes a new one.
- **Google Play Console**: Uses your current Google Play listing and release history. Without it: Export or paste your listing from Play Console, or it writes a new one.

## Done when

Every check must hold before the job counts as done:

- `local-checks-and-build`: release-report.md lists each local check command with exit code 0, and has either an EAS build ID with status finished or a line starting 'Store build not run:' with a reason. Check it by: open release-report.md; rerun each listed command and compare exit codes; if a build ID is listed, eas build:view <id>
- `notes-match-changes`: Every bullet under '## What's new' in release-notes.md ends with a commit hash or PR number in the merged range, and every commit in the range appears under one of the two headings; with no git, every bullet ends '(from you)' and matches a change the person listed. Check it by: git log --oneline <since>..HEAD (all commits for a first release) and compare the hashes with release-notes.md; with no git, compare with the person's list
- `screenshot-sizes`: Every row of screenshot-plan.md with a file name has a PNG in screenshots/ with exactly that width and height, and every required size for the chosen stores has a file or a 'Capture needed' row. Check it by: read the width and height from each PNG header (file screenshots/*.png) and compare with the table
- `listing-within-limits`: Every field in store-listing.md is at or under its limit (Apple title 30, subtitle 30, keywords 100, promotional 170, description 4000; Google title 30, short 80, full 4000, what's new 500). Check it by: count characters of each field with a script
- `workflow-parses`: release-workflow.yml parses as YAML and has name, on and jobs (some parsers read the key 'on' as true). Check it by: python3 -c "import yaml;d=yaml.safe_load(open('release-workflow.yml'));print(list(d))" or eas workflow:validate
- `no-secrets`: No output file contains a password, key or token value. Check it by: grep -rnEi 'password|secret|token|api_?key|BEGIN .*PRIVATE' in the output folder and check each hit is a variable name only
- `nothing-sent-without-yes`: release-report.md states for build and for submission either 'not done' or the person's yes with what was built or submitted. Check it by: open release-report.md and compare with the chat record of approvals

## Try it

> Run the ship-a-mobile-release autopilot for: <my app folder and the version I want to release>
