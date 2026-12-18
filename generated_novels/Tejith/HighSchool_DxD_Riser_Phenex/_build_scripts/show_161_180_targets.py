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

inspect(161, ["dark violet hair", "hair", "Sona"])
inspect(163, ["recess", "tournament", "House Gremory"])
inspect(165, ["crimson coat", "dark crimson"])
inspect(166, ["Luciferian", "spatial distortion", "Arc 7", "Satan-class"])
inspect(167, ["thank to your", "evacuation"])
inspect(169, ["silvered wires", "holy oil", "four seconds", "reload", "Burent"])
inspect(170, ["rot the nobility", "complacency"])
inspect(173, ["Luciferian", "Slot 5"])
inspect(176, ["Luciferian", "five-chambered", "six-chambered"])
inspect(179, ["coastal", "bunker", "Trihexa", "Sona", "Rias"])
inspect(180, ["Great Red", "blue eyes", "blue-green eyes", "Solar Execution", "War-Ember"])
