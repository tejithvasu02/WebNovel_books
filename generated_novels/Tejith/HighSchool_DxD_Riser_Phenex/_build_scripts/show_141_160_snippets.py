from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_tail(ch_num, count=25):
    lines = (chapters_dir / f"chapter_{ch_num:03d}.md").read_text(encoding="utf-8").splitlines()
    print(f"\n=== END OF CH {ch_num} (total lines: {len(lines)}) ===")
    for j in range(max(0, len(lines)-count), len(lines)):
        print(f"[{j}] {lines[j]}")

def dump_matching(ch_num, terms):
    lines = (chapters_dir / f"chapter_{ch_num:03d}.md").read_text(encoding="utf-8").splitlines()
    print(f"\n=== CH {ch_num} SEARCH ===")
    for idx, l in enumerate(lines):
        for t in terms:
            if t.lower() in l.lower():
                print(f"[{idx}] {l}")

dump_tail(141, 20)
dump_matching(142, ["currents", "Sairorg", "Conceptual Resonance", "terrace"])
dump_matching(143, ["Vali", "eye", "eyes", "hazel", "blue"])
dump_tail(144, 25)
dump_matching(144, ["fifty thousand", "sixty thousand", "Sowilo", "four slots", "Sairorg"])
dump_matching(145, ["Vali", "bracket", "tournament", "Glasya"])
dump_matching(148, ["Crucible", "Slot", "chambers"])
dump_matching(152, ["Vali", "eye", "eyes", "hazel", "blue"])
dump_matching(156, ["Bishop's blessing", "silvered wire", "magazine", "round"])
dump_matching(157, ["Ile and Nel", "back-to-back"])
dump_matching(159, ["Lord", "Lady Phenex", "balcony", "Tartarus"])
dump_matching(160, ["Asia Argento", "unlocked chambers", "meditation", "Luciferian"])
