# compile_phenex_arc3.py
import os
import re
import json

BASE_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
CH_DIR = os.path.join(BASE_DIR, "chapters")
OUTPUT_MD = os.path.join(BASE_DIR, "HighSchool_DxD_Riser_Phenex_Arc03_Ch43_64.md")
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

print("Auditing and Compiling Arc 3 (Chapters 43 to 64)...")
all_pass = True
total_arc3_words = 0
compiled_content = []

compiled_content.append("# High School DxD: Riser Phenex - The Reborn Immortal")
compiled_content.append("## Volume III: Arc 3 - The Kuoh Rating Game: Phenex vs. Gremory (Chapters 43–64)\n")

for ch_num in range(43, 65):
    ch_path = os.path.join(CH_DIR, f"chapter_{ch_num:03d}.md")
    if not os.path.exists(ch_path):
        print(f"ERROR: Missing {ch_path}")
        all_pass = False
        continue
    with open(ch_path, "r", encoding="utf-8") as f:
        text = f.read()
    words = len(text.split())
    total_arc3_words += words
    
    banned_hits = [p for p in BANNED_PHRASES if re.search(rf"\b{re.escape(p)}\b", text, re.I)]
    status = "PASS" if words >= 1000 and not banned_hits else "FAIL"
    if status == "FAIL":
        all_pass = False
        print(f"  Chapter {ch_num:03d}: {words:,} words | Banned: {banned_hits} | Status: {status}")
    else:
        print(f"  [✓] Chapter {ch_num:03d}: {words:,} words - PASS")
    
    compiled_content.append(text.strip())
    compiled_content.append("\n---\n")

print(f"\nArc 3 Total Words: {total_arc3_words:,} across 22 chapters (avg: {total_arc3_words/22:.1f} words/chapter)")

if all_pass:
    print(f"Writing compiled volume to: {OUTPUT_MD}")
    with open(OUTPUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(compiled_content))
    print(f"  [✓] Successfully compiled Arc 3! File size: {os.path.getsize(OUTPUT_MD):,} bytes")
    
    # Update chapter_summaries.json
    if os.path.exists(SUMMARIES_JSON):
        with open(SUMMARIES_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)
        for item in data.get("chapters", []):
            c_num = item.get("chapter_number")
            if 43 <= c_num <= 64:
                c_path = os.path.join(CH_DIR, f"chapter_{c_num:03d}.md")
                if os.path.exists(c_path):
                    with open(c_path, "r", encoding="utf-8") as f:
                        item["word_count"] = len(f.read().split())
        with open(SUMMARIES_JSON, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print("  [✓] Updated chapter_summaries.json with exact word counts for Arc 3!")

    # Update story_tracker.md
    if os.path.exists(TRACKER_MD):
        with open(TRACKER_MD, "r", encoding="utf-8") as f:
            tracker_text = f.read()
        tracker_text = re.sub(
            r"## Current Status.*?(?=##|$)",
            f"""## Current Status
- **Current Day / Countdown:** Post-Rating Game (Contract torn, Kuoh Neutrality Accord signed, sovereign estate established).
- **Active Location:** Phenex Estate on Kuoh's Eastern Ridge (Sovereign extraterritorial sanctuary).
- **Active Retinue:** 15 Retainers fully assembled (Karlamine [Knight, wields Solar Edge], Siris [Pawn, broad meteoric greatsword], Ravel [Bishop, meteoric runic ink pen], Yubelluna [Queen, golden staff], Ile & Nel [Pawns, twin sawblades], Marion & Burent [Pawns, elemental artillery], Asia Argento [safe in greenhouse sanctuary]).
- **Nirvana Crucible Status:**
  - Slot 1: Ancestral Flame Tempering (flame density 10x canon, flame dispersion mastered).
  - Slot 2: Energy & Heat Absorption (strips holy polarity, absorbs light/mana into thermal fuel).
  - Slot 3: Ash Extraction (harvested Raynare's fallen angel soul into 98% pure Divine Ash, alloyed into Solar Basalt).
  - Slot 4: Conceptual Resonance (unlocked through tripartite assimilation of Dragon Mana, Destruction, and Divine Ash; harmonizes with foreign supernatural concepts, negating holy poison, matching dragon density, anchoring reality against Destruction).
- **Arc Progress:**
  - Arc 1 (Chapters 1–20): 100% Complete & Audited (24,375 words, avg 1,218.8 words/ch).
  - Arc 2 (Chapters 21–42): 100% Complete & Audited (23,972 words, avg 1,089.6 words/ch).
  - Arc 3 (Chapters 43–64): 100% Complete & Audited ({total_arc3_words:,} words, avg {total_arc3_words/22:.1f} words/ch).
  - Next Arc: Arc 4 - The Holy Sword Incident & Kokabiel's Incursion (Chapters 65–92).

""",
            tracker_text,
            flags=re.DOTALL
        )
        with open(TRACKER_MD, "w", encoding="utf-8") as f:
            f.write(tracker_text)
        print("  [✓] Updated story_tracker.md with Arc 3 completion details!")

print("\nArc 3 compilation finished successfully.")
