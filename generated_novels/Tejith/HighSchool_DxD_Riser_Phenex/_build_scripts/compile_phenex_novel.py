# compile_phenex_novel.py
import os, sys, json, re
BASE_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
BUILDS_DIR = os.path.join(BASE_DIR, "_build_scripts")
sys.path.insert(0, BUILDS_DIR)
sys.path.insert(0, BASE_DIR)
from chapter_catalog import CHAPTER_TITLES
from engine_phenex import BANNED_WORDS, CHAPTERS_DIR

BASE_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
OUTPUT_NOVEL_PATH = os.path.join(BASE_DIR, "HighSchool_DxD_Riser_Phenex_Full_Novel.txt")
SUMMARIES_PATH = os.path.join(BASE_DIR, "chapter_summaries.json")

print("Starting master audit across all 235 chapters...")

total_words = 0
all_chapters_data = []
full_novel_text = []

header_block = """================================================================================
HIGH SCHOOL DXD: RISER PHENEX (THE SOVEREIGN PHOENIX)
================================================================================
A 235-Chapter Complete Web Novel
Protagonist: Riser Phenex
Genre: Urban Fantasy / Supernatural / Progression / High School DxD Canon Divergence
Canon Evil Piece Math: 15 Retainers (1 Queen, 2 Rooks, 2 Knights, 2 Bishops, 8 Pawns)
Nirvana Crucible: 6 Master Conceptual Slots Refined
================================================================================\n\n"""

full_novel_text.append(header_block)

errors = []

for i in range(1, 236):
    fpath = os.path.join(CHAPTERS_DIR, f"chapter_{i:03d}.md")
    if not os.path.exists(fpath):
        errors.append(f"Missing chapter file: chapter_{i:03d}.md")
        continue

    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    lines = [l for l in content.split("\n") if l.strip()]
    first_line = lines[0] if lines else ""
    expected_title = CHAPTER_TITLES.get(i, f"Chapter {i}")

    # Check header
    if not first_line.startswith(f"# Chapter {i}:"):
        errors.append(f"Ch {i:03d} invalid header: '{first_line}'")

    # Check banned words in text body
    text_body = "\n".join(lines[1:])
    for b in BANNED_WORDS:
        if ' ' in b:
            m = re.findall(re.escape(b), text_body, re.I)
        else:
            m = re.findall(r'\b' + b + r'\b', text_body, re.I)
        if m:
            errors.append(f"Ch {i:03d} contains banned word '{b}' ({len(m)} matches)")

    # Check 16 piece count
    if re.search(r'\b(sixteen|16)\s+(devils|retainers|pieces|combatants)\b', text_body, re.I):
        errors.append(f"Ch {i:03d} mentions 16 pieces/devils instead of 15!")

    words = len(content.split())
    total_words += words

    # Determine arc
    if 1 <= i <= 20: arc = "Arc 1: The Phoenix Awakens"
    elif 21 <= i <= 42: arc = "Arc 2: Kuoh Academy & Fallen Angels"
    elif 43 <= i <= 64: arc = "Arc 3: Rating Game Supremacy & Bloodline Echoes"
    elif 65 <= i <= 92: arc = "Arc 4: Crucible of the Great War"
    elif 93 <= i <= 116: arc = "Arc 5: Peace Summit & Norse Trials"
    elif 117 <= i <= 142: arc = "Arc 6: Khaos Brigade & Hero Faction"
    elif 143 <= i <= 166: arc = "Arc 7: Underworld Crisis & Vali's Rivalry"
    elif 167 <= i <= 192: arc = "Arc 8: Trihexa & The Great Red Benchmark"
    elif 193 <= i <= 214: arc = "Arc 9: Azazel Cup & World Cup Ascent"
    else: arc = "Arc 10: Beyond the Horizon — ExE & Regalzeva"

    all_chapters_data.append({
        "chapter_number": i,
        "title": expected_title,
        "word_count": words,
        "arc": arc
    })

    full_novel_text.append(content)
    full_novel_text.append("\n" + "="*80 + "\n\n")

if errors:
    print(f"AUDIT FAILED with {len(errors)} errors:")
    for e in errors[:20]:
        print("  -", e)
    sys.exit(1)

print(f"AUDIT PASSED! All 235 chapters verified with 0 errors!")
print(f"Total novel word count: {total_words:,} words across 235 chapters.")

with open(OUTPUT_NOVEL_PATH, "w", encoding="utf-8") as f:
    f.writelines(full_novel_text)
print(f"Full compiled novel written to: {OUTPUT_NOVEL_PATH}")

with open(SUMMARIES_PATH, "w", encoding="utf-8") as f:
    json.dump({
        "total_chapters": 235,
        "total_words": total_words,
        "average_words_per_chapter": round(total_words / 235, 1),
        "arcs": 10,
        "chapters": all_chapters_data
    }, f, indent=2)
print(f"Chapter summaries written to: {SUMMARIES_PATH}")
