from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_matches(ch_num, terms):
    lines = (chapters_dir / f"chapter_{ch_num:03d}.md").read_text(encoding="utf-8").splitlines()
    print(f"\n=== CH {ch_num} ===")
    for idx, l in enumerate(lines):
        for t in terms:
            if t.lower() in l.lower():
                print(f"[{idx}] {repr(l)}")

dump_matches(48, ["Zeoticus", "Lord Phenex", "Sairorg", "dwarven"])
dump_matches(126, ["Crucible", "slots", "four"])
dump_matches(129, ["sixth", "Cao Cao", "spear does not need"])
dump_matches(137, ["wiped the blade", "Karlamine rose", "supply wagons"])
