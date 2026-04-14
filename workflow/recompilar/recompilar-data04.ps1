param(
    [switch]$RefreshFromArchive,
    [string]$ArchivePath = (Join-Path $PSScriptRoot '..\..\data04.p'),
    [switch]$NoBuild,
    [switch]$Unsafe
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$root = Resolve-Path (Join-Path $PSScriptRoot '..') | Select-Object -ExpandProperty Path
$pythonScript = Join-Path $PSScriptRoot '_internal\melty_workflow.py'

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python nao foi encontrado no PATH. Instale o Python para usar o workflow."
}

$arguments = @(
    $pythonScript,
    '--root', $root
)

if ($RefreshFromArchive) {
    $resolvedArchive = Resolve-Path -LiteralPath $ArchivePath | Select-Object -ExpandProperty Path
    $arguments += @('--refresh-from-archive', $resolvedArchive)
}

if (-not $NoBuild) {
    $arguments += '--build'
}

if ($Unsafe) {
    $arguments += '--unsafe'
}

& python @arguments
if ($LASTEXITCODE -ne 0) {
    throw "Falha ao executar o workflow do data04."
}
