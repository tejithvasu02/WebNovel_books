from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_range(ch_num, search_term, n=5):
    p = chapters_dir / f"chapter_{ch_num:03d}.md"
    lines = p.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if search_term.lower() in line.lower():
            print(f"=== CH {ch_num} (line {i}) ===")
            for j in range(max(0, i-n), min(len(lines), i+n+1)):
                print(f"[{j}] {lines[j]}")

dump_range(73, "four Crucible currents")
dump_range(75, "spinning chambers")
dump_range(92, "auditorium") # or gymnasium
dump_range(92, "gymnasium")
dump_range(106, "Traitors")
dump_range(106, "snow")
dump_range(114, "precipice between")
dump_range(115, "bone-axe")
dump_range(116, "ledger")
dump_range(118, "unlocked slots")
dump_range(118, "four slots")
dump_range(118, "went silent")
dump_range(119, "It arrived as a dry")
dump_range(126, "Crucible slots")
dump_range(129, "five chambers")
dump_range(129, "sixth movement")
dump_range(131, "The holy radiance")
dump_range(131, "Slot 2")
dump_range(137, "She remembered")
dump_range(137, "We will not fail you")
