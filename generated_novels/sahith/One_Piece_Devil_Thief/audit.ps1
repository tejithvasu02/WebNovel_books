$banned = @(
    'concussive',
    'kinetic',
    'pneumatic',
    'hydraulic',
    'titanic',
    'colossal',
    'suffocating',
    'fathomless',
    'abyss',
    'incandescent',
    'vulcanized',
    'palpable',
    'tapestry',
    'symphony',
    'testament',
    'supersonic',
    'thermonuclear',
    'microscopic',
    'monomolecular',
    'in a fraction of a second'
)

$targetDir = Join-Path $PSScriptRoot "chapters"
$files = Get-ChildItem -Path $targetDir -Filter "chapter_*.txt" | Sort-Object Name

$totalIssues = 0

foreach ($file in $files) {
    $content = Get-Content -Path $file.FullName -Raw
    $found = @()
    foreach ($word in $banned) {
        $pattern = if ($word -match '\s') { "(?i)$word" } else { "(?i)\b$word\b" }
        $matches = [regex]::Matches($content, $pattern)
        if ($matches.Count -gt 0) {
            $found += "$word ($($matches.Count))"
            $totalIssues += $matches.Count
        }
    }
    # Check massive count
    $massiveMatches = [regex]::Matches($content, "(?i)\bmassive\b")
    if ($massiveMatches.Count -gt 1) {
        $found += "massive > 1 ($($massiveMatches.Count))"
        $totalIssues += ($massiveMatches.Count - 1)
    }
    if ($found.Count -gt 0) {
        Write-Host "$($file.Name): FOUND BANNED WORDS -> $($found -join ', ')" -ForegroundColor Red
    }
}

if ($totalIssues -eq 0) {
    Write-Host "AUDIT SUCCESS: All $($files.Count) chapters are 100% compliant with BOOK_RULES.md!" -ForegroundColor Green
} else {
    Write-Host "AUDIT FAILED: Total $totalIssues banned word occurrences found." -ForegroundColor Yellow
}
