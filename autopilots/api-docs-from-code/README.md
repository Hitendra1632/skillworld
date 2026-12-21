# Write the docs for your code's public functions

Read the code, list what each public function really does, and write a reference page with examples that have been run.

**For:** developer · **Time:** 30 min · **Needs:** code execution, access to your project folder, output goes to ./api-docs-from-code-output/ unless you name another folder

## Steps

1. **api-and-interface-design** (addyosmani): List every public function, what it returns, how it fails, and where it behaves inconsistently.
2. **documentation-and-adrs** (addyosmani): Write a one-page reference with a short example for each function.
3. **hads** (wshobson): Make a compact version that both people and AI tools can read quickly.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All three output files exist in the output folder and are non-empty: api-notes.md, api-reference.md, api-reference-hads.md. Check it by: Run ls -l ./api-docs-from-code-output/ (or the folder the user named) and confirm each of the three files has size > 0. If the user declined the compact format, api-reference-hads.md may be absent only if the user said so in their inputs.
- `every-public-function-listed`: Every public function in the code (every function not starting with an underscore, or exactly those the user named) appears as a row in the api-notes.md table and has its own section in api-reference.md. Check it by: List the public functions with grep -n '^def [a-z]' on the user's code location (or take the user's named list), then grep each name in api-notes.md and api-reference.md and confirm each appears in both.
- `no-invented-functions`: api-reference.md documents no function that does not exist in the code, and any function the user named but the code lacks is reported as not found rather than documented. Check it by: Extract the function names from the '## name(' headings in api-reference.md and grep each in the user's code; every one must be defined there. Check that any user-named function missing from the code is absent from api-reference.md.
- `errors-line-per-function`: Every function section in api-reference.md has an Errors line (or says it raises nothing), and api-notes.md lists type errors for every parameter, not just the first. Check it by: Open api-reference.md and count function headings versus lines containing 'Raises' or 'Errors'; the counts must match. Compare against the code's raise statements with grep -n 'raise' on the code.
- `examples-run-and-match`: Every code example in api-reference.md, run in page order in one fresh process against the real code, produces exactly the output the page shows. Check it by: Extract the fenced python blocks from api-reference.md, run them in order in a single fresh python3 process with the code location on sys.path, and diff each printed or commented result against the value written on the page. Any exception or mismatch fails the check.
- `quirks-all-carried-over`: Every inconsistency in api-notes.md appears under 'Known quirks' in api-reference.md, and every Known quirks bullet appears in api-reference-hads.md as [BUG], [NOTE] or [?] (or has a stated reason for omission). Check it by: Count the numbered inconsistencies in api-notes.md and the bullets under 'Known quirks' in api-reference.md with grep -c; the counts must be equal. Then grep -c for '[BUG]', '[NOTE]' and '[?]' tags in api-reference-hads.md and confirm the total is at least the quirk count, or that each omission has an explicit reason.
- `unconfirmed-marked-and-bug-checked`: Every design choice in api-reference-hads.md is tagged [?] with [to confirm], and every [BUG] states that its fix was checked on a copy in a scratch folder. Check it by: grep -n '\[?\]' api-reference-hads.md and confirm each such line contains '[to confirm]'; grep -n '\[BUG\]' and confirm each has a nearby statement that the fix was checked on a copy. Run git status or diff on the user's code folder to confirm no source file changed.
- `no-invented-audience-or-source-edits`: The user's source code is unchanged, and when audience_for_docs was blank the page says 'For developers who have not read the code' and states no team size or author relationship. Check it by: Compare checksums (shasum) of the user's code files with the originals or run git diff on the code folder: no changes. If the audience input was blank, grep api-reference.md for 'For developers who have not read the code' and confirm no phrases about a team or the author.

## Try it

> Run the api-docs-from-code autopilot. The code is in <folder>. The people who will use it are <describe them>.
