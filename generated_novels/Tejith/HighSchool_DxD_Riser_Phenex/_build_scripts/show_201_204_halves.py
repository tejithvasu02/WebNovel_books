from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_half(ch_num):
    lines = (chapters_dir / f"chapter_{ch_num:03d}.md").read_text(encoding="utf-8").splitlines()
    print(f"\n==================== CH {ch_num} (lines: {len(lines)}) ====================")
    for i in range(min(55, len(lines))):
        print(f"[{i}] {lines[i]}")

dump_half(201)
dump_half(202)
dump_half(203)
dump_half(204)
