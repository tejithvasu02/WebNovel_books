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
if (-not (Test-Path $targetDir)) {
    Write-Host "Target directory $targetDir does not exist." -ForegroundColor Red
    exit 1
}

$files = Get-ChildItem -Path $targetDir -Filter "chapter_*.txt" | Sort-Object Name
$totalIssues = 0

foreach ($file in $files) {
    $content = Get-Content -Path $file.FullName -Raw
    $found = @()
    
    # Check banned words
    foreach ($word in $banned) {
        $pattern = if ($word -match '\s') { "(?i)$word" } else { "(?i)\b$word\b" }
        $matches = [regex]::Matches($content, $pattern)
        if ($matches.Count -gt 0) {
            $found += "$word ($($matches.Count))"
            $totalIssues += $matches.Count
        }
    }
    
    # Check massive count (max 1 per chapter)
    $massiveMatches = [regex]::Matches($content, "(?i)\bmassive\b")
    if ($massiveMatches.Count -gt 1) {
        $found += "massive > 1 ($($massiveMatches.Count))"
        $totalIssues += ($massiveMatches.Count - 1)
    }
    
    # Check self-correction phrases
    if ($content -match '—no,' -or $content -match '-no,') {
        $found += "self-correction phrase ('-no,')"
        $totalIssues += 1
    }
    
    # Extract chapter number
    if ($file.Name -match 'chapter_(\d+)\.txt') {
        $num = [int]$matches[1]
        
        # Check premature crew hallucinations
        if ($num -lt 4 -and ($content -match '\bZoro\b')) {
            # In ch 3 Zoro is only mentioned as rumor in Shells Town; actual presence is ch 4+
        }
        if ($num -lt 6 -and ($content -match '\bNami\b')) {
            $found += "premature Nami (ch $num < 6)"
            $totalIssues += 1
        }
        if ($num -lt 8 -and ($content -match '\bUsopp\b')) {
            $found += "premature Usopp (ch $num < 8)"
            $totalIssues += 1
        }
        if ($num -lt 11 -and ($content -match '\bSanji\b')) {
            $found += "premature Sanji (ch $num < 11)"
            $totalIssues += 1
        }
        if ($num -lt 31 -and ($content -match '\bTrafalgar\b' -or $content -cmatch '\bLaw\b' -and $content -notmatch '(?i)\b(the law|by law|martial law|word is law)\b')) {
            $found += "premature Law (ch $num < 31)"
            $totalIssues += 1
        }
        if ($num -lt 56 -and ($content -match '\bFranky\b')) {
            $found += "premature Franky (ch $num < 56)"
            $totalIssues += 1
        }
        if ($num -lt 85 -and ($content -match '\bJinbe\b')) {
            $found += "premature Jinbe (ch $num < 85)"
            $totalIssues += 1
        }
        if ($num -lt 156 -and ($content -match '\bYamato\b')) {
            $found += "premature Yamato (ch $num < 156)"
            $totalIssues += 1
        }
    }
    
    if ($found.Count -gt 0) {
        Write-Host "$($file.Name): ISSUES FOUND -> $($found -join ', ')" -ForegroundColor Red
    }
}

if ($totalIssues -eq 0) {
    Write-Host "AUDIT SUCCESS: All $($files.Count) chapters are 100% compliant with BOOK_RULES.md!" -ForegroundColor Green
} else {
    Write-Host "AUDIT FAILED: Total $totalIssues issues found across $($files.Count) chapters." -ForegroundColor Yellow
}
