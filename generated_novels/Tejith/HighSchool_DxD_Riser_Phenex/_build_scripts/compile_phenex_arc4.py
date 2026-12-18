# compile_phenex_arc4.py
import os
import re
import json

BASE_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
CH_DIR = os.path.join(BASE_DIR, "chapters")
OUTPUT_MD = os.path.join(BASE_DIR, "HighSchool_DxD_Riser_Phenex_Arc04_Ch65_92.md")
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

print("Auditing and Compiling Arc 4 (Chapters 65 to 92)...")
all_pass = True
total_arc4_words = 0
compiled_content = []

compiled_content.append("# High School DxD: Riser Phenex - The Reborn Immortal")
compiled_content.append("## Volume IV: Arc 4 - The Ancestral Descent & The Sovereign Domain (Chapters 65–92)\n")

for ch_num in range(65, 93):
    ch_path = os.path.join(CH_DIR, f"chapter_{ch_num:03d}.md")
    if not os.path.exists(ch_path):
        print(f"ERROR: Missing {ch_path}")
        all_pass = False
        continue
    with open(ch_path, "r", encoding="utf-8") as f:
        text = f.read()
    words = len(text.split())
    total_arc4_words += words
    
    banned_hits = [p for p in BANNED_PHRASES if re.search(rf"\b{re.escape(p)}\b", text, re.I)]
    status = "PASS" if words >= 1000 and not banned_hits else "FAIL"
    if status == "FAIL":
        all_pass = False
        print(f"  Chapter {ch_num:03d}: {words:,} words | Banned: {banned_hits} | Status: {status}")
    else:
        print(f"  [✓] Chapter {ch_num:03d}: {words:,} words - PASS")
    
    compiled_content.append(text.strip())
    compiled_content.append("\n---\n")

print(f"\nArc 4 Total Words: {total_arc4_words:,} across 28 chapters (avg: {total_arc4_words/28:.1f} words/chapter)")

if all_pass:
    print(f"Writing compiled volume to: {OUTPUT_MD}")
    with open(OUTPUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(compiled_content))
    print(f"  [✓] Successfully compiled Arc 4! File size: {os.path.getsize(OUTPUT_MD):,} bytes")
    
    # Update chapter_summaries.json
    if os.path.exists(SUMMARIES_JSON):
        with open(SUMMARIES_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)
        for item in data.get("chapters", []):
            c_num = item.get("chapter_number")
            if 65 <= c_num <= 92:
                c_path = os.path.join(CH_DIR, f"chapter_{c_num:03d}.md")
                if os.path.exists(c_path):
                    with open(c_path, "r", encoding="utf-8") as f:
                        c_text = f.read()
                    item["word_count"] = len(c_text.split())
                    # extract summary from first paragraph if empty
                    if not item.get("summary"):
                        paras = [p.strip() for p in c_text.split("\n\n") if p.strip() and not p.startswith("#")]
                        if paras:
                            item["summary"] = paras[0][:150] + "..."
        with open(SUMMARIES_JSON, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print("  [✓] Updated chapter_summaries.json with exact word counts for Arc 4!")

    # Update story_tracker.md
    if os.path.exists(TRACKER_MD):
        with open(TRACKER_MD, "r", encoding="utf-8") as f:
            tracker_text = f.read()
        tracker_text = re.sub(
            r"## Current Status.*?(?=##|$)",
            f"""## Current Status
- **Current Day / Countdown:** Eve of the Three Factions Peace Summit & Kokabiel Incursion (36 hours remaining).
- **Active Location:** Phenex Sovereign Estate on Kuoh's Eastern Ridge (War-Ember Domain anchored across 3 square miles via 6 Solar Basalt obelisks).
- **Active Retinue:** 15 Retainers fully assembled and upgraded (Karlamine [Knight, Solar Edge with plasma resonance], Siris [Pawn, broad meteoric greatsword with impact absorption], Ravel [Bishop, meteoric ink pen & dual-bypass Sun-Parchment battle scrolls], Yubelluna [Queen, golden staff & zero-delay artillery matrices], Ile & Nel [Pawns, twin crescent cross-slash], Isla [Pawn, basalt buckler with 60% earth-dispersion], Xuelan [Pawn, fire-infused kinetic counter-strikes], Marion & Burent [Pawns, dual-valve artillery], Asia Argento [safe in greenhouse sanctuary, sacred gear empowered]).
- **Alliances & Infiltration:**
  - Akeno Himejima (Priestess of Thunder): Holy lightning tempered via Conceptual Resonance, chronic nerve agony permanently cured; owes secret personal allegiance to Riser.
  - Rias Gremory: Humbled and transformed; formally apologized and acknowledged Riser as a sovereign mentor.
  - Sona Sitri: Diplomatic boundary accord established; student council holds outer barrier while Phenex holds lethal response.
- **Nirvana Crucible Status:**
  - Slot 1: Ancestral Flame Tempering (solar density, zero-drag blade resonance).
  - Slot 2: Energy & Heat Absorption (thermodynamic harvest of external kinetic & holy energy).
  - Slot 3: Ash Extraction (Divine Ash alloyed with meteoric steel into Solar Basalt).
  - Slot 4: Conceptual Resonance (harmonizes with foreign concepts: Holy Light, Dragon Mana, Destruction, and Fallen Lightning).
  - Core Catalyst: Primordial Ember assimilated (unlocked Ember-Sight, Crown of Unforged Flame, and Satan-Class spiritual pressure).
  - Master Technique: War-Ember Domain (3-mile thermodynamic territory: Harvest, Infusion, Suppression).
- **Arc Progress:**
  - Arc 1 (Chapters 1–20): 100% Complete & Audited (24,375 words, avg 1,218.8 words/ch).
  - Arc 2 (Chapters 21–42): 100% Complete & Audited (23,972 words, avg 1,089.6 words/ch).
  - Arc 3 (Chapters 43–64): 100% Complete & Audited (23,868 words, avg 1,084.9 words/ch).
  - Arc 4 (Chapters 65–92): 100% Complete & Audited ({total_arc4_words:,} words, avg {total_arc4_words/28:.1f} words/ch).
  - Total Progress: 92 of 235 chapters complete ({24375 + 23972 + 23868 + total_arc4_words:,} total words).
  - Next Arc: Arc 5 - The Peace Conference & The Khaos Brigade Assault (Chapters 93–118).

""",
            tracker_text,
            flags=re.DOTALL
        )
        with open(TRACKER_MD, "w", encoding="utf-8") as f:
            f.write(tracker_text)
        print("  [✓] Updated story_tracker.md with Arc 4 completion details!")

print("\nArc 4 compilation finished successfully.")
