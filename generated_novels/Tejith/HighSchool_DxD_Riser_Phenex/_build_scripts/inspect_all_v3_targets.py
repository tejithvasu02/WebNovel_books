import re
from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def inspect_chapter(ch_num, search_terms):
    ch_file = chapters_dir / f"chapter_{ch_num:03d}.md"
    if not ch_file.exists():
        print(f"File not found: {ch_file}")
        return
    text = ch_file.read_text(encoding="utf-8")
    print(f"\n=== CHAPTER {ch_num} (words: {len(text.split())}) ===")
    for term in search_terms:
        matches = [line for line in text.splitlines() if term.lower() in line.lower()]
        print(f"Search '{term}': {len(matches)} matches")
        for m in matches[:3]:
            print("  Line:", m[:140])

# Inspect Ch 48 & 58
inspect_chapter(48, ["cannot overpower", "decorative ornaments", "standard dwarven"])
inspect_chapter(58, ["champion's tunnel", "steps of the dais"])

# Inspect Ch 71-110
inspect_chapter(73, ["Crucible currents", "currents", "four"])
inspect_chapter(75, ["spinning chambers", "chambers", "four"])
inspect_chapter(92, ["gymnasium", "auditorium"])
inspect_chapter(106, ["Fenrir", "Valhalla", "stasis", "closing"])

# Inspect Ch 111-140
inspect_chapter(114, ["precipice between", "high-class mastery", "Satan-class"])
inspect_chapter(115, ["bone-axe", "frost-golem", "glacial club"])
inspect_chapter(116, ["ledger", "Serafall", "charter", "Ministry"])
inspect_chapter(118, ["unlocked slots", "four slots", "Romania", "weeks"])
inspect_chapter(119, ["vanguard", "Romania", "dimensional gate", "capital"])
inspect_chapter(126, ["Crucible slots", "four"])
inspect_chapter(129, ["chamber", "Ember-Sight", "sixth movement", "broken-axis"])
inspect_chapter(131, ["Divine Piercing", "Slot", "Ember-Sight"])
inspect_chapter(132, ["Ash Sifter", "Slot 3", "Slot 4"])
inspect_chapter(135, ["Crucible slots", "four"])
inspect_chapter(137, ["Solar Edge", "armory", "closing", "vow"])
inspect_chapter(138, ["Crucible slots", "four", "integrated slots"])
