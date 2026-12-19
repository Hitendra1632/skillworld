#!/usr/bin/env bash
# skillworld installer for Claude Code (macOS / Linux)
#   curl -fsSL __BASE__/install.sh | bash -s -- <skill> [<skill> ...]
# Options: --list  --bundle <name>  --recipe <slug>  --list-recipes  --flow <slug>  --list-flows  --path <slug>  --list-paths  --all  --project  --force  --help
# Installs into ~/.claude/skills (or ./.claude/skills with --project). Never uses sudo.
set -euo pipefail

BASE="${SKILLWORLD_BASE:-__BASE__}"
DEST="$HOME/.claude/skills"
FORCE=0; MODE=skills; BUNDLE=""; RECIPE=""; FLOW=""; PATHSLUG=""; SLUGS=()

say()  { printf '%s\n' "$*"; }
fail() { printf 'Error: %s\n' "$*" >&2; exit 1; }
usage() {
  say "skillworld installer: puts skills into $DEST"
  say ""
  say "  install.sh <skill> [<skill> ...]   install one or more skills"
  say "  install.sh --list                  show every skill name"
  say "  install.sh --bundle top-25         install a starter bundle (or a category bundle)"
  say "  install.sh --recipe <slug>         install a whole recipe: its conductor and every skill it needs"
  say "  install.sh --list-recipes          show the recipes"
  say "  install.sh --flow <slug>           install a whole workflow: its conductor, its recipes and every skill"
  say "  install.sh --list-flows            show the workflows"
  say "  install.sh --path <slug>           install every recipe in a path (recipes in order)"
  say "  install.sh --list-paths            show the paths"
  say "  install.sh --all                   install the whole catalogue"
  say "  install.sh --project <skill>       install into ./.claude/skills (this project only)"
  say "  install.sh --force <skill>         replace a skill that is already installed"
}

while [ $# -gt 0 ]; do
  case "$1" in
    --force) FORCE=1 ;;
    --project) DEST="$PWD/.claude/skills" ;;
    --list) MODE=list ;;
    --all) MODE=all ;;
    --list-recipes) MODE=listrecipes ;;
    --list-flows) MODE=listflows ;;
    --list-paths) MODE=listpaths ;;
    --path) shift; [ $# -gt 0 ] || fail "--path needs a name, for example idea-to-first-customer"; MODE=path; PATHSLUG="$1" ;;
    --flow) shift; [ $# -gt 0 ] || fail "--flow needs a name, for example zero-to-launch"; MODE=flow; FLOW="$1" ;;
    --recipe) shift; [ $# -gt 0 ] || fail "--recipe needs a name, for example launch-a-product"; MODE=recipe; RECIPE="$1" ;;
    --bundle) shift; [ $# -gt 0 ] || fail "--bundle needs a name, for example top-25"; MODE=bundle; BUNDLE="$1" ;;
    -h|--help) usage; exit 0 ;;
    -*) fail "unknown option $1 (try --help)" ;;
    *) SLUGS+=("$1") ;;
  esac
  shift
done

