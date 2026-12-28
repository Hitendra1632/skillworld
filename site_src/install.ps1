# skillworld installer for Claude Code (Windows PowerShell)
#   irm __BASE__/install.ps1 -OutFile install.ps1; .\install.ps1 <skill> [<skill> ...]
# Options: -List  -Bundle <name>  -Autopilot <slug>  -ListAutopilots  -Flow <slug>  -ListFlows  -Path <slug>  -ListPaths  -All  -Native  -Schedule [-At 03:30]  -Unschedule  -Project  -Force
# (-Recipe and -ListRecipes still work: they are the old names of -Autopilot and -ListAutopilots)
# Installs into %USERPROFILE%\.claude\skills (or .\.claude\skills with -Project). No admin rights needed.
# A skill you have made your own (it has a .native folder) keeps your changes when you reinstall it.
param([Parameter(ValueFromRemainingArguments=$true)][string[]]$Skills,
      [switch]$List, [Alias('ListRecipes')][switch]$ListAutopilots, [Alias('Recipe')][string]$Autopilot, [switch]$ListFlows, [string]$Flow, [switch]$ListPaths, [string]$Path, [string]$Bundle, [switch]$All, [switch]$Native, [switch]$Schedule, [switch]$Unschedule, [string]$At = '03:30', [switch]$Project, [switch]$Force)
