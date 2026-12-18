import os, json, re

ROOT = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
CH_DIR = os.path.join(ROOT, "chapters")
SUMMARIES_PATH = os.path.join(ROOT, "chapter_summaries.json")

# Define standard arc titles
ARC_MAPPING = [
    (1, 20, "Arc 1: Awakening & The Kuoh Settlement"),
    (21, 42, "Arc 2: The Underworld Training Arc"),
    (43, 64, "Arc 3: Kokabiel's Fall & The Three Factions Summit"),
    (65, 92, "Arc 4: The Hero Faction & Kyoto Expedition"),
    (93, 118, "Arc 5: The Agreas Crisis & Runic Awakening"),
    (119, 144, "Arc 6: Rating Game Ascent & The Dragon King Spars"),
    (145, 166, "Arc 7: The Hades Shadow & Tartarus Crucible"),
    (167, 192, "Arc 8: Trihexa & The Great Red Benchmark"),
    (193, 214, "Arc 9: Azazel Cup & World Cup Ascent"),
    (215, 235, "Arc 10: ExE, Regalzeva & Transcendent Coronation")
]

def get_arc_name(ch_num):
    for start, end, name in ARC_MAPPING:
        if start <= ch_num <= end:
            return name
    return "Unknown Arc"

# Load existing data
with open(SUMMARIES_PATH, "r", encoding="utf-8") as f:
    old_data = json.load(f)

# Extract only the chapters list
if "chapters" in old_data:
    existing_chapters = old_data["chapters"]
else:
    existing_chapters = []

# Index existing chapters by chapter_number
chapters_by_num = {}
for ch in existing_chapters:
    if isinstance(ch, dict) and "chapter_number" in ch:
        chapters_by_num[ch["chapter_number"]] = ch

new_chapters_list = []
total_words = 0

for ch_num in range(1, 236):
    file_path = os.path.join(CH_DIR, f"chapter_{ch_num:03d}.md")
    if not os.path.exists(file_path):
        print(f"ERROR: Missing file {file_path}")
        continue
    
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    words = len(content.split())
    total_words += words
    
    # Extract title from markdown header
    first_line = content.split("\n")[0]
    m = re.search(r"^#\s*Chapter\s*\d+:\s*(.*)", first_line)
    if m:
        title = m.group(1).strip()
    else:
        # Fallback to existing title
        title = chapters_by_num.get(ch_num, {}).get("title", f"Chapter {ch_num}")
    
    arc = get_arc_name(ch_num)
    
    chapter_entry = {
        "chapter_number": ch_num,
        "title": title,
        "word_count": words,
        "arc": arc
    }
    
    # If there was a summary field in existing chapter, preserve it
    if ch_num in chapters_by_num and "summary" in chapters_by_num[ch_num]:
        chapter_entry["summary"] = chapters_by_num[ch_num]["summary"]
        
    new_chapters_list.append(chapter_entry)

# Construct pristine JSON object with ONLY standard top-level keys
clean_data = {
    "total_chapters": len(new_chapters_list),
    "total_words": total_words,
    "average_words_per_chapter": round(total_words / len(new_chapters_list), 1),
    "arcs": 10,
    "chapters": new_chapters_list
}

with open(SUMMARIES_PATH, "w", encoding="utf-8") as f:
    json.dump(clean_data, f, indent=2, ensure_ascii=False)

print(f"[SUCCESS] chapter_summaries.json cleaned and synchronized!")
print(f"Top-level keys in clean file: {list(clean_data.keys())}")
print(f"Total Chapters: {clean_data['total_chapters']}")
print(f"Total Words: {clean_data['total_words']:,}")
print(f"Average Words/Chapter: {clean_data['average_words_per_chapter']}")
print(f"\nVerification check on samples:")
for sample_ch in [1, 50, 144, 145, 150, 200, 215, 235]:
    entry = new_chapters_list[sample_ch - 1]
    print(f"  Ch {entry['chapter_number']:03d}: '{entry['title']}' | Words: {entry['word_count']} | Arc: {entry['arc']}")
