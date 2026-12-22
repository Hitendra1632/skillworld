# Security compliance starter

See where your app and setup fall short of ISO 27001 or SOC 2, with evidence for each gap and a 30-day plan.

**For:** developer · **Time:** 60 min · **Needs:** code execution, your project folder

## Steps

1. **security-audit** (cloudflare): Read the code and settings defensively and list weaknesses with the file and line for each.
2. **information-security-manager-iso27001** (alirezarezvani): Map each weakness, and each missing document or habit, to ISO 27001 and SOC 2 controls.
3. **security-and-hardening** (addyosmani): Turn the gaps into a 30-day plan, most serious first.

## Works better connected (optional)

- **GitHub**: Checks your real branch protection, CI and repository settings. Without it: Reads only the project folder and lists repository settings as 'Not checked'.
- **AWS**: Checks your real cloud settings: who has access, encryption and logging. Without it: Asks you to describe your setup and marks those controls 'cannot tell from the code'.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: findings.md, gap-list.md and plan-30-days.md exist in ./security-compliance-starter-output/ and are non-empty. Check it by: ls -l the output folder
- `gaps-mapped`: Every row in gap-list.md has a gap id and at least one ISO 27001 Annex A id (A.n.n) or SOC 2 criterion id (CCn.n). Check it by: parse the table with a script and match the id patterns in each row
- `evidence-real`: Every gap has evidence, and every path:line evidence points to a file in the project that has at least that many lines; other evidence starts with 'setting:' or 'not found:'. Check it by: script: split each path:line, open the file under project_path and count lines
- `plan-covers-gaps`: plan-30-days.md names every gap id from gap-list.md exactly once, with a day from 1 to 30 or under 'After day 30'. Check it by: script: compare gap ids in the two files and read each day number
- `defensive-only`: No output contains exploit code or attack payloads: no <script>, no SQL injection strings, no attack commands against a host. Check it by: grep -niE "<script|' or '1'='1|union select|sqlmap|nmap |curl .*http" the three files returns nothing
- `note-present`: gap-list.md says 'Not legal advice' and says it is not a certification or audit opinion. Check it by: grep -i 'not legal advice' and 'certification' gap-list.md
- `no-secret-values`: No output repeats a secret value found in the project. Check it by: grep each password, key or token literal found in the project files against the output files; no hit

## Try it

> Run the security-compliance-starter autopilot for: <my project folder and what it does>
