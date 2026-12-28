# Inherit a codebase

Map an unfamiliar codebase, list its risks and write an onboarding guide.

**For:** developer · **Time:** 45 min · **Needs:** a terminal

## Steps

1. **documentation-and-adrs** (addyosmani): Map the code and write the architecture notes. Writes nothing except architecture.md and opens only the files the plan lists.
2. **security-audit** (cloudflare): List security and reliability risks.
3. **codebase-design** (mattpocock): Suggest simplifications and design improvements.
4. **doc-coauthoring** (anthropics): Write an onboarding guide for the next person: what it is, how to run it, where things live, risks, first tasks.

## Works better connected (optional)

- **GitHub**: Reads history, open issues and pull requests. Without it: Reads only the local folder.
- **Sentry**: Ranks risks by what really breaks. Without it: Ranks risks from the code alone.
- **Graphify**: Draws a map of how the code fits together first, so big projects are read faster. Without it: Reads the files directly, as usual.

## Done when

Every check must hold before the job counts as done:

- `architecture-file-first-line`: architecture.md exists and its first line starts with "Part covered, as given by the person:". Check it by: Open architecture.md and read line 1; run: head -n 1 architecture.md | grep -c '^Part covered, as given by the person:' (expect 1).
- `plan-sections-present`: architecture.md contains the plan headings Open in full, Open in part and Search only, plus a total line count and a Will not do list. Check it by: Run grep -n -E 'Open in full|Open in part|Search only|Will not do' architecture.md and confirm all four appear; confirm a line count figure is stated.
- `architecture-run-order-and-test`: architecture.md has a Run order section and a test command line marked [not run] (a stated "none found" passes for either), and Data flow is at most 5 sentences. Check it by: Open architecture.md; grep -n -i 'run order' and grep -n '\[not run\]'; accept 'none found' where no run order or test command exists; count the sentences in the Data flow section (expect 5 or fewer).
- `risk-list-structure-and-count`: risk-list.md has Confirmed and To confirm sections, a What is already good section, a stated threat model, and ends with a count line whose numbers match the numbered findings. Check it by: Open risk-list.md; grep -n -E 'Confirmed|To confirm|What is already good|threat model'; count numbered findings under each heading and compare with the final count line.
- `risk-citations-match-code`: Every Confirmed finding in risk-list.md cites a file and line number, and the quoted code appears on those lines in the project. Check it by: For each Confirmed finding, run sed -n '<start>,<end>p' <file> under project_path and confirm the quoted code is there; any mismatch fails.
- `to-confirm-markers-and-no-tool-claims`: Every To confirm item and every claim about a tool or git flag behaviour carries a [to confirm] marker; no Confirmed item states tool behaviour not visible in the files. Check it by: Run grep -n -i -w -E 'could|may|can' risk-list.md; a hit inside a numbered Confirmed finding fails unless it carries [to confirm] (ignore the threat model, What is already good and headings). Check each numbered To confirm item carries [to confirm]; read Confirmed items for tool or flag claims.
- `ideas-limit-and-links`: improvement-ideas.md has at most 5 ideas and each names a risk number from risk-list.md or a file path that exists under project_path. Check it by: Count the idea headings in improvement-ideas.md (expect 5 or fewer); for each, confirm the cited risk number exists in risk-list.md or run ls on the cited file.
- `guide-run-order-matches`: onboarding-guide.md exists, ends at First tasks, and its How to run it section lists every step name from architecture.md Run order in the same order with none dropped. Check it by: Extract step names from the Run order section of architecture.md and from How to run it in onboarding-guide.md and diff them (expect identical order); confirm First tasks is the last heading; if Run order says 'none found', How to run it must say the same.

## Try it

> Run the inherit-a-codebase autopilot for the project at: <path>
