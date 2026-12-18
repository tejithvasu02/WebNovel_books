from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def inspect(ch, terms):
    p = chapters_dir / f"chapter_{ch:03d}.md"
    txt = p.read_text(encoding="utf-8")
    print(f"\n=== CH {ch:03d} (words: {len(txt.split())}) ===")
    for t in terms:
        for idx, l in enumerate(txt.splitlines()):
            if t.lower() in l.lower():
                print(f"[{idx}] {l[:130]}")

inspect(181, ["internal destruction of Trihexa", "surgical perfection", "Karlamine", "Mihae"])
inspect(184, ["Arc 8", "Lilith", "triage", "transport circle"])
inspect(187, ["crimson coat", "charcoal coat", "Akeno"])
inspect(188, ["second Bishop", "head healer", "Mihae"])
inspect(189, ["silver wires", "filaments", "Marion"])
inspect(190, ["afternoon", "sunset", "Four Satans raised", "Serafall"])
inspect(191, ["violet eyes", "blue eyes", "Sona"])
inspect(192, ["Arc 8", "administrative reorganization", "cosmic supremacy"])
inspect(194, ["Thermopylae", "briefing"])
inspect(196, ["twenty-round", "forty-round", "Burent"])
inspect(197, ["Spartan", "rapier", "Karlamine"])
inspect(198, ["speed of Karlamine", "surgical ease"])
inspect(199, ["destruction of their right flank", "olive grove", "high-five"])
inspect(200, ["puppet", "smoke", "silvered wires", "filaments", "Shuriya"])
