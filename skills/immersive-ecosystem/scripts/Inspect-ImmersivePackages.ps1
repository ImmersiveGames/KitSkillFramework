param(
    [Parameter(Mandatory = $true)][string]$ProjectRoot
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath $ProjectRoot).Path
$manifestPath = Join-Path $root 'Packages/manifest.json'
$versionPath = Join-Path $root 'ProjectSettings/ProjectVersion.txt'
$lockPath = Join-Path $root 'Packages/packages-lock.json'
if (-not (Test-Path -LiteralPath $manifestPath -PathType Leaf)) { throw "Unity manifest not found: $manifestPath" }
$manifest = Get-Content -Raw -LiteralPath $manifestPath | ConvertFrom-Json
$lock = if (Test-Path -LiteralPath $lockPath) { Get-Content -Raw -LiteralPath $lockPath | ConvertFrom-Json } else { $null }
$editor = if (Test-Path -LiteralPath $versionPath) { (Get-Content -LiteralPath $versionPath | Select-String 'm_EditorVersion:').ToString().Trim() } else { 'UNKNOWN' }
Write-Output "PROJECT=$root"
Write-Output "UNITY=$editor"
Write-Output "LOCK_PRESENT=$([bool]$lock)"
$names = @('com.immersive.framework','com.immersive.foundation','com.immersive.logging','com.immersive.audio','com.immersive.pooling')
foreach ($name in $names) {
    $entry = $manifest.dependencies.PSObject.Properties[$name]
    $locked = if ($lock) { $lock.dependencies.PSObject.Properties[$name] } else { $null }
    $declared = if ($entry) { [string]$entry.Value } else { '(not declared directly)' }
    $resolved = if ($locked) { [string]$locked.Value.version } else { '(not in lock)' }
    $source = if ($locked) { [string]$locked.Value.source } else { '(unknown)' }
    $embeddedPath = Join-Path $root ('Packages/' + $name + '/package.json')
    $embedded = if (Test-Path -LiteralPath $embeddedPath -PathType Leaf) { (Get-Content -Raw -LiteralPath $embeddedPath | ConvertFrom-Json).version } else { '(none)' }
    Write-Output "PACKAGE=$name DECLARED=$declared LOCK_VERSION=$resolved LOCK_SOURCE=$source EMBEDDED_VERSION=$embedded"
}
Write-Output 'NOTE=Read-only inspection; lock resolution and local package contents should be verified before API-specific edits.'
