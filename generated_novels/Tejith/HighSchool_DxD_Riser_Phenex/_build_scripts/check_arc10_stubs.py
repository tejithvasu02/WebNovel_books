import os, json

ROOT = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
CH_DIR = os.path.join(ROOT, "chapters")
SUMMARIES_PATH = os.path.join(ROOT, "chapter_summaries.json")

print("--- CHAPTERS 215 TO 235 STATUS ---")
with open(SUMMARIES_PATH, "r", encoding="utf-8") as f:
    summaries = json.load(f)

for ch in range(215, 236):
    s = summaries.get(str(ch), {})
    title = s.get("title", "Unknown")
    arc = s.get("arc", "Unknown")
    path = os.path.join(CH_DIR, f"chapter_{ch:03d}.md")
    words = 0
    first_lines = ""
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        text = "".join(lines)
        words = len(text.split())
        first_lines = "".join(lines[:4]).strip()
    print(f"Ch {ch:03d}: {title} | Words: {words} | {first_lines[:80]}")
