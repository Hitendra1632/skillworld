#!/usr/bin/env bash
# skillworld installer for Claude Code (macOS / Linux)
#   curl -fsSL __BASE__/install.sh | bash -s -- <skill> [<skill> ...]
# (--recipe and --list-recipes still work: they are the old names of --autopilot and --list-autopilots)
# Options: --list  --bundle <name>  --autopilot <slug>  --list-autopilots  --flow <slug>  --list-flows  --path <slug>  --list-paths  --section <name>  --all  --project  --force  --help
# Installs into ~/.claude/skills (or ./.claude/skills with --project). Never uses sudo.
set -euo pipefail

BASE="${SKILLWORLD_BASE:-__BASE__}"
DEST="$HOME/.claude/skills"
FORCE=0; MODE=skills; BUNDLE=""; AUTOPILOT=""; FLOW=""; PATHSLUG=""; SLUGS=()

say()  { printf '%s\n' "$*"; }
fail() { printf 'Error: %s\n' "$*" >&2; exit 1; }
usage() {
  say "skillworld installer: puts skills into $DEST"
  say ""
  say "  install.sh <skill> [<skill> ...]   install one or more skills"
  say "  install.sh --list                  show every skill name"
  say "  install.sh --bundle top-25         install a starter bundle (or a category bundle)"
  say "  install.sh --autopilot <slug>      install a whole autopilot: its conductor, the checker (autopilot-judge) and every skill it needs"
  say "  install.sh --list-autopilots       show the autopilots"
  say "  install.sh --flow <slug>           install a whole workflow: its conductor, its autopilots and every skill"
  say "  install.sh --list-flows            show the workflows"
  say "  install.sh --path <slug>           install every autopilot in a path (autopilots in order)"
  say "  install.sh --list-paths            show the paths"
  say "  install.sh --section <name>        install every autopilot in one section of the site"
  say "  install.sh --all                   install the whole catalogue"
  say "  install.sh --project <skill>       install into ./.claude/skills (this project only)"
  say "  install.sh --force <skill>         replace a skill that is already installed"
}

