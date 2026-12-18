from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def inspect_ch(ch, terms):
    p = chapters_dir / f"chapter_{ch:03d}.md"
    txt = p.read_text(encoding="utf-8")
    print(f"\n=== CH {ch:03d} (words: {len(txt.split())}) ===")
    for t in terms:
        for idx, l in enumerate(txt.splitlines()):
            if t.lower() in l.lower():
                print(f"[{idx}] {l[:130]}")

inspect_ch(201, ["colonnade", "Three miles away", "Burent"])
inspect_ch(202, ["crimson coat", "battle coat", "golden coat"])
inspect_ch(203, ["chambers", "Slot"])
inspect_ch(204, ["chambers", "Slot", "stadium"])
inspect_ch(205, ["five chambers", "six chambers", "Luciferian", "violet eyes", "blue eyes"])
inspect_ch(209, ["ceremonial coat", "battle coat", "puppet strings"])
inspect_ch(210, ["golden coat", "battle coat"])
inspect_ch(211, ["puppet wires", "silver wires", "filaments"])
inspect_ch(212, ["Ddraig", "Vali", "semi-final", "violet eyes", "blue eyes"])
inspect_ch(214, ["Arc 9", "Luciferian", "Ophis", "fifth chamber"])
inspect_ch(215, ["five chambers", "six chambers", "stone vessel"])
inspect_ch(216, ["silver wires", "filaments"])
inspect_ch(218, ["golden coat", "battle coat"])
inspect_ch(219, ["violet eyes", "blue eyes", "Ravel"])
inspect_ch(220, ["five chambers", "six chambers"])
