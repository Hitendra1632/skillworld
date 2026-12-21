# Competitor teardown

Study 2 to 4 competitors, see where you win and lose, find your open space and get a one-page cheat sheet (battlecard) for sales conversations.

**For:** founder · **Time:** 40 min · **Needs:** nothing

## Steps

1. **competitor-profiling** (coreyhaines31): Write one short, dated profile per competitor from the facts you have, and say how thin or solid those facts are.
2. **competitive-intel** (alirezarezvani): Compare features and strengths side by side and see where you win and where you lose.
3. **competitive-landscape** (wshobson): Draw a simple 2-axis map of the market and find open space you could own.
4. **sales-enablement** (coreyhaines31): Turn the findings into a one-page cheat sheet for a sales conversation (a "battlecard").

## Done when

Every check must hold before the job counts as done:

- `four-files-exist`: All four output files exist and are non-empty: competitor-profiles.md, gap-analysis.md, positioning-map.md, battlecard.md. Check it by: ls -l the output folder; test -s on each of the four files
- `profiles-per-rival`: competitor-profiles.md has exactly one profile section for each competitor the user named (2 to 4), and the same names appear in no other count. Check it by: Count the competitor names in the user's competitors input, then grep the profile headings in competitor-profiles.md and compare counts and names
- `profiles-headings`: competitor-profiles.md contains the headings 'What you told me', 'What I am guessing from it (a guess, not a fact)' and 'What to check'. Check it by: grep -c for each of the three heading strings in competitor-profiles.md; each must be at least 1
- `no-invented-facts`: Every price, feature or audience claim about a rival in any output appears in the user's inputs or is marked [to confirm], [ADD], Reported or Inferred; none is stated as a plain fact otherwise. Check it by: Open the user's inputs, list each rival fact in the four files (grep digits, $ and feature words), and match each to the input or to a marker on the same line
- `battlecard-split`: battlecard.md has a 'Safe to say to a buyer' section with no [to confirm] text in it, and any [to confirm] item sits under 'Check before saying'. Check it by: Open battlecard.md; grep -n the two headings and confirm no [to confirm] appears between 'Safe to say to a buyer' and the next heading
- `no-unsupported-claims`: No output calls a rival cheapest or claims a loss on price unless the user's inputs state a price for it; unknown price is written as 'depends on price [to confirm]'. Check it by: grep -n -i 'cheapest|cheaper|lose|loss' in gap-analysis.md and battlecard.md and compare each hit with the prices in the user's competitors input
- `map-evidence-rule`: positioning-map.md draws two axes only if at least two rivals are placed on each; otherwise it shows one axis or the exact words 'No map yet', and every axis end uses words from the user's inputs. Check it by: Open positioning-map.md, count rivals placed on each axis, and grep each axis-end word in the user's inputs
- `closing-sentences`: gap-analysis.md and positioning-map.md each end with one plain sentence on what the file says, and battlecard.md prints no folder path and at most one 'Next'. Check it by: tail -n 3 on gap-analysis.md and positioning-map.md; grep -c 'Next' and grep for '/' path strings in battlecard.md

## Try it

> Run the competitor-teardown autopilot. My product is: <describe it>. The competitors are: <names and what you know>
