from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_range(ch_num, term, n=3):
    lines = (chapters_dir / f"chapter_{ch_num:03d}.md").read_text(encoding="utf-8").splitlines()
    for i, l in enumerate(lines):
        if term.lower() in l.lower():
            print(f"=== CH {ch_num} (line {i}) ===")
            for j in range(max(0, i-n), min(len(lines), i+n+1)):
                print(f"[{j}] {lines[j]}")

dump_range(163, "ready for the tournament")
dump_range(165, "granite balust")
dump_range(166, "Reality-Anchor Flame")
dump_range(166, "Arc 7")
dump_range(167, "thank to your")
dump_range(169, "silvered wires")
dump_range(169, "blur of motion")
dump_range(170, "rot the nobility")
dump_range(173, "Reality-Anchor Flame")
dump_range(176, "Luciferian")
dump_range(176, "five-chambered")
dump_range(179, "Your brother is a monster")
dump_range(180, "sensory experience")
dump_range(180, "Solar Execution")
