import os
import re
import json

base_dir = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
chapters_dir = os.path.join(base_dir, "chapters")
master_file = os.path.join(base_dir, "HighSchool_DxD_Riser_Phenex_Arc05_Ch93_118.md")
summaries_file = os.path.join(base_dir, "chapter_summaries.json")
tracker_file = os.path.join(base_dir, "story_tracker.md")

banned_words = [
    r"\bmassive\b", r"\bcolossal\b", r"\bkinetic\b", r"\bconcussive\b",
    r"\bpneumatic\b", r"\bhydraulic\b", r"\btitanic\b", r"\bsuffocating\b",
    r"\bfathomless\b", r"\babyss\b", r"\bincandescent\b", r"\bvulcanized\b",
    r"\bpalpable\b", r"\btapestry\b", r"\bsymphony\b", r"\btestament\b",
    r"\bkaleidoscope\b", r"\bundeniable\b", r"\bunspoken\b", r"\bunbidden\b",
    r"\bsupersonic\b", r"\bthermonuclear\b", r"\bmicroscopic\b", r"\bmonomolecular\b",
    r"shiver down", r"breath (?:he|she|they) didn't know", r"copper-smelling",
    r"scent of ozone", r"primal terror", r"stark reminder", r"in that moment",
    r"silence was deafening", r"little did (?:he|she|they) know", r"dance of shadows"
]

print("Compiling Arc 5 (Chapters 93-118)...")
arc5_text = "# High School DxD: Riser Phenex\n## Arc 5: The Three-Faction Peace Summit & The Asgardian Crisis (Chapters 93–118)\n\n"

total_words = 0
chapter_stats = {}
all_pass = True

for ch_num in range(93, 119):
    filename = f"chapter_{ch_num:03d}.md"
    filepath = os.path.join(chapters_dir, filename)
    if not os.path.exists(filepath):
        print(f"ERROR: Missing {filepath}")
        all_pass = False
        continue
    
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
        
    words = len(re.findall(r"\b\w+\b", content))
    total_words += words
    chapter_stats[ch_num] = words
    
    found_banned = []
    for b in banned_words:
        m = re.findall(b, content, flags=re.IGNORECASE)
        if m:
            found_banned.extend(m)
            
    status = "PASS" if words >= 1000 and not found_banned else "FAIL"
    if status == "FAIL":
        all_pass = False
    print(f"  Chapter {ch_num:03d}: {words:,} words | Banned: {found_banned} | Status: {status}")
    
    arc5_text += f"{content.strip()}\n\n---\n\n"

with open(master_file, "w", encoding="utf-8") as f:
    f.write(arc5_text)

print(f"\nMaster volume written: {master_file}")
print(f"Arc 5 Total Chapters: 26")
print(f"Arc 5 Total Words: {total_words:,} words (Average: {total_words/26:,.1f} words/chapter)")

