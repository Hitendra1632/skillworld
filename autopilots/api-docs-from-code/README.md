# Write the docs for your code's public functions

Read the code, list what each public function really does, and write a reference page with examples that are run wherever that is safe.

**For:** developer · **Time:** 30 min · **Needs:** code execution (if your code cannot be run, examples are marked [not run]), access to your project folder, output goes to ./api-docs-from-code-output/ unless you name another folder

## Steps

1. **api-and-interface-design** (addyosmani): List every public function, what it returns, how it fails, and where it behaves inconsistently.
2. **documentation-and-adrs** (addyosmani): Write a one-page reference with a short example for each function.
3. **hads** (wshobson): Make a compact version that both people and AI tools can read quickly.

## Works better connected (optional)

- **GitHub**: Reads the current code and recent changes from the repo. Without it: Works from the folder or code you give it.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: api-notes.md and api-reference.md exist in the output folder and are non-empty, and so does api-reference-hads.md unless compact_version was answered no. Check it by: Run ls -l ./api-docs-from-code-output/ (or the folder the user named) and confirm each required file has size > 0. If compact_version was answered no, the HADS file is not applicable.
- `every-public-function-listed`: Every public function (by the language's naming or export convention, or, if the user named them, exactly those named that exist in the code) has a row in the api-notes.md table and its own section in api-reference.md. Check it by: Search the code folder or file for definitions, including methods and async ones (Python: grep -rnE '^[[:space:]]*(async )?def [a-z]' <code>, dropping nested functions and private classes; JavaScript: exported names), or take the user's list minus names not found in the code. Confirm each name is in both files.
- `no-invented-functions`: api-reference.md documents no function that is not defined in the code, and any function the user named but the code lacks is reported as not found. Check it by: Take each name from the '## name(' headings in api-reference.md (for Class.method, the method name) and find its definition in the code with grep -rnw. Confirm missing user-named functions have no heading.
- `errors-line-per-function`: api-reference.md has one '## name(params)' heading without backticks per public function and one line starting 'Errors:' in each such section, and api-notes.md lists type errors for every parameter. Check it by: Run grep -cE '^## [A-Za-z_$][A-Za-z0-9_.$]*\(' api-reference.md and grep -c '^Errors:' api-reference.md; both must equal the number of public functions. Compare the Errors lines with the code's raise or throw statements (grep -rnE 'raise|throw' <code>).
- `examples-run-and-match`: Every function section has a fenced example in the code's language, and every such block gives the output the page shows when run in page order in one fresh process, except blocks with '[not run: reason]' above them because they would touch real data or outside services, or the code cannot run. Check it by: Copy the code to a scratch folder. With test data and no real credentials or network, run the unmarked blocks in order in one fresh process and compare each result with the page. Never run a marked block, or an unmarked one that would touch real data or an outside service (that fails). An uncaught error or mismatch fails.
- `quirks-all-carried-over`: Every inconsistency in api-notes.md has a Q ID, every ID appears under 'Known quirks' in api-reference.md, and every ID appears in api-reference-hads.md in a block or with a stated reason for leaving it out. Check it by: Run grep -owE 'Q[0-9]+' <file> | sort -u on each file and confirm every ID from api-notes.md is in the Known quirks section and in the HADS file. If compact_version was answered no, the HADS part is not applicable.
- `unconfirmed-marked-and-bug-checked`: In api-reference-hads.md every '[?]' block, including each Design choice quirk, contains '[to confirm]', every '[BUG]' block says its fix was checked on a copy, and the first 20 lines give a '**Version' taken from the code or marked [to confirm]. Check it by: If compact_version was answered no, pass as not applicable. Otherwise read the file block by block: a block runs from its '**[?]**' or '**[BUG]' tag line to the next tag, heading or '---'. Ignore the AI manifest section. Run head -20 on the file for the version line and search the code for that number.
- `no-invented-audience-or-source-edits`: Every source file has the same checksum as recorded under 'Source checksums' in api-notes.md, and when audience_for_docs was blank the page says 'For developers who have not read the code' and states no team size or author relationship. Check it by: Run shasum (or the system's equivalent) on each source file and compare with api-notes.md; a documented file with no recorded checksum fails. If the audience was blank, grep api-reference.md for the phrase and read it for team or author claims.

## Try it

> Run the api-docs-from-code autopilot. The code is in <folder>. The people who will use it are <describe them>.
