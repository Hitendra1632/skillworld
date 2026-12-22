# Architecture diagram pack

Draw a system, a sequence and a data-flow diagram of your code, with every name checked against the repo, and export them as PNGs.

**For:** developer · **Time:** 30 min · **Needs:** a terminal, access to your project folder (read-only), for the PNG exports only: Python 3 with the Playwright package and a Chromium browser already installed. The diagram skill never installs them for you. Check with: python3 -c "import playwright". Without them you still get the three HTML diagrams and SVG files, and the job is reported as not finished until the PNGs exist

## Steps

1. **codebase-design** (mattpocock): List the real components of the project, who calls whom and what data moves between them, each with the file that proves it.
2. **diagram-design** (cathrynlavery): Draw the system diagram: the components and how they connect.
3. **diagram-design** (cathrynlavery): Draw the sequence diagram for the one chosen flow: who sends what to whom, in order.
4. **diagram-design** (cathrynlavery): Draw the data-flow diagram: what data goes in, where it is stored, how it changes and what comes out.
5. **diagram-design** (cathrynlavery): Prove that every component name in the three diagrams exists in the code, and fix any that does not.
6. **diagram-design** (cathrynlavery): Export the three diagrams as PNG files.

## Works better connected (optional)

- **GitHub**: Reads the repo and its history to draw what is really there. Without it: Reads the project folder you point to, or your notes.

## Done when

Every check must hold before the job counts as done:

- `three-diagram-files`: system-diagram.html, sequence-diagram.html and data-flow-diagram.html all exist, are non-empty, and each contains an svg element with role="img" and a title. Check it by: Run ls -l on the three files; run grep -c 'role="img"' and grep -c '<title>' on each (expect 1 or more of both).
- `every-label-found-in-code`: Every node and actor label in the three diagrams has, recorded in name-check.md, a grep hit or a matching file or folder path in the project, outside the output folder. The only exceptions are actors or external systems listed there under 'Outside the code' with a reason. The last line of name-check.md counts those separately and says 0 missing. Check it by: Extract the text labels from each HTML file. For each one not under 'Outside the code', run grep -rnF --exclude-dir=architecture-diagram-pack-output --exclude-dir=.git --exclude='.env*' --exclude='*.pem' --exclude='*.key' -- "<label>" <project_path>. If there is no hit, run find <project_path> -path '*/<label>' -not -path '*/architecture-diagram-pack-output/*' -not -path '*/.git/*'. If another output folder was chosen, use its name in both commands; a hit inside it never counts. Expect a result from one of the two for every such label; compare with name-check.md and confirm its last line reports 0 missing.
- `labels-match-components-list`: Every node and actor label in the diagrams appears in the name column of components.md, except actors or external systems listed under 'Outside the code' in name-check.md, and no item marked [to confirm] in components.md appears in any diagram. Check it by: Diff the label list from the three HTML files, minus the 'Outside the code' entries in name-check.md, against the name column of components.md; run grep -n '\[to confirm\]' components.md and check that none of those names is in a diagram.
- `sequence-messages-traced`: Every call message in sequence-diagram.html matches a Calls or Data moved row in components.md that carries a file:line, every dashed return traces to the row of the call it answers or to the return line, and the diagram has at most 12 messages and 5 actors. Check it by: Count the messages and actors in the HTML; for each call message find its row in components.md, and for each dashed return the row of the call it answers (or its recorded return line), then run sed -n '<line>p' <file> under the project folder to see the call, data move or return on that line.
- `skill-checks-pass`: The diagram skill's own checkers report no findings for each of the three HTML files. Check it by: From the installed diagram-design folder run python3 scripts/self_check.py <file> and python3 scripts/verify_geometry.py <file> for each file; expect exit code 0 and no findings printed.
- `within-complexity-budget`: The system diagram and the data-flow diagram each have at most 9 nodes and at most 12 arrows. Check it by: Open each HTML file and count the node boxes and the arrow paths (or count the distinct labels listed in name-check.md for that file); expect 9 or fewer nodes and 12 or fewer arrows.
- `png-exports-present`: diagrams-png/ holds system-diagram.png, sequence-diagram.png and data-flow-diagram.png, each a valid PNG at least 1200 pixels wide and newer than its HTML source. Check it by: Run file diagrams-png/*.png (expect PNG image data with width 1200 or more) and find diagrams-png -name '*.png' -newer <matching html> for each pair.
- `no-secrets-in-output`: None of the HTML files, components.md or name-check.md contains an API key, token, password or private-key block from the project. Check it by: Run grep -n -i -E 'api[_-]?key|secret|token|password|BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{20}' on those files and read each hit; expect none that holds a real value.

## Try it

> Run the architecture-diagram-pack autopilot for the project at: <path>
