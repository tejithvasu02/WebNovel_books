$chapters = Get-ChildItem -Path "generated_novels\One_Piece_Iron_Will\chapters\chapter_*.txt" | Sort-Object Name
$outPath = "generated_novels\One_Piece_Iron_Will\One_Piece_Iron_Will.txt"
$writer = [System.IO.StreamWriter]::new($outPath, $false, [System.Text.Encoding]::UTF8)

foreach ($c in $chapters) {
    if ($c.Name -match 'chapter_(\d+)\.txt') {
        $num = [int]$matches[1]
        $writer.WriteLine("========================================")
        $writer.WriteLine("CHAPTER $num")
        $writer.WriteLine("========================================")
        $writer.WriteLine("")
        $lines = Get-Content -Path $c.FullName -Raw
        $writer.Write($lines)
        $writer.WriteLine("")
        $writer.WriteLine("")
    }
}

$writer.Close()
Write-Host "Synced $($chapters.Count) chapters to $outPath. Size: $((Get-Item $outPath).Length) bytes."
