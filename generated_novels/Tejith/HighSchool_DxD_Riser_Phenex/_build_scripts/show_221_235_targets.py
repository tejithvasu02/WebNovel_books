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

inspect_ch(221, ["five chambers", "Luciferian", "six slots", "reality-anchor"])
inspect_ch(222, ["Luciferian", "All five chambers", "silver wires"])
inspect_ch(223, ["an radiant", "radiant, breathtaking"])
inspect_ch(224, ["Above them, Burent", "titanium-alloy", "five chambers"])
inspect_ch(225, ["Luciferian", "five alchemical chambers"])
inspect_ch(226, ["all five chambers and six slots", "the five chambers", "six chambers"])
inspect_ch(227, ["Karlamine's rapier flashed", "command hub", "silver wires"])
inspect_ch(228, ["amber eyes", "grey eyes", "Karlamine"])
inspect_ch(229, ["five-chamber", "five chambers", "six-chamber"])
inspect_ch(230, ["five chambers", "six chambers"])
inspect_ch(232, ["five chambers", "six chambers"])
inspect_ch(233, ["rewritten the destiny", "violet eyes", "blue eyes", "Sona"])
inspect_ch(234, ["stepped forward from the front row", "banner"])
inspect_ch(235, ["Two hundred and thirty-five", "All five chambers", "violet eyes", "blue eyes"])
