# skillworld installer for Claude Code (Windows PowerShell)
#   irm __BASE__/install.ps1 -OutFile install.ps1; .\install.ps1 <skill> [<skill> ...]
# Options: -List  -Bundle <name>  -Autopilot <slug>  -ListAutopilots  -Flow <slug>  -ListFlows  -Path <slug>  -ListPaths  -All  -Project  -Force
# (-Recipe and -ListRecipes still work: they are the old names of -Autopilot and -ListAutopilots)
# Installs into %USERPROFILE%\.claude\skills (or .\.claude\skills with -Project). No admin rights needed.
param([Parameter(ValueFromRemainingArguments=$true)][string[]]$Skills,
      [switch]$List, [Alias('ListRecipes')][switch]$ListAutopilots, [Alias('Recipe')][string]$Autopilot, [switch]$ListFlows, [string]$Flow, [switch]$ListPaths, [string]$Path, [string]$Bundle, [switch]$All, [switch]$Project, [switch]$Force)
$ErrorActionPreference = 'Stop'
$Base = if ($env:SKILLWORLD_BASE) { $env:SKILLWORLD_BASE } else { '__BASE__' }
$Dest = if ($Project) { Join-Path (Get-Location) '.claude\skills' } else { Join-Path $HOME '.claude\skills' }
$Tmp  = Join-Path ([IO.Path]::GetTempPath()) ("skillworld-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $Tmp | Out-Null
try {
  $sums = @{}
  $text = (Invoke-WebRequest -UseBasicParsing "$Base/downloads/checksums.txt").Content
  foreach ($line in $text -split "`n") { $p = $line.Trim() -split '\s+'; if ($p.Count -ge 2) { $sums[$p[1]] = $p[0] } }
  if ($List) { $sums.Keys | Where-Object { ($_ -notlike 'bundles/*') -and ($_ -notlike 'autopilots/*') -and ($_ -notlike 'recipes/*') -and ($_ -notlike 'flows/*') } | ForEach-Object { $_ -replace '\.zip$','' } | Sort-Object; return }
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
  function Install-Zip([string]$rel) {
    if (-not $sums.ContainsKey($rel)) { Write-Host "  not found: $rel (use -List)"; return }
    $zip = Join-Path $Tmp 'dl.zip'
    Invoke-WebRequest -UseBasicParsing "$Base/downloads/$rel" -OutFile $zip
    $got = (Get-FileHash $zip -Algorithm SHA256).Hash.ToLower()
    if ($got -ne $sums[$rel]) { throw "Checksum mismatch for $rel. Nothing was installed from it." }
    $ex = Join-Path $Tmp ([guid]::NewGuid()); Expand-Archive $zip -DestinationPath $ex
    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    foreach ($d in Get-ChildItem $ex -Directory) {
      $target = Join-Path $Dest $d.Name
      if ((Test-Path $target) -and -not $Force) { Write-Host "  skipped $($d.Name) (already installed; use -Force)"; $script:skipped++; continue }
      if (Test-Path $target) { Remove-Item $target -Recurse -Force }
      Move-Item $d.FullName $target; Write-Host "  installed $($d.Name)"; $script:installed++
    }
  }
  Write-Host "Installing into $Dest"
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
  elseif ($All) { $sums.Keys | Where-Object { ($_ -notlike 'bundles/*') -and ($_ -notlike 'autopilots/*') -and ($_ -notlike 'recipes/*') -and ($_ -notlike 'flows/*') } | Sort-Object | ForEach-Object { Install-Zip $_ } }
  elseif ($Skills) { foreach ($s in $Skills) { if ($s -match '^[a-z0-9][a-z0-9._-]*$') { Install-Zip "$s.zip" } else { Write-Host "  skipped '$s' (not a valid skill name)" } } }
  else { Write-Host 'Usage: .\install.ps1 <skill> [<skill> ...] | -List | -Bundle top-25 | -All  [-Project] [-Force]'; return }
  Write-Host "`nDone: $installed installed, $skipped skipped."
  if ($installed -gt 0) { Write-Host 'Start a new Claude Code session and Claude will use them when they fit.' }
} finally { Remove-Item $Tmp -Recurse -Force -ErrorAction SilentlyContinue }
