# Installs the skill for Claude Code. Usage: .\install.ps1 [-Dest <skills dir>]
param([string]$Dest = "$env:USERPROFILE\.claude\skills")
New-Item -ItemType Directory -Force $Dest | Out-Null
Copy-Item -Recurse -Force "$PSScriptRoot\skills\interactly-workflow-json-builder" $Dest
Write-Host "Installed to $Dest\interactly-workflow-json-builder"
