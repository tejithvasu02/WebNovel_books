from pathlib import Path
p = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters\chapter_180.md")
lines = p.read_text(encoding="utf-8").splitlines()
for i in range(20, len(lines)):
    print(f"[{i}] {lines[i]}")
