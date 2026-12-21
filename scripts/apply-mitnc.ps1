<#
.SYNOPSIS
  Apply the MIT + NO CLAUDE License (MITNC-1.0) to a repository.

.EXAMPLE
  .\scripts\apply-mitnc.ps1 -Holder "Jane Doe" -Path C:\src\myrepo

  Writes LICENSE with your copyright line, then reports package manifests whose
  license fields need updating. Uses the LICENSE next to this script when
  present, otherwise downloads it. Works on Windows PowerShell 5.1 and pwsh 7.
#>
[CmdletBinding()]
param(
  [Parameter(Mandatory = $true, Position = 0)][string]$Holder,
  [Parameter(Position = 1)][string]$Path = '.',
  [string]$Year = (Get-Date).Year.ToString(),
  [switch]$Force,
  [string]$LicenseUrl = 'https://raw.githubusercontent.com/the-shop/mitnc/main/LICENSE'
)
$ErrorActionPreference = 'Stop'

if ([string]::IsNullOrWhiteSpace($Holder)) { throw 'Holder must not be empty.' }
if ($Year -notmatch '^\d{4}(-\d{4})?$')    { throw "Bad year: $Year" }
if (-not (Test-Path -LiteralPath $Path -PathType Container)) { throw "Target directory not found: $Path" }
$target = (Resolve-Path -LiteralPath $Path).Path
$dest = Join-Path $target 'LICENSE'
if ((Test-Path -LiteralPath $dest) -and -not $Force) { throw "$dest already exists (use -Force to replace it)." }

# Run via irm | scriptblock, $PSScriptRoot is empty: always download then.
$local = if ($PSScriptRoot) { Join-Path (Split-Path -Parent $PSScriptRoot) 'LICENSE' } else { $null }
if ($local -and (Test-Path -LiteralPath $local) -and ((Get-Content -LiteralPath $local -Raw) -match 'MITNC-1\.0')) {
  $text = [IO.File]::ReadAllText($local)
} else {
  [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
  $text = (Invoke-WebRequest -UseBasicParsing -Uri $LicenseUrl).Content
}

if ($text -notmatch 'NO CLAUDE EXCLUSION') { throw 'License template looks wrong (Section 2 missing).' }
$text = $text -replace "`r`n", "`n"
$rx = [regex]'(?m)^Copyright \(c\) .*$'
if (-not $rx.IsMatch($text)) { throw 'License template has no copyright line.' }
$line = "Copyright (c) $Year $Holder"
$text = $rx.Replace($text, { param($m) $line }, 1)

# UTF-8 without BOM, LF endings: identical bytes to the bash script's output.
$tmp = "$dest.tmp"
[IO.File]::WriteAllText($tmp, $text, (New-Object Text.UTF8Encoding $false))
Move-Item -LiteralPath $tmp -Destination $dest -Force
Write-Host "wrote $dest  ($line)"

$notes = @()
$pkg = Join-Path $target 'package.json'
if ((Test-Path $pkg) -and ((Get-Content $pkg -Raw) -notmatch '"license":\s*"SEE LICENSE IN LICENSE"')) {
  $notes += 'package.json   -> "license": "SEE LICENSE IN LICENSE"' }
$cargo = Join-Path $target 'Cargo.toml'
if ((Test-Path $cargo) -and ((Get-Content $cargo -Raw) -notmatch '(?m)^license-file\s*=\s*"LICENSE"')) {
  $notes += 'Cargo.toml     -> license-file = "LICENSE"  (and remove any license = "...")' }
$py = Join-Path $target 'pyproject.toml'
if ((Test-Path $py) -and ((Get-Content $py -Raw) -notmatch 'LicenseRef-MITNC-1\.0')) {
  $notes += 'pyproject.toml -> license = "LicenseRef-MITNC-1.0" + license-files = ["LICENSE"]' }
if ($notes.Count) { Write-Host ''; Write-Host 'update package metadata:'; $notes | ForEach-Object { Write-Host "  $_" } }
