param([string]$ClaudeRoot)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$coreRoot = Split-Path -Parent $PSScriptRoot
. (Join-Path $coreRoot 'env\resolve-machine-context.ps1')
if ([string]::IsNullOrWhiteSpace($ClaudeRoot)) { $ClaudeRoot = Get-DefaultClaudeRoot }
$ClaudeRoot = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($ClaudeRoot)
$repoRoot = Split-Path -Parent (Split-Path -Parent $coreRoot)
$dist = Join-Path $repoRoot 'dist'
$source = Join-Path $dist 'claude'
$skillsRoot = Join-Path $ClaudeRoot 'skills'
$entry = Join-Path $ClaudeRoot 'CLAUDE.md'
$utf8 = [Text.UTF8Encoding]::new($false, $true)
$marker = '.ai-rules-hub-managed'

# 仅替换本仓库的规则区块，保留个人指令、换行和原有 UTF-8 BOM。
$start = '<!-- ai-rules-hub:begin -->'
$end = '<!-- ai-rules-hub:end -->'
$original = ''
if (Test-Path -LiteralPath $entry) {
    if ((Get-Item -LiteralPath $entry -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw "CLAUDE.md 是链接，已停止写入：$entry"
    }
    $original = $utf8.GetString([IO.File]::ReadAllBytes($entry))
}
$first = $original.IndexOf($start, [StringComparison]::Ordinal)
$last = $original.IndexOf($end, [StringComparison]::Ordinal)
if ($first -ne $original.LastIndexOf($start, [StringComparison]::Ordinal) -or
    $last -ne $original.LastIndexOf($end, [StringComparison]::Ordinal) -or
    ($first -lt 0) -ne ($last -lt 0) -or $first -gt $last) {
    throw "CLAUDE.md 的受管区块标记异常，请检查 $entry"
}
$rules = [IO.File]::ReadAllText((Join-Path $source 'CLAUDE.md'), $utf8).TrimEnd()
$block = "$start`n$rules`n$end"
if ($first -ge 0) {
    $updated = $original.Substring(0, $first) + $block + $original.Substring($last + $end.Length)
}
else {
    $separator = if ($original.Length) { "`n`n" } else { '' }
    $updated = $original + $separator + $block + "`n"
}

# 预检全部目标，避免覆盖同名个人技能或跟随目录联接。
$manifest = Get-Content -Raw -Encoding UTF8 -LiteralPath (Join-Path $dist 'manifest.json') | ConvertFrom-Json
$names = @($manifest.managedSkills | ForEach-Object { $_.DirectoryName })
if (!$names.Count) { throw '构建清单为空。' }
foreach ($name in $names) {
    if ($name -notmatch '^[a-z0-9][a-z0-9-]*$' -or
        !(Test-Path -LiteralPath (Join-Path $source "skills\$name\SKILL.md") -PathType Leaf)) {
        throw "构建清单或技能目录无效：$name"
    }
}
$owned = @{}
if (Test-Path -LiteralPath $skillsRoot) {
    if ((Get-Item -LiteralPath $skillsRoot -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw "技能根目录是链接，请指定实际配置根目录：$skillsRoot"
    }
    foreach ($item in Get-ChildItem -LiteralPath $skillsRoot -Force) {
        $path = $item.FullName
        $isLink = $item.Attributes -band [IO.FileAttributes]::ReparsePoint
        if (!$item.PSIsContainer -or $isLink -or !(Test-Path -LiteralPath (Join-Path $path $marker) -PathType Leaf)) {
            if ($names -contains $item.Name) { throw "与已有非受管技能冲突，已保留：$path" }
            continue
        }
        if ($item.Parent.FullName -ne $skillsRoot -or (Get-ChildItem -LiteralPath $path -Recurse -Force -Attributes ReparsePoint)) {
            throw "受管路径异常或包含链接，已停止：$path"
        }
        if ([IO.File]::ReadAllText((Join-Path $path $marker)) -cne 'ai-rules-hub') {
            throw "受管标记无效，已停止：$path"
        }
        $owned[$item.Name] = $path
    }
}

[IO.Directory]::CreateDirectory($skillsRoot) | Out-Null
foreach ($name in $names) {
    $target = Join-Path $skillsRoot $name
    if ($owned.ContainsKey($name)) {
        Remove-Item -LiteralPath $owned[$name] -Recurse -Force
        $owned.Remove($name)
    }
    [IO.Directory]::CreateDirectory($target) | Out-Null
    [IO.File]::WriteAllText((Join-Path $target $marker), 'ai-rules-hub', $utf8)
    Copy-Item -LiteralPath (Join-Path $source "skills\$name") -Destination $skillsRoot -Recurse -Force
}
# 仅清理带本仓库标记、已从构建清单移除的旧技能。
foreach ($path in $owned.Values) {
    Remove-Item -LiteralPath $path -Recurse -Force
}
if ($updated -cne $original) {
    [IO.File]::WriteAllText($entry, $updated, $utf8)
}
Write-Output 'CLAUDE_INSTALL_COMPLETE'
