param(
    [Parameter(Mandatory = $true)]
    [string]$ProjectPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-RepoRoot {
    return (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)))
}

$repoRoot = Get-RepoRoot
$distRoot = Join-Path $repoRoot 'dist'
$manifestPath = Join-Path $distRoot 'manifest.json'
$cursorTemplateRoot = Join-Path $distRoot 'cursor\project-template'
$targetRulesRoot = Join-Path $ProjectPath '.cursor\rules'

if (-not (Test-Path $ProjectPath)) {
    throw "Cursor project path not found: $ProjectPath"
}

if (-not (Test-Path $manifestPath)) {
    throw 'dist/manifest.json not found. Run scripts/build.ps1 first.'
}

$manifest = Get-Content -Raw -Encoding UTF8 $manifestPath | ConvertFrom-Json

New-Item -ItemType Directory -Path $targetRulesRoot -Force | Out-Null
Copy-Item (Join-Path $cursorTemplateRoot 'AGENTS.md') (Join-Path $ProjectPath 'AGENTS.md') -Force

foreach ($legacyRule in $manifest.legacyCursorRuleFiles) {
    $legacyPath = Join-Path $targetRulesRoot $legacyRule
    if (Test-Path $legacyPath) {
        Remove-Item -Force $legacyPath
    }
}

# 只清理上次由本脚本装入、本次清单已不含的规则文件，不触碰项目自有规则。
$stateFile = Join-Path $targetRulesRoot '.ai-rules-hub-installed.json'
$currentFiles = @($manifest.managedSkills | ForEach-Object { $_.CursorRuleFile })
if (Test-Path -LiteralPath $stateFile) {
    $previousFiles = Get-Content -Raw -Encoding UTF8 -LiteralPath $stateFile | ConvertFrom-Json  # 5.1 返回整个数组，直接遍历
    foreach ($file in $previousFiles) {
        if ($file -notmatch '^[a-z0-9][a-z0-9-]*\.mdc$' -or $currentFiles -contains $file) { continue }
        $stalePath = Join-Path $targetRulesRoot $file
        if (Test-Path -LiteralPath $stalePath) {
            Remove-Item -LiteralPath $stalePath -Force
            Write-Output ('已清理旧规则：' + $file)
        }
    }
}

foreach ($skill in $manifest.managedSkills) {
    $targetRulePath = Join-Path $targetRulesRoot $skill.CursorRuleFile
    if (Test-Path $targetRulePath) {
        Remove-Item -Force $targetRulePath
    }

    $sourceRulePath = Join-Path (Join-Path $cursorTemplateRoot '.cursor\rules') $skill.CursorRuleFile
    Copy-Item $sourceRulePath $targetRulePath -Force
}

ConvertTo-Json -InputObject $currentFiles | Set-Content -Path $stateFile -Encoding UTF8
Write-Output 'CURSOR_PROJECT_INSTALL_COMPLETE'
