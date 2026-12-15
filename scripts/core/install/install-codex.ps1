param(
    [string]$CodexRoot = 'C:\Users\18030\.codex'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-RepoRoot {
    return (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)))
}

$repoRoot = Get-RepoRoot
$distRoot = Join-Path $repoRoot 'dist'
$manifestPath = Join-Path $distRoot 'manifest.json'
$codexDistRoot = Join-Path $distRoot 'codex'

if (-not (Test-Path $manifestPath)) {
    throw 'dist/manifest.json not found. Run scripts/build.ps1 first.'
}

$manifest = Get-Content -Raw -Encoding UTF8 $manifestPath | ConvertFrom-Json
$targetSkillsRoot = Join-Path $CodexRoot 'skills'

New-Item -ItemType Directory -Path $targetSkillsRoot -Force | Out-Null
Copy-Item (Join-Path $codexDistRoot 'AGENTS.md') (Join-Path $CodexRoot 'AGENTS.md') -Force

foreach ($legacyDirectory in $manifest.legacyCodexSkillDirectories) {
    $legacyPath = Join-Path $targetSkillsRoot $legacyDirectory
    if (Test-Path $legacyPath) {
        Remove-Item -Recurse -Force $legacyPath
    }
}

# 只清理上次由本脚本装入、本次清单已不含的 skill，不触碰个人或系统 skill。
$stateFile = Join-Path $targetSkillsRoot '.ai-rules-hub-installed.json'
$currentNames = @($manifest.managedSkills | ForEach-Object { $_.DirectoryName })
if (Test-Path -LiteralPath $stateFile) {
    $previousNames = Get-Content -Raw -Encoding UTF8 -LiteralPath $stateFile | ConvertFrom-Json  # 5.1 返回整个数组，直接遍历
    foreach ($name in $previousNames) {
        if ($name -notmatch '^[a-z0-9][a-z0-9-]*$' -or $currentNames -contains $name) { continue }
        $stalePath = Join-Path $targetSkillsRoot $name
        if (Test-Path -LiteralPath $stalePath) {
            Remove-Item -LiteralPath $stalePath -Recurse -Force
            Write-Output ('已清理旧 skill：' + $name)
        }
    }
}

foreach ($skill in $manifest.managedSkills) {
    $targetPath = Join-Path $targetSkillsRoot $skill.DirectoryName
    if (Test-Path $targetPath) {
        Remove-Item -Recurse -Force $targetPath
    }

    $sourcePath = Join-Path (Join-Path $codexDistRoot 'skills') $skill.DirectoryName
    Copy-Item $sourcePath $targetPath -Recurse -Force
}

ConvertTo-Json -InputObject $currentNames | Set-Content -Path $stateFile -Encoding UTF8
Write-Output 'CODEX_INSTALL_COMPLETE'
