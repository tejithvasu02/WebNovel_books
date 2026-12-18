from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_file(ch_num):
    p = chapters_dir / f"chapter_{ch_num:03d}.md"
    lines = p.read_text(encoding="utf-8").splitlines()
    print(f"\n==================== CH {ch_num} (lines: {len(lines)}, words: {len(p.read_text(encoding='utf-8').split())}) ====================")
    for i, l in enumerate(lines):
        print(f"[{i}] {l}")

dump_file(194)
dump_file(198)
dump_file(199)
