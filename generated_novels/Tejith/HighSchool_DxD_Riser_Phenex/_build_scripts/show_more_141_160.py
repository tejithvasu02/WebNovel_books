from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_range(ch_num, term, n=4):
    lines = (chapters_dir / f"chapter_{ch_num:03d}.md").read_text(encoding="utf-8").splitlines()
    for i, l in enumerate(lines):
        if term.lower() in l.lower():
            print(f"=== CH {ch_num} (line {i}) ===")
            for j in range(max(0, i-n), min(len(lines), i+n+1)):
                print(f"[{j}] {lines[j]}")

dump_range(144, "fifty thousand")
dump_range(144, "Sowilo")
dump_range(144, "terrace")
dump_range(145, "Vali")
dump_range(145, "tournament")
dump_range(148, "five chambers")
dump_range(148, "Slot")
dump_range(152, "Vali")
