# Installs or updates the Conclave OS plugin globally in Antigravity (~/.gemini/config/plugins/conclave-os)
$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
$TargetDir = Join-Path $HOME ".gemini\config\plugins\conclave-os"

Write-Host "[CONCLAVE-OS] Syncing plugin bundle to $TargetDir ..." -ForegroundColor Cyan

New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
New-Item -ItemType Directory -Force -Path (Join-Path $TargetDir "assets") | Out-Null
New-Item -ItemType Directory -Force -Path (Join-Path $TargetDir "skills") | Out-Null
New-Item -ItemType Directory -Force -Path (Join-Path $TargetDir "personas") | Out-Null

Copy-Item -Force (Join-Path $RepoRoot "plugin\plugin.json") $TargetDir
Copy-Item -Force (Join-Path $RepoRoot "plugin\mcp_config.json") $TargetDir
Copy-Item -Force (Join-Path $RepoRoot "plugin\server.py") $TargetDir
Copy-Item -Force (Join-Path $RepoRoot "plugin\hud.html") $TargetDir
Copy-Item -Force (Join-Path $RepoRoot "plugin\assets\logo.svg") (Join-Path $TargetDir "assets\logo.svg")
Copy-Item -Force -Recurse (Join-Path $RepoRoot ".agents\skills\*") (Join-Path $TargetDir "skills")
Copy-Item -Force (Join-Path $RepoRoot "personas\*.md") (Join-Path $TargetDir "personas")

Write-Host "[CONCLAVE-OS] Installed cleanly. Open Antigravity side pane '+' -> 'Conclave HUD' or run /conclave." -ForegroundColor Green
