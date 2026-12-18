from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")
lines = (chapters_dir / "chapter_129.md").read_text(encoding="utf-8").splitlines()
for i in range(min(40, len(lines))):
    print(f"[{i}] {lines[i]}")
