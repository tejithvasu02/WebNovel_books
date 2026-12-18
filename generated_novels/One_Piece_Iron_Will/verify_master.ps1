$lines = Select-String -Path 'generated_novels\One_Piece_Iron_Will\One_Piece_Iron_Will.txt' -Pattern '^CHAPTER (\d+)$'
Write-Host "Total chapter headers found: $($lines.Count)"
$allMatch = $true
for ($i = 0; $i -lt 200; $i++) {
    $expected = "CHAPTER $($i + 1)"
    $actual = $lines[$i].Line
    if ($actual -ne $expected) {
        Write-Host "Mismatch at $($i + 1): expected $expected, got $actual"
        $allMatch = $false
    }
}
if ($allMatch) {
    Write-Host "SUCCESS: Chapters 1 to 200 are in exact sequential order with 0 duplicates or skips!"
} else {
    Write-Host "FAILURE: Inconsistencies detected."
}

$f = Get-Item 'generated_novels\One_Piece_Iron_Will\One_Piece_Iron_Will.txt'
Write-Host "File Size: $($f.Length) bytes ($([math]::Round($f.Length/1MB, 2)) MB)"
$wordCount = (Get-Content $f.FullName | Measure-Object -Word).Words
Write-Host "Total Word Count: $wordCount words"
