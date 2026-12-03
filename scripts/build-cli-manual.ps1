# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
<#
FR : Publier le manuel DITA FR/EN en quatre formats, sans installer d'outil.
Une destination neuve conserve intermédiaires, empreintes, erreurs et journaux.
Le moteur vérifie les chemins et refuse une publication incomplète.
EN: Publish both DITA languages to four formats without installing tools.
A new output folder retains intermediates, hashes, errors and logs.
The engine checks path boundaries and fails an incomplete publication.
#>
[CmdletBinding()]
param(
    [Alias('OutputRoot')]
    [string]$Output = '',
    [string]$ToolsConfig = 'local/doc-tools/manual-tools.json',
    [string]$Python = ''
)
$ErrorActionPreference = 'Stop'
$projectRoot = [IO.Path]::GetFullPath((Split-Path -Parent $PSScriptRoot))
if (-not $Python) { $Python = Join-Path $projectRoot '.venv/Scripts/python.exe' }
if (-not [IO.Path]::IsPathRooted($Python)) { $Python = Join-Path $projectRoot $Python }
if (-not $Output) { $Output = 'local/manuals-' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + ([guid]::NewGuid().ToString('N').Substring(0,8)) }
if (-not (Test-Path -LiteralPath $Python -PathType Leaf)) {
    throw 'Python absent : préparer les prérequis du manuel. / Python missing: prepare the manual prerequisites.'
}
# FR : Changer seulement le dossier de ce processus, puis le restaurer.
# EN: Change only this process working directory and restore it on every exit.
Push-Location -LiteralPath $projectRoot
try {
    & $Python (Join-Path $projectRoot 'scripts/publish_dita_manual.py') --config $ToolsConfig --output $Output
    $publicationExit = $LASTEXITCODE
} finally {
    Pop-Location
}
exit $publicationExit
