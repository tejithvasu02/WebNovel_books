# compile_phenex_arc2.py
import os
import re
import json

BASE_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
CH_DIR = os.path.join(BASE_DIR, "chapters")
OUTPUT_MD = os.path.join(BASE_DIR, "HighSchool_DxD_Riser_Phenex_Arc02_Ch21_42.md")
SUMMARIES_JSON = os.path.join(BASE_DIR, "chapter_summaries.json")
TRACKER_MD = os.path.join(BASE_DIR, "story_tracker.md")

BANNED_PHRASES = [
    "massive", "colossal", "kinetic", "concussive", "pneumatic", "hydraulic",
    "titanic", "suffocating", "fathomless", "abyss", "incandescent", "vulcanized",
    "palpable", "tapestry", "symphony", "testament", "kaleidoscope", "undeniable",
    "unspoken", "unbidden", "supersonic", "thermonuclear", "microscopic", "monomolecular",
    "shiver down", "breath he didn't know", "breath she didn't know", "copper-smelling",
    "scent of ozone", "primal terror", "stark reminder", "in that moment",
    "silence was deafening", "little did he know", "dance of shadows"
]

print("Auditing and Compiling Arc 2 (Chapters 21 to 42)...")
all_pass = True
total_arc2_words = 0
compiled_content = []

compiled_content.append("# High School DxD: Riser Phenex - The Reborn Immortal")
compiled_content.append("## Volume II: Arc 2 - The Kuoh Infiltration & The Sixty-Day Countdown (Chapters 21–42)\n")

for ch_num in range(21, 43):
    ch_path = os.path.join(CH_DIR, f"chapter_{ch_num:03d}.md")
    if not os.path.exists(ch_path):
        print(f"ERROR: Missing {ch_path}")
        all_pass = False
        continue
    with open(ch_path, "r", encoding="utf-8") as f:
        text = f.read()
    words = len(text.split())
    total_arc2_words += words
    
    banned_hits = [p for p in BANNED_PHRASES if re.search(rf"\b{re.escape(p)}\b", text, re.I)]
    bracket_hits = re.findall(r"\[.*?\]", text)
    # Filter out normal markdown links like [Ember-Sight] if any, but ensure no LitRPG brackets
    litrpg_brackets = [b for b in bracket_hits if not b.startswith("[#") and not b.startswith("[file:") and not b.startswith("[http")]
    
    status = "PASS" if words >= 1000 and not banned_hits else "FAIL"
    if status == "FAIL":
        all_pass = False
        print(f"  Chapter {ch_num:03d}: {words:,} words | Banned: {banned_hits} | Status: {status}")
    else:
        print(f"  [✓] Chapter {ch_num:03d}: {words:,} words - PASS")
    
    compiled_content.append(text.strip())
    compiled_content.append("\n---\n")

print(f"\nArc 2 Total Words: {total_arc2_words:,} across 22 chapters (avg: {total_arc2_words/22:.1f} words/chapter)")

if all_pass:
    print(f"Writing compiled volume to: {OUTPUT_MD}")
    with open(OUTPUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(compiled_content))
    print(f"  [✓] Successfully compiled Arc 2! File size: {os.path.getsize(OUTPUT_MD):,} bytes")
    
    # Update chapter_summaries.json
    if os.path.exists(SUMMARIES_JSON):
        with open(SUMMARIES_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)
        for item in data.get("chapters", []):
            c_num = item.get("chapter_number")
            if 21 <= c_num <= 42:
                c_path = os.path.join(CH_DIR, f"chapter_{c_num:03d}.md")
                if os.path.exists(c_path):
                    with open(c_path, "r", encoding="utf-8") as f:
                        item["word_count"] = len(f.read().split())
        with open(SUMMARIES_JSON, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print("  [✓] Updated chapter_summaries.json with exact word counts for Arc 2!")

    # Update story_tracker.md
    if os.path.exists(TRACKER_MD):
        with open(TRACKER_MD, "r", encoding="utf-8") as f:
            tracker_text = f.read()
        tracker_text = re.sub(
            r"## Current Status.*?(?=##|$)",
            f"""## Current Status
- **Current Day / Countdown:** Day 60 (The countdown has expired. Rating Game begins!).
- **Active Location:** Isolated Dimensional Replica of Kuoh Academy (Rating Game Arena).
- **Active Retinue:** 15 Retainers fully assembled (Karlamine [Knight, wields Solar Edge], Siris [Pawn, broad meteoric greatsword], Ravel [Bishop, tactical grimoire], Ile & Nel [Pawns, sawblades], Marion & Burent [Pawns, elemental artillery], Asia Argento [protected in estate sanctuary]).
- **Nirvana Crucible Status:**
  - Slot 1: Ancestral Flame Tempering (flame density 10x canon, flame dispersion mastered).
  - Slot 2: Energy & Heat Absorption (strips holy polarity, absorbs light/mana into thermal fuel).
  - Slot 3: Ash Extraction (harvested Raynare's fallen angel soul into 98% pure Divine Ash, alloyed into Solar Basalt).
- **Arc Progress:**
  - Arc 1 (Chapters 1–20): 100% Complete & Audited (24,375 words, avg 1,218.8 words/ch).
  - Arc 2 (Chapters 21–42): 100% Complete & Audited ({total_arc2_words:,} words, avg {total_arc2_words/22:.1f} words/ch).
  - Next Arc: Arc 3 - The Kuoh Rating Game: Phenex vs. Gremory (Chapters 43–64).

""",
            tracker_text,
            flags=re.DOTALL
        )
        with open(TRACKER_MD, "w", encoding="utf-8") as f:
            f.write(tracker_text)
        print("  [✓] Updated story_tracker.md!")

print("\nDONE.")