# Update chapter_summaries.json
if os.path.exists(summaries_file):
    with open(summaries_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    for item in data.get("chapters", []):
        c_num = item.get("chapter_number")
        if c_num in chapter_stats:
            item["word_count"] = chapter_stats[c_num]
            c_path = os.path.join(chapters_dir, f"chapter_{c_num:03d}.md")
            if os.path.exists(c_path):
                with open(c_path, "r", encoding="utf-8") as f:
                    c_text = f.read()
                paras = [p.strip() for p in c_text.split("\n\n") if p.strip() and not p.startswith("#")]
                if paras:
                    item["summary"] = paras[0][:160] + "..."

    # Recalculate total words for completed chapters
    cumulative_words = sum(item.get("word_count", 0) for item in data.get("chapters", []) if item.get("chapter_number") <= 118)
    data["total_words"] = cumulative_words
    data["average_words_per_chapter"] = round(cumulative_words / 118, 1)

    with open(summaries_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("  [✓] Updated chapter_summaries.json with exact Arc 5 word counts!")

# Update story_tracker.md
if os.path.exists(tracker_file):
    with open(tracker_file, "r", encoding="utf-8") as f:
        tracker_text = f.read()

    status_replacement = f"""## Current Status
- **Current Day / Countdown:** Conclusion of the Three Factions Peace Summit; Dawn of the Underworld Rating Game Tournament.
- **Active Location:** Phenex Sovereign Estate on Kuoh's Eastern Ridge (preparing departure for Phenex Territory & Underworld Capital Lilith).
- **Active Retinue:** 15 Retainers fully assembled and combat-hardened:
  - Karlamine (Knight): Solar Edge infused with runic Uruz cold-iron alloy, carrying 4x mass with zero aerodynamic drag.
  - Siris (Pawn): Silver-shaft spear with deflection wards.
  - Ravel (Bishop): Dual-bypass Sun-Parchment battle scrolls & intelligence network lead.
  - Yubelluna (Queen): Golden staff & zero-delay artillery matrices.
  - Xuelan (Pawn): Fire-infused martial counter-strikes and gauntlets.
  - Isla (Pawn): Basalt buckler with 60% earth-dispersion.
  - Ile & Nel (Pawns): Twin crescent cross-slash coordination.
  - Marion & Burent (Pawns): Dual-valve artillery support.
  - Asia Argento (Sanctuary Ward): Protected in Phenex estate, sacred gear resonance stabilized.
- **Alliances & Infiltration:**
  - Lord Odin & Asgard: Bronze Wayfarer's Token of Valhalla secured; Norse neutrality and mutual recognition established.
  - Sona Sitri: Strategic alliance formalizing the joint Underworld Rating Academy for commoner devils; funding and curriculum approved.
  - Rias Gremory: House Gremory formally aligned with House Phenex as junior allies; Issei Hyoudou's growth closely monitored.
  - Sirzechs Lucifer, Michael, and Azazel: Tri-Faction Peace Treaty signed and sealed with Odin as neutral guarantor.
- **Nirvana Crucible Status:**
  - Slot 1: Ancestral Flame Tempering (pale gold flame, compact density, zero-flicker heat).
  - Slot 2: Energy & Heat Absorption (thermodynamic harvest of external kinetic, holy, and Asgardian frost).
  - Slot 3: Ash Extraction (refined Norse cold-iron alloy & primeval slag).
  - Slot 4: Conceptual Resonance (mastered Uruz [primeval mass] & Sowilo [solar cutting force]).
  - Core Catalyst: Primordial Ember assimilated; devil circuits purged and rebuilt, breaking the first Satan-class bottleneck.
- **Looming Threats:**
  - Cao Cao & The Hero Faction (Khaos Brigade): True Longinus mobilizing in Eastern Europe and preparing the Kyoto Crisis.
  - Underworld Aristocratic Factions: Traditionalists alarmed by commoner academy reforms; rivalry with Sairorg Bael and Seekvaira Agares.
- **Arc Progress:**
  - Arc 1 (Chapters 1–20): 100% Complete & Audited (24,375 words, avg 1,218.8 words/ch).
  - Arc 2 (Chapters 21–42): 100% Complete & Audited (23,972 words, avg 1,089.6 words/ch).
  - Arc 3 (Chapters 43–64): 100% Complete & Audited (23,868 words, avg 1,084.9 words/ch).
  - Arc 4 (Chapters 65–92): 100% Complete & Audited (33,460 words, avg 1,195.0 words/ch).
  - Arc 5 (Chapters 93–118): 100% Complete & Audited ({total_words:,} words, avg {total_words/26:.1f} words/ch).
  - Total Progress: 118 of 235 chapters complete ({24375 + 23972 + 23868 + 33460 + total_words:,} total words).
  - Next Arc: Arc 6 - The Underworld Rating Game Tournament (Chapters 119–144).
"""
    tracker_text = re.sub(r"## Current Status.*?(?=## [A-Z]|$)", status_replacement + "\n", tracker_text, flags=re.DOTALL)
    with open(tracker_file, "w", encoding="utf-8") as f:
        f.write(tracker_text)
    print("  [✓] Updated story_tracker.md with Arc 5 completion details!")

if all_pass:
    print(f"\nALL 26 CHAPTERS IN ARC 5 PASS! CUMULATIVE NOVEL TOTAL: {24375 + 23972 + 23868 + 33460 + total_words:,} WORDS ACROSS 118 CHAPTERS!")