LIST=""
while [ $# -gt 0 ]; do
  case "$1" in
    --force) FORCE=1 ;;
    --project) DEST="$PWD/.claude/skills" ;;
    --list) MODE=list ;;
    --all) MODE=all ;;
    --list-autopilots|--list-recipes) MODE=listautopilots ;;
    --list-flows) MODE=listflows ;;
    --list-paths) MODE=listpaths ;;
    --section) shift; [ $# -gt 0 ] || fail "--section needs a name, for example launch-and-sell"; MODE=path; PATHSLUG="$1"; LIST=sections ;;
    --path) shift; [ $# -gt 0 ] || fail "--path needs a name, for example idea-to-first-customer"; MODE=path; PATHSLUG="$1" ;;
    --flow) shift; [ $# -gt 0 ] || fail "--flow needs a name, for example zero-to-launch"; MODE=flow; FLOW="$1" ;;
    --autopilot|--recipe) shift; [ $# -gt 0 ] || fail "--autopilot needs a name, for example launch-a-product"; MODE=autopilot; AUTOPILOT="$1" ;;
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
  awk '{print $2}' "$TMP/checksums.txt" | grep -v '^bundles/' | grep -v '^autopilots/' | grep -v '^recipes/' | grep -v '^flows/' | sed 's/\.zip$//' | sort
  exit 0
fi
if [ "$MODE" = listautopilots ] || [ "$MODE" = autopilot ]; then
  curl -fsSL "$BASE/downloads/autopilots.tsv" -o "$TMP/autopilots.tsv" || fail "could not read the autopilot list from $BASE"
fi
if [ "$MODE" = listpaths ] || [ "$MODE" = path ]; then
  curl -fsSL "$BASE/downloads/${LIST:-paths}.tsv" -o "$TMP/${LIST:-paths}.tsv" || fail "could not read the path list from $BASE"
  curl -fsSL "$BASE/downloads/autopilots.tsv" -o "$TMP/autopilots.tsv" || fail "could not read the autopilot list from $BASE"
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
if [ "$MODE" = listautopilots ]; then
  awk -F'\t' '{printf "%-22s %s\n", $1, $2}' "$TMP/autopilots.tsv"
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
          done < <(awk '{print $2}' "$TMP/checksums.txt" | grep -v '^bundles/' | grep -v '^autopilots/' | grep -v '^recipes/' | grep -v '^flows/' | sed 's/\.zip$//') ;;
  autopilot) [[ "$AUTOPILOT" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || fail "'$AUTOPILOT' is not a valid autopilot name (try --list-autopilots)"
          line="$(awk -F'\t' -v r="$AUTOPILOT" '$1==r' "$TMP/autopilots.tsv")"
          [ -n "$line" ] || fail "no autopilot called $AUTOPILOT (try --list-autopilots)"
          needs="$(printf '%s' "$line" | awk -F'\t' '{print $3}')"
          say "Installing autopilot $AUTOPILOT into $DEST: the conductor, the checker (autopilot-judge) and its skills"
          fetch "autopilots/autopilot-$AUTOPILOT.zip" || exit 1
          fetch "autopilots/autopilot-judge.zip" || say "  could not install the checker (autopilot-judge); the autopilot will say so and check its own work instead, which is weaker"
          fetch "autopilots/autopilot-connect.zip" || say "  could not install autopilot-connect; the autopilot will ask about connections itself"
          [ -e "$DEST/recipe-$AUTOPILOT" ] && say "  note: an older copy named recipe-$AUTOPILOT is installed. It does the same job, so you can delete the old folder."
          for s in $needs; do
            [[ "$s" =~ ^[a-z0-9][a-z0-9._-]*$ ]] || { say "  skipped '$s' (not a valid skill name)"; continue; }
            fetch "$s.zip" || say "  could not install $s; the autopilot will tell you if it needs it"
          done
          say ""; say "Then start Claude Code and say: $(printf '%s' "$line" | awk -F'\t' '{print $4}')" ;;
  path)   [[ "$PATHSLUG" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || fail "'$PATHSLUG' is not a valid path name (try --list-paths)"
          pline="$(awk -F'\t' -v r="$PATHSLUG" '$1==r' "$TMP/${LIST:-paths}.tsv")"
          [ -n "$pline" ] || fail "no path called $PATHSLUG (try --list-paths)"
          say "Installing $PATHSLUG into $DEST: every autopilot in it"
          fetch "autopilots/autopilot-judge.zip" || say "  could not install the checker (autopilot-judge); the autopilots will say so and check their own work instead, which is weaker"
          fetch "autopilots/autopilot-connect.zip" || say "  could not install autopilot-connect; the autopilot will ask about connections itself"
          for rs in $(printf '%s' "$pline" | awk -F'\t' '{print $3}'); do
            [[ "$rs" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || { say "  skipped '$rs'"; continue; }
            rline="$(awk -F'\t' -v r="$rs" '$1==r' "$TMP/autopilots.tsv")"
            [ -n "$rline" ] || { say "  autopilot $rs is not available right now"; continue; }
            fetch "autopilots/autopilot-$rs.zip" || true
            for s in $(printf '%s' "$rline" | awk -F'\t' '{print $3}'); do
              [[ "$s" =~ ^[a-z0-9][a-z0-9._-]*$ ]] || continue
              fetch "$s.zip" || true
            done
          done
          say ""; say "Then start Claude Code and run the first autopilot, then the next: $(printf '%s' "$pline" | awk -F'\t' '{print $4}')" ;;
  flow)   [[ "$FLOW" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || fail "'$FLOW' is not a valid workflow name (try --list-flows)"
          line="$(awk -F'\t' -v r="$FLOW" '$1==r' "$TMP/flows.tsv")"
          [ -n "$line" ] || fail "no workflow called $FLOW (try --list-flows)"
          needs="$(printf '%s' "$line" | awk -F'\t' '{print $3}')"
          say "Installing workflow $FLOW into $DEST: the conductor, its autopilots and every skill"
          fetch "flows/flow-$FLOW.zip" || exit 1
          for s in $needs; do
            [[ "$s" =~ ^((autopilots|recipes)/)?[a-z0-9][a-z0-9._-]*$ ]] || { say "  skipped '$s' (not a valid name)"; continue; }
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
