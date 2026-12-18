from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

for c in [194, 197, 198, 199, 200]:
    txt = (chapters_dir / f"chapter_{c:03d}.md").read_text(encoding="utf-8")
    print(f"Current Ch {c}: {len(txt.split())} words")
