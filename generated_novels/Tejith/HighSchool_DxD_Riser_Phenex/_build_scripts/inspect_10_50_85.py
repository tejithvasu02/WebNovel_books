from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def check_file(ch_num, search_terms):
    p = chapters_dir / f"chapter_{ch_num:03d}.md"
    txt = p.read_text(encoding="utf-8")
    print(f"\n--- CH {ch_num} ---")
    for t in search_terms:
        matches = [l for l in txt.splitlines() if t.lower() in l.lower()]
        print(f"'{t}': {len(matches)} matches")
        for m in matches[:2]:
            print("  ", m[:120])

check_file(10, ["Lady Phenex", "Grayfia", "silver-haired", "golden-haired", "mother"])
check_file(50, ["long black hair", "dark-violet hair", "Yubelluna"])
check_file(85, ["Ember-Sight", "Ash Extraction", "Energy Absorption", "Crucible"])