$ErrorActionPreference = 'Stop'
$Base = if ($env:SKILLWORLD_BASE) { $env:SKILLWORLD_BASE } else { '__BASE__' }
$Dest = if ($Project) { Join-Path (Get-Location) '.claude\skills' } else { Join-Path $HOME '.claude\skills' }
$Tmp  = Join-Path ([IO.Path]::GetTempPath()) ("skillworld-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $Tmp | Out-Null
try {
  $TaskName = 'skillworld-native-daily'
  if ($Unschedule) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    Write-Host 'The daily run is removed.'; return
  }
  if ($Schedule) {
    $tool = Join-Path $Dest 'skillworld-native\scripts\native.py'
    if (-not (Test-Path $tool)) { throw 'Install Native skills first: .\install.ps1 -Native' }
    if ($At -notmatch '^([01]\d|2[0-3]):[0-5]\d$') { throw 'Give the time as HH:mm, for example 03:30' }
    $yes = Read-Host "Run 'native daily' on this computer every day at $At? (yes/no)"
    if ($yes -ne 'yes') { Write-Host 'Nothing was scheduled.'; return }
    $py = (Get-Command python -ErrorAction Stop).Source
    $action = New-ScheduledTaskAction -Execute $py -Argument "`"$tool`" daily"
    Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger (New-ScheduledTaskTrigger -Daily -At $At) -Force | Out-Null
    Write-Host "Scheduled daily at $At. Remove it with: .\install.ps1 -Unschedule"; return
  }
  $sums = @{}
  $text = (Invoke-WebRequest -UseBasicParsing "$Base/downloads/checksums.txt").Content
  foreach ($line in $text -split "`n") { $p = $line.Trim() -split '\s+'; if ($p.Count -ge 2) { $sums[$p[1]] = $p[0] } }
  if ($List) { $sums.Keys | Where-Object { ($_ -notlike 'bundles/*') -and ($_ -notlike 'autopilots/*') -and ($_ -notlike 'recipes/*') -and ($_ -notlike 'flows/*') -and ($_ -ne 'native.zip') -and ($_ -ne 'skillworld.zip') } | ForEach-Object { $_ -replace '\.zip$','' } | Sort-Object; return }
  if ($ListAutopilots -or $Autopilot) {
    $tsv = (Invoke-WebRequest -UseBasicParsing "$Base/downloads/autopilots.tsv").Content -split "`n" | Where-Object { $_.Trim() }
    if ($ListAutopilots) { foreach ($l in $tsv) { $f = $l -split "`t"; '{0,-22} {1}' -f $f[0], $f[1] }; return }
  }
  if ($ListFlows -or $Flow) {
    $ftsv = (Invoke-WebRequest -UseBasicParsing "$Base/downloads/flows.tsv").Content -split "`n" | Where-Object { $_.Trim() }
    if ($ListFlows) { foreach ($l in $ftsv) { $f = $l -split "`t"; '{0,-24} {1}' -f $f[0], $f[1] }; return }
  }
  if ($ListPaths -or $Path) {
    $ptsv = (Invoke-WebRequest -UseBasicParsing "$Base/downloads/paths.tsv").Content -split "`n" | Where-Object { $_.Trim() }
    $rtsv2 = (Invoke-WebRequest -UseBasicParsing "$Base/downloads/autopilots.tsv").Content -split "`n" | Where-Object { $_.Trim() }
    if ($ListPaths) { foreach ($l in $ptsv) { $f = $l -split "`t"; '{0,-26} {1}' -f $f[0], $f[1] }; return }
  }
  $installed = 0; $skipped = 0
  function Get-Python {
    foreach ($p in 'python', 'python3') {
      $c = Get-Command $p -ErrorAction SilentlyContinue
      if ($c) { & $c.Source -c 'import sys; sys.exit(sys.version_info < (3, 9))' 2>$null; if ($LASTEXITCODE -eq 0) { return $c.Source } }
    }
  }
  function Get-NativeTool {
    foreach ($r in $Dest, (Join-Path $HOME '.claude\skills')) {
      $t = Join-Path $r 'skillworld-native\scripts'
      if (Test-Path (Join-Path $t 'merge.py')) { return $t }
    }
  }
  # Saves the new catalogue SKILL.md and rebuilds yours from it. Prints how many of your changes no longer fit.
  $rebuild = @'
import hashlib, json, os, sys, time
d, tool, name = sys.argv[1:4]
nd = os.path.join(d, ".native")
def read(p):
    try:
        with open(p, "rb") as f: return f.read()
    except OSError: return b""
new = read(os.path.join(d, "SKILL.md"))
sha = hashlib.sha256(new).hexdigest()
os.makedirs(os.path.join(nd, "upstream"), exist_ok=True)
with open(os.path.join(nd, "upstream", "SKILL.md"), "wb") as f: f.write(new)
try: info = json.loads(read(os.path.join(nd, "upstream.json")).decode("utf-8"))
except ValueError: info = {}
info["slug"] = info.get("slug") or name
info["source_hash"] = sha
info["installed"] = time.strftime("%Y-%m-%d")
with open(os.path.join(nd, "upstream.json"), "w") as f: json.dump(info, f, indent=1)
overlay = read(os.path.join(nd, "overlay.md")).decode("utf-8")
if info.get("reverted"):
    sys.exit(print(0))
if tool == "-":
    sys.exit(1 if "native:change" in overlay else print(0))
sys.dont_write_bytecode = True
sys.path.insert(0, tool)
import merge, review
good, red = review.safe_overlay(overlay, new.decode("utf-8"))
text, conflicts = merge.merge(new.decode("utf-8"), good, info["slug"], sha)
with open(os.path.join(d, "SKILL.md"), "wb") as f: f.write(text.encode("utf-8"))
print(len(conflicts) + len(red))
'@
  function Install-Folder([string]$src, [string]$name) {
    $target = Join-Path $Dest $name
    # An earlier reinstall that was cut off may have left the only copy of your changes here.
    $left = Join-Path $Dest ".$name.before-reinstall"
    if ((Test-Path (Join-Path $left '.native')) -and -not (Test-Path (Join-Path $target '.native'))) {
      if (Test-Path $target) { Remove-Item $target -Recurse -Force }
      Move-Item $left $target
    }
    if ((Test-Path $target) -and -not $Force) { Write-Host "  skipped $name (already installed; use -Force)"; $script:skipped++; return }
    $carried = Join-Path $src '.native'
    if (Test-Path $carried) { Remove-Item $carried -Recurse -Force }
    $conflicts = $null
    $mine = Join-Path $target '.native'
    if (Test-Path $mine) {
      Copy-Item $mine $carried -Recurse -Force
      $py = Get-Python; $tool = Get-NativeTool; if (-not $tool) { $tool = '-' }
      $ok = $false
      if ($py) {
        $helper = Join-Path $Tmp 'rebuild.py'; Set-Content -Path $helper -Value $rebuild -Encoding ASCII
        $conflicts = & $py $helper $src $tool $name; $ok = ($LASTEXITCODE -eq 0)
      }
      $overlay = Join-Path $mine 'overlay.md'
      if (-not $ok -and (Test-Path $overlay) -and (Select-String -Path $overlay -Pattern 'native:change' -Quiet)) {
        Copy-Item (Join-Path $target 'SKILL.md') (Join-Path $src 'SKILL.md') -Force
        Write-Host "  note: $name kept your tailored SKILL.md. Run: skillworld native rebuild $name"
      }
    }
    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    $bak = Join-Path $Dest ".$name.before-reinstall"
    if (Test-Path $bak) { Remove-Item $bak -Recurse -Force }
    if (Test-Path $target) { Move-Item $target $bak }
    Move-Item $src $target
    if (Test-Path $bak) { Remove-Item $bak -Recurse -Force }
    Write-Host "  installed $name"; $script:installed++
    if (Test-Path (Join-Path $target '.native')) { Write-Host "  kept your own changes to $name" }
    if ($conflicts -and "$conflicts" -ne '0') {
      Write-Host "  $conflicts of your changes no longer fit the new $name. Nothing was deleted. See: skillworld native review"
      $t = Get-NativeTool
      if ($t -and (Test-Path (Join-Path $t 'native.py'))) { & (Get-Python) (Join-Path $t 'native.py') rebuild $name | Out-Null }
    }
  }
  function Expand-Verified([string]$rel) {
    if (-not $sums.ContainsKey($rel)) { Write-Host "  not found: $rel (use -List)"; return }
    $zip = Join-Path $Tmp 'dl.zip'
    Invoke-WebRequest -UseBasicParsing "$Base/downloads/$rel" -OutFile $zip
    $got = (Get-FileHash $zip -Algorithm SHA256).Hash.ToLower()
    if ($got -ne $sums[$rel]) { throw "Checksum mismatch for $rel. Nothing was installed from it." }
    $ex = Join-Path $Tmp ([guid]::NewGuid()); Expand-Archive $zip -DestinationPath $ex
    return $ex
  }
  function Install-Zip([string]$rel) {
    $ex = Expand-Verified $rel
    if (-not $ex) { return }
    foreach ($d in Get-ChildItem $ex -Directory) { Install-Folder $d.FullName $d.Name }
  }
  # Native skills: the skill folder (with its scripts) plus a small "skillworld" command in .skillworld\bin.
  function Install-Native {
    $py = Get-Python
    if (-not $py) { throw '-Native needs Python 3.9 or newer' }
    $ex = Expand-Verified 'native.zip'
    if (-not $ex) { return }
    $src = Join-Path $ex 'native'; $stage = Join-Path $ex 'skillworld-native'
    if (-not (Test-Path (Join-Path $src 'skill\SKILL.md'))) { throw 'native.zip has no skill in it; nothing was installed from it' }
    Copy-Item (Join-Path $src 'skill') $stage -Recurse
    $scripts = Join-Path $stage 'scripts'; New-Item -ItemType Directory -Force -Path $scripts | Out-Null
    Get-ChildItem $src -Force | Where-Object { $_.Name -ne 'skill' } | Copy-Item -Destination $scripts -Recurse -Force
    Install-Folder $stage 'skillworld-native'
    $bin = Join-Path $HOME '.skillworld\bin'; New-Item -ItemType Directory -Force -Path $bin | Out-Null
    $tool = Join-Path $Dest 'skillworld-native\scripts\native.py'
    $cmd = "@echo off`r`nif not `"%1`"==`"native`" (echo Usage: skillworld native ^<command^> & exit /b 2)`r`n`"$py`" `"$tool`" %2 %3 %4 %5 %6 %7 %8 %9`r`n"
    Set-Content -Path (Join-Path $bin 'skillworld.cmd') -Value $cmd -Encoding Default
    Write-Host "`nNative skills is ready. First run:  $bin\skillworld.cmd native init"
    Write-Host "To type just 'skillworld', add $bin to your PATH yourself (the installer never changes it)."
  }
  Write-Host "Installing into $Dest"
  if ($Native) {
    Install-Native
    if (-not ($Skills -or $Path -or $Flow -or $Autopilot -or $Bundle -or $All)) { Write-Host "`nDone: $installed installed, $skipped skipped."; return }
  }
  if ($Path) {
    if ($Path -notmatch '^[a-z0-9]+(-[a-z0-9]+)*$') { throw "'$Path' is not a valid path name (use -ListPaths)" }
    $prow = $ptsv | Where-Object { ($_ -split "`t")[0] -eq $Path } | Select-Object -First 1
    if (-not $prow) { throw "No path called $Path (use -ListPaths)" }
    $pf = $prow -split "`t"
    Install-Zip "autopilots/autopilot-judge.zip"   # the independent checker every autopilot calls at the end
    Install-Zip "autopilots/autopilot-connect.zip"   # asks what you can connect
    foreach ($rs in ($pf[2] -split ' ')) {
      if ($rs -notmatch '^[a-z0-9]+(-[a-z0-9]+)*$') { continue }
      $rrow = $rtsv2 | Where-Object { ($_ -split "`t")[0] -eq $rs } | Select-Object -First 1
      if (-not $rrow) { Write-Host "  autopilot $rs is not available right now"; continue }
      Install-Zip "autopilots/autopilot-$rs.zip"
      foreach ($s in (($rrow -split "`t")[2] -split ' ')) { if ($s -match '^[a-z0-9][a-z0-9._-]*$') { Install-Zip "$s.zip" } }
    }
    Write-Host "`nThen start Claude Code and run the first autopilot, then the next: $($pf[3])"
  }
  elseif ($Flow) {
    if ($Flow -notmatch '^[a-z0-9]+(-[a-z0-9]+)*$') { throw "'$Flow' is not a valid workflow name (use -ListFlows)" }
    $row = $ftsv | Where-Object { ($_ -split "`t")[0] -eq $Flow } | Select-Object -First 1
    if (-not $row) { throw "No workflow called $Flow (use -ListFlows)" }
    $f = $row -split "`t"
    Install-Zip "flows/flow-$Flow.zip"
    foreach ($s in ($f[2] -split ' ')) { if ($s -match '^((autopilots|recipes)/)?[a-z0-9][a-z0-9._-]*$') { Install-Zip "$s.zip" } }
    Write-Host "`nThen start Claude Code and say: $($f[3])"
  }
  elseif ($Autopilot) {
    if ($Autopilot -notmatch '^[a-z0-9]+(-[a-z0-9]+)*$') { throw "'$Autopilot' is not a valid autopilot name (use -ListAutopilots)" }
    $row = $tsv | Where-Object { ($_ -split "`t")[0] -eq $Autopilot } | Select-Object -First 1
    if (-not $row) { throw "No autopilot called $Autopilot (use -ListAutopilots)" }
    $f = $row -split "`t"
    Install-Zip "autopilots/autopilot-$Autopilot.zip"
    Install-Zip "autopilots/autopilot-judge.zip"   # the independent checker (skill name autopilot-judge)
    Install-Zip "autopilots/autopilot-connect.zip"   # asks what you can connect
    foreach ($s in ($f[2] -split ' ')) { if ($s -match '^[a-z0-9][a-z0-9._-]*$') { Install-Zip "$s.zip" } }
    Write-Host "`nThen start Claude Code and say: $($f[3])"
  }
  elseif ($Bundle) { Install-Zip "bundles/$Bundle.zip" }
  elseif ($All) { $sums.Keys | Where-Object { ($_ -notlike 'bundles/*') -and ($_ -notlike 'autopilots/*') -and ($_ -notlike 'recipes/*') -and ($_ -notlike 'flows/*') -and ($_ -ne 'native.zip') -and ($_ -ne 'skillworld.zip') } | Sort-Object | ForEach-Object { Install-Zip $_ } }
  elseif ($Skills) { foreach ($s in $Skills) { if ($s -match '^[a-z0-9][a-z0-9._-]*$' -and $s -ne 'native') { Install-Zip "$s.zip" } else { Write-Host "  skipped '$s' (not a valid skill name)" } } }
  else { Write-Host 'Usage: .\install.ps1 <skill> [<skill> ...] | -List | -Bundle top-25 | -All  [-Project] [-Force]'; return }
  Write-Host "`nDone: $installed installed, $skipped skipped."
  if ($installed -gt 0) { Write-Host 'Start a new Claude Code session and Claude will use them when they fit.' }
} finally { Remove-Item $Tmp -Recurse -Force -ErrorAction SilentlyContinue }
