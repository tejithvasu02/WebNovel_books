from pathlib import Path
import re

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def inspect_range(start_ch, end_ch, terms):
    for ch in range(start_ch, end_ch + 1):
        p = chapters_dir / f"chapter_{ch:03d}.md"
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        matches = []
        for t in terms:
            if t.lower() in txt.lower():
                matches.append(t)
        if matches:
            print(f"Ch {ch:03d} (words: {len(txt.split())}): matches -> {matches}")

print("=== CHECKING CHAPTERS 141-160 TARGETS ===")
inspect_range(141, 160, [
    "currents of the .", "Sairorg", "Slot 4, Conceptual Resonance",
    "Slot 4 resonated with the Sowilo", "four slots", "fifty thousand",
    "sixty thousand", "Glasya-Labolas", "Zephyrdor", "Bishop's blessing",
    "silvered wire", "Ile and Nel back-to-back", "Mount Tartarus",
    "Asia Argento's medical trainees", "All four unlocked chambers",
    "silver authority of Luciferian blood"
])
