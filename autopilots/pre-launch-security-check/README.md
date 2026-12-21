# Pre-launch security check

Review your own web app's code for common security problems, get a fix list with exact places, and a short pre-launch checklist.

**For:** developer · **Time:** 35 min · **Needs:** access to your project folder

## Steps

1. **security-audit** (cloudflare): Read your code for common security problems and list what you found, with the exact file and line.
2. **secure-code-guardian** (Jeffallan): Turn the findings into a fix list ordered by how much harm each could do, with the smallest fix for each.
3. **security-and-hardening** (addyosmani): Write a short checklist to tick off on launch day, tied to what was found.

## Done when

Every check must hold before the job counts as done:

- `three-files-exist`: security-findings.md, fix-list.md and prelaunch-checklist.md all exist in the output folder and are not empty. Check it by: ls -l the output folder; each of the three files must be present with size above 0.
- `findings-numbered-located`: Every finding in security-findings.md is numbered F1, F2... and names a file and a line number, plus a harm example. Check it by: Read security-findings.md; each F-heading must have a file path and a line number (grep -nE '^#+ *F[0-9]+|^F[0-9]+' then check each entry), and open that line in the user's project to confirm it exists and matches the claim.
- `fix-cites-finding`: Every finding id in security-findings.md appears in fix-list.md, and every id cited in fix-list.md exists in security-findings.md. Check it by: grep -oE 'F[0-9]+' on both files, sort -u, and diff the two id sets (cited ids must be a subset of existing ids; every existing id must be covered).
- `fixes-use-real-names`: Every file path and function or variable name used in fix-list.md exists in the user's project, except placeholders marked [to confirm: your choice]. Check it by: For each code identifier and path in fix-list.md, grep -rn it in project_path; any miss must sit on a line carrying '[to confirm: your choice]'.
- `login-fix-keeps-check`: For any login or security-critical fix, fix-list.md gives the full replacement code and that code still contains the original check. Check it by: Read each login/auth fix in fix-list.md; compare against the original code: the access, password or token check present in the original must also appear in the replacement, with no snippet that omits it.
- `no-unmarked-unseen-claims`: Every claim about things not seen in the code (host, server settings, file extension, database) is marked [to confirm] or (from you), and no fact is invented about the app beyond app_description or the code. Check it by: grep -n for words such as host, server, nginx, config, extension in the three files; each such line must carry [to confirm], (from you) or (from the code); compare any app facts to app_description.
- `checklist-ready-verdict`: prelaunch-checklist.md opens with ready or not yet, and says ready only if no Must do item is left unticked. Check it by: head -n 5 prelaunch-checklist.md for the verdict; grep -c '\- \[ \]' within the Must do section: if above 0 the verdict must be 'not yet'.
- `musts-have-tests-and-folder`: Each Must do in prelaunch-checklist.md cites a fix number and has a test or a one-line manual check, and the file ends with a next action and a 'Folder:' line holding a real absolute path. Check it by: Read the Must do section: each item names a fix number from fix-list.md and a curl/command or manual check; tail -n 5 the file for 'Folder: /...' and run test -d on that path.

## Try it

> Run the pre-launch-security-check autopilot on my web app, which is in this folder: <path>
