# 用隔离仓库和中文路径验证全部菜单组合，不改真实配置。
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$work = Join-Path $repo ('dist\test-' + [guid]::NewGuid().ToString('N'))
$copy = Join-Path $work 'ai-rules-hub'
$null = New-Item -ItemType Directory -Path $copy
$utf8 = [Text.UTF8Encoding]::new($false)
$OutputEncoding = [Text.Encoding]::ASCII
try {
    Copy-Item -LiteralPath (Join-Path $repo 'scripts') -Destination $copy -Recurse
    $sample = Join-Path $copy 'src\skills\sample'
    $null = New-Item -ItemType Directory -Path $sample
    [IO.File]::WriteAllText((Join-Path $copy 'src\AGENTS.md'), '中文路由', $utf8)
    [IO.File]::WriteAllText((Join-Path $sample 'SKILL.md'), "---`nname: sample`ndescription: 示例`n---`n正文", $utf8)
    $menu = Join-Path $copy 'scripts\update-from-src.ps1'
    $config = Join-Path $copy 'scripts\core\addresses.txt'
    $install = Join-Path $copy 'scripts\core\install\install-claude.ps1'
    foreach ($i in 1..7) {
        $base = Join-Path $work "$i 中文"
        $cursor = Join-Path $base 'cursor'
        $codex = Join-Path $base 'codex'
        $claude = Join-Path $base 'claude'
        $null = New-Item -ItemType Directory -Path $cursor
        @("local_codex_root=$codex", "cursor_project_path=$cursor", "local_claude_root=$claude") |
            Set-Content -LiteralPath $config -Encoding UTF8
        $log = "$i",'Y','Y','Y' | powershell.exe -NoProfile -ExecutionPolicy Bypass -File $menu
        if ($LASTEXITCODE -ne 0) { throw "选项 $i 失败：$log" }
        $paths = @("$codex\skills\sample\SKILL.md", "$cursor\.cursor\rules\sample.mdc", "$claude\skills\sample\SKILL.md")
        foreach ($j in 0..2) {
            if ((Test-Path -LiteralPath $paths[$j]) -ne [bool]($i -band (1 -shl $j))) { throw "选项 $i 目标错误：$($paths[$j])" }
        }
        Write-Output "MENU_$($i)_PASS"
    }

    $entry = Join-Path $claude 'CLAUDE.md'
    $personal = Join-Path $claude 'skills\personal'
    $null = New-Item -ItemType Directory -Path $personal
    $text = "个人前言`r`n" + [IO.File]::ReadAllText($entry) + '个人结尾'
    [IO.File]::WriteAllText($entry, $text, $utf8)
    & $install -ClaudeRoot $claude
    if ([IO.File]::ReadAllText($entry) -cne $text -or !(Test-Path -LiteralPath $personal)) { throw '个人规则或技能被修改。' }
    $sampleTarget = Join-Path $claude 'skills\sample'
    Rename-Item -LiteralPath $sampleTarget -NewName 'retired'
    & $install -ClaudeRoot $claude
    if (Test-Path -LiteralPath (Join-Path $claude 'skills\retired')) { throw '受管旧技能未清理。' }
    $marker = Join-Path $sampleTarget '.ai-rules-hub-managed'
    Remove-Item -LiteralPath $marker
    try {
        & $install -ClaudeRoot $claude
        throw '未检测到同名技能冲突。'
    }
    catch {
        if ($_.Exception.Message -notlike '*非受管技能冲突*') { throw }
    }
    if ((Test-Path -LiteralPath $marker) -or [IO.File]::ReadAllText($entry) -cne $text) { throw '冲突时覆盖了原文件。' }
    Write-Output 'CLAUDE_PRESERVATION_PASS'
}
finally {
    if ((Resolve-Path -LiteralPath $work).Path -eq $work -and
        (Split-Path -Parent $work) -eq (Join-Path $repo 'dist') -and
        !(Get-ChildItem -LiteralPath $work -Force -Recurse -Attributes ReparsePoint)) {
        Remove-Item -LiteralPath $work -Recurse -Force
    }
}