command -v curl  >/dev/null || fail "curl is required"
command -v unzip >/dev/null || fail "unzip is required"
# Pick a SHA-256 tool that actually runs (a tool can exist on PATH but be broken).
HASHER=""
for h in "sha256sum" "shasum -a 256" "openssl dgst -sha256 -r"; do
  out="$(printf abc | $h 2>/dev/null | cut -d' ' -f1 || true)"
  if [ "$out" = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad" ]; then HASHER="$h"; break; fi
done
[ -n "$HASHER" ] || fail "no working SHA-256 tool found (need sha256sum, shasum or openssl) to verify downloads"
sha() { $HASHER < "$1" | cut -d' ' -f1; }

TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
curl -fsSL "$BASE/downloads/checksums.txt" -o "$TMP/checksums.txt" || fail "could not reach $BASE"

if [ "$MODE" = list ]; then
  awk '{print $2}' "$TMP/checksums.txt" | grep -v '^bundles/' | grep -v '^recipes/' | grep -v '^flows/' | sed 's/\.zip$//' | sort
  exit 0
fi
if [ "$MODE" = listrecipes ] || [ "$MODE" = recipe ]; then
  curl -fsSL "$BASE/downloads/recipes.tsv" -o "$TMP/recipes.tsv" || fail "could not read the recipe list from $BASE"
fi
if [ "$MODE" = listpaths ] || [ "$MODE" = path ]; then
  curl -fsSL "$BASE/downloads/paths.tsv" -o "$TMP/paths.tsv" || fail "could not read the path list from $BASE"
  curl -fsSL "$BASE/downloads/recipes.tsv" -o "$TMP/recipes.tsv" || fail "could not read the recipe list from $BASE"
fi
if [ "$MODE" = listpaths ]; then
  awk -F'\t' '{printf "%-26s %s\n", $1, $2}' "$TMP/paths.tsv"
  exit 0
fi
if [ "$MODE" = listflows ] || [ "$MODE" = flow ]; then
  curl -fsSL "$BASE/downloads/flows.tsv" -o "$TMP/flows.tsv" || fail "could not read the workflow list from $BASE"
fi
if [ "$MODE" = listflows ]; then
  awk -F'\t' '{printf "%-24s %s\n", $1, $2}' "$TMP/flows.tsv"
  exit 0
fi
if [ "$MODE" = listrecipes ]; then
  awk -F'\t' '{printf "%-22s %s\n", $1, $2}' "$TMP/recipes.tsv"
  exit 0
fi

INSTALLED=0; SKIPPED=0

# Unpack one verified zip: every top-level folder becomes a skill folder under $DEST.
unpack() {
  local zip="$1" ex="$TMP/ex.$RANDOM"
  mkdir -p "$ex"
  if unzip -Z1 "$zip" | grep -qE '(^/|(^|/)\.\.(/|$))'; then fail "unsafe path inside $zip"; fi
  unzip -q "$zip" -d "$ex"
  mkdir -p "$DEST"
  for dir in "$ex"/*/; do
    [ -d "$dir" ] || continue
    local name; name="$(basename "$dir")"
    if [ -e "$DEST/$name" ] && [ "$FORCE" -ne 1 ]; then
      say "  skipped $name (already installed; add --force to replace)"; SKIPPED=$((SKIPPED+1)); continue
    fi
    rm -rf "${DEST:?}/$name"; mv "$dir" "$DEST/$name"
    say "  installed $name"; INSTALLED=$((INSTALLED+1))
  done
}

# Download a zip by its path under /downloads, check its SHA-256, then unpack it.
fetch() {
  local rel="$1" want got out="$TMP/dl.zip"
  want="$(awk -v f="$rel" '$2==f{print $1}' "$TMP/checksums.txt")"
  [ -n "$want" ] || { say "  not found: ${rel%.zip}  (run with --list to see names)"; return 1; }
  curl -fsSL "$BASE/downloads/$rel" -o "$out" || { say "  download failed: $rel"; return 1; }
  got="$(sha "$out")"
  [ "$got" = "$want" ] || fail "checksum mismatch for $rel (expected $want, got $got). Nothing was installed from it."
  unpack "$out"
}

case "$MODE" in
  bundle) say "Installing bundle $BUNDLE into $DEST"; fetch "bundles/$BUNDLE.zip" || exit 1 ;;
  all)    say "Installing every skill into $DEST (this can take a minute)"
          while read -r name; do
            [ "$name" = "bundles" ] && continue
            fetch "$name.zip" || true
          done < <(awk '{print $2}' "$TMP/checksums.txt" | grep -v '^bundles/' | grep -v '^recipes/' | grep -v '^flows/' | sed 's/\.zip$//') ;;
  recipe) [[ "$RECIPE" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || fail "'$RECIPE' is not a valid recipe name (try --list-recipes)"
          line="$(awk -F'\t' -v r="$RECIPE" '$1==r' "$TMP/recipes.tsv")"
          [ -n "$line" ] || fail "no recipe called $RECIPE (try --list-recipes)"
          needs="$(printf '%s' "$line" | awk -F'\t' '{print $3}')"
          say "Installing recipe $RECIPE into $DEST: the conductor plus its skills"
          fetch "recipes/recipe-$RECIPE.zip" || exit 1
          for s in $needs; do
            [[ "$s" =~ ^[a-z0-9][a-z0-9._-]*$ ]] || { say "  skipped '$s' (not a valid skill name)"; continue; }
            fetch "$s.zip" || say "  could not install $s; the recipe will tell you if it needs it"
          done
          say ""; say "Then start Claude Code and say: $(printf '%s' "$line" | awk -F'\t' '{print $4}')" ;;
  path)   [[ "$PATHSLUG" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || fail "'$PATHSLUG' is not a valid path name (try --list-paths)"
          pline="$(awk -F'\t' -v r="$PATHSLUG" '$1==r' "$TMP/paths.tsv")"
          [ -n "$pline" ] || fail "no path called $PATHSLUG (try --list-paths)"
          say "Installing path $PATHSLUG into $DEST: every recipe, in order"
          for rs in $(printf '%s' "$pline" | awk -F'\t' '{print $3}'); do
            [[ "$rs" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || { say "  skipped '$rs'"; continue; }
            rline="$(awk -F'\t' -v r="$rs" '$1==r' "$TMP/recipes.tsv")"
            [ -n "$rline" ] || { say "  recipe $rs is not available right now"; continue; }
            fetch "recipes/recipe-$rs.zip" || true
            for s in $(printf '%s' "$rline" | awk -F'\t' '{print $3}'); do
              [[ "$s" =~ ^[a-z0-9][a-z0-9._-]*$ ]] || continue
              fetch "$s.zip" || true
            done
          done
          say ""; say "Then start Claude Code and run the first recipe, then the next: $(printf '%s' "$pline" | awk -F'\t' '{print $4}')" ;;
  flow)   [[ "$FLOW" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || fail "'$FLOW' is not a valid workflow name (try --list-flows)"
          line="$(awk -F'\t' -v r="$FLOW" '$1==r' "$TMP/flows.tsv")"
          [ -n "$line" ] || fail "no workflow called $FLOW (try --list-flows)"
          needs="$(printf '%s' "$line" | awk -F'\t' '{print $3}')"
          say "Installing workflow $FLOW into $DEST: the conductor, its recipes and every skill"
          fetch "flows/flow-$FLOW.zip" || exit 1
          for s in $needs; do
            [[ "$s" =~ ^(recipes/)?[a-z0-9][a-z0-9._-]*$ ]] || { say "  skipped '$s' (not a valid name)"; continue; }
            fetch "$s.zip" || say "  could not install $s; the workflow will tell you if it needs it"
          done
          say ""; say "Then start Claude Code and say: $(printf '%s' "$line" | awk -F'\t' '{print $4}')" ;;
  *)      [ ${#SLUGS[@]} -gt 0 ] || { usage; exit 1; }
          say "Installing into $DEST"
          for s in "${SLUGS[@]}"; do
            [[ "$s" =~ ^[a-z0-9][a-z0-9._-]*$ ]] || { say "  skipped '$s' (not a valid skill name)"; continue; }
            fetch "$s.zip" || true
          done ;;
esac

say ""
say "Done: $INSTALLED installed, $SKIPPED skipped."
[ "$INSTALLED" -gt 0 ] && say "Start a new Claude Code session and Claude will use them when they fit. Tip: ask for a skill by name."
exit 0
