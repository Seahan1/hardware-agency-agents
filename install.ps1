param(
    [ValidateSet("codex", "claude-code", "claude")]
    [string]$Target = "codex",
    [ValidateSet("zh", "cn", "en", "all")]
    [string]$Lang = "all",
    [ValidateNotNullOrEmpty()]
    [string]$Role
)

$ErrorActionPreference = "Stop"

if ($Target -eq "codex") {
    $appName = "Codex"
    $defaultSkillsDir = Join-Path $HOME ".codex/skills"
} else {
    $appName = "Claude Code"
    $defaultSkillsDir = Join-Path $HOME ".claude/skills"
}

$skillsDir = if ($env:HARDWARE_AGENCY_SKILLS_DIR) { $env:HARDWARE_AGENCY_SKILLS_DIR } else { $defaultSkillsDir }
$repoUrl = if ($env:HARDWARE_AGENCY_REPOSITORY) { $env:HARDWARE_AGENCY_REPOSITORY } else { "https://github.com/Seahan1/hardware-agency-agents.git" }
$repoRef = if ($env:HARDWARE_AGENCY_REF) { $env:HARDWARE_AGENCY_REF } else { "main" }
$tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ([System.Guid]::NewGuid().ToString())
$repoDir = Join-Path $tempRoot "hardware-agency-agents"

try {
    New-Item -ItemType Directory -Path $tempRoot | Out-Null
    git clone --bare --branch $repoRef --depth 1 $repoUrl $repoDir
    if ($LASTEXITCODE -ne 0) {
        throw "Git clone failed."
    }

    $skillRoots = switch ($Lang) {
        "all" { "hardware-agency-agents-cn", "hardware-agency-agents-en", "hardware-design-review-validation", "hardware-specialized-skills" }
        "en"  { "hardware-agency-agents-en", "hardware-design-review-validation/en", "hardware-specialized-skills/en" }
        default { "hardware-agency-agents-cn", "hardware-design-review-validation/cn", "hardware-specialized-skills/cn" }
    }
    # Resolve the selected directories against the requested revision before archiving.
    $skillRoots = git -C $repoDir ls-tree -d --name-only HEAD -- $skillRoots
    if ($LASTEXITCODE -ne 0) { throw "Git ls-tree failed." }
    # Read archive entries directly: older releases have colons in some source paths.
    $zipPath = Join-Path $tempRoot "skills.zip"
    git -c core.autocrlf=false -C $repoDir archive --format=zip "--output=$zipPath" HEAD -- $skillRoots
    if ($LASTEXITCODE -ne 0) { throw "Git archive failed." }
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $archive = [System.IO.Compression.ZipFile]::OpenRead($zipPath)
    $count = 0
    try {
        foreach ($entry in $archive.Entries) {
            $relativePath = $entry.FullName
            if (-not $relativePath.EndsWith(".md")) { continue }
            if ($Role) {
                $reader = [System.IO.StreamReader]::new($entry.Open())
                $skillName = $null
                try {
                    if ($reader.ReadLine() -eq "---") {
                        while ($null -ne ($line = $reader.ReadLine()) -and $line -ne "---") {
                            if ($line.StartsWith("name: ")) { $skillName = $line.Substring(6); break }
                        }
                    }
                } finally { $reader.Dispose() }
                if ($Role -cne $skillName) { continue }
            }
            $name = $relativePath.Substring(0, $relativePath.Length - 3).Replace("/", "__").Replace(" ", "-").Replace(":", "-")
            $destination = Join-Path $skillsDir ("hardware-agency-agents__" + $name)
            New-Item -ItemType Directory -Path $destination -Force | Out-Null
            [System.IO.Compression.ZipFileExtensions]::ExtractToFile($entry, (Join-Path $destination "SKILL.md"), $true)
            $count++
        }
    } finally { $archive.Dispose() }
    if ($count -eq 0) { throw "No matching skill (language: $Lang, role: $Role)." }
    Write-Host "Installed $count skill(s) for $appName. Restart $appName to pick them up."
} finally {
    Remove-Item -LiteralPath $tempRoot -Recurse -Force
}
