Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$coreRoot = Join-Path $PSScriptRoot 'core'
. (Join-Path $coreRoot 'common.ps1')
. (Join-Path $coreRoot 'env\resolve-machine-context.ps1')

try {
    $config = Get-AddressConfig
    if (Test-IsRepoScriptsLayout -ScriptsRoot $PSScriptRoot) {
        $repoRoot = Use-CurrentRepoPath -Config $config -ScriptsRoot $PSScriptRoot
    }
    else {
        $repoRoot = Ensure-LocalRepoPath -Config $config -ScriptsRoot $PSScriptRoot
    }

    $coreRoot = Join-Path $repoRoot 'scripts\core'
    # 保留原有选项编号，按位组合三个安装目标。
    Write-Host '请选择更新目标：'
    Write-Host '1. Codex'
    Write-Host '2. Cursor'
    Write-Host '3. Codex + Cursor'
    Write-Host '4. Claude Code'
    Write-Host '5. Codex + Claude Code'
    Write-Host '6. Cursor + Claude Code'
    Write-Host '7. Codex + Cursor + Claude Code'
    $choice = Read-Host '请输入 1 至 7'
    if ($choice -notmatch '^[1-7]$') { throw '输入选项无效。' }

    $targets = [ordered]@{}
    if ([int]$choice -band 1) { $targets['Codex'] = Ensure-CodexRoot -Config $config }
    if ([int]$choice -band 2) { $targets['Cursor'] = Ensure-CursorProjectPath -Config $config }
    if ([int]$choice -band 4) { $targets['Claude'] = Ensure-ClaudeRoot -Config $config }

    if ($targets.Contains('Codex') -and $targets.Contains('Claude') -and
        [IO.Path]::GetFullPath($targets['Codex']).TrimEnd('\') -eq [IO.Path]::GetFullPath($targets['Claude']).TrimEnd('\')) {
        throw 'Codex 和 Claude Code 不能使用同一配置根目录。'
    }

    & (Join-Path $coreRoot 'build\build.ps1')
    if ($targets.Contains('Codex')) {
        & (Join-Path $coreRoot 'install\install-codex.ps1') -CodexRoot $targets['Codex']
    }
    if ($targets.Contains('Cursor')) {
        & (Join-Path $coreRoot 'install\install-cursor-project.ps1') -ProjectPath $targets['Cursor']
    }
    if ($targets.Contains('Claude')) {
        & (Join-Path $coreRoot 'install\install-claude.ps1') -ClaudeRoot $targets['Claude']
    }

    foreach ($target in $targets.Keys) {
        Write-Host ("{0} 路径：{1}" -f $target, $targets[$target])
    }
    Show-SkillSummary -RepoPath $repoRoot
}
catch {
    Write-Host ('更新失败：' + $_.Exception.Message) -ForegroundColor Red
    Wait-ForFailureExit
    exit 1
}

Wait-ForSuccessExit
exit 0
