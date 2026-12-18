from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_start(ch_num, count=30):
    lines = (chapters_dir / f"chapter_{ch_num:03d}.md").read_text(encoding="utf-8").splitlines()
    print(f"\n=== START OF CH {ch_num} ===")
    for j in range(min(count, len(lines))):
        print(f"[{j}] {lines[j]}")

dump_start(145, 25)
dump_range = lambda ch, term: [print(f"[{i}] {l}") for i, l in enumerate((chapters_dir / f"chapter_{ch:03d}.md").read_text(encoding="utf-8").splitlines()) if term.lower() in l.lower()]
print("--- CH 148 Crucible ---")
dump_range(148, "Crucible")
dump_range(148, "Slot")
