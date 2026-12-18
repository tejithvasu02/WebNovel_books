from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def check_splits():
    for c in [201, 202, 203, 204]:
        txt = (chapters_dir / f"chapter_{c:03d}.md").read_text(encoding="utf-8")
        print(f"Ch {c} current raw: {len(txt.split())} words")

check_splits()
