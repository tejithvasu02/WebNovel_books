import json
import os

BASE_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
SUMMARIES_JSON = os.path.join(BASE_DIR, "chapter_summaries.json")
CH_DIR = os.path.join(BASE_DIR, "chapters")

with open(SUMMARIES_JSON, "r", encoding="utf-8") as f:
    data = json.load(f)

for c in data["chapters"]:
    c_num = c["chapter_number"]
    if 93 <= c_num <= 118:
        ch_file = os.path.join(CH_DIR, f"chapter_{c_num:03d}.md")
        words = 0
        if os.path.exists(ch_file):
            with open(ch_file, "r", encoding="utf-8") as cf:
                words = len(cf.read().split())
        print(f"CH {c_num:03d}: {c['title']} | Existing words: {words} | Summary: {c.get('summary', '')[:60]}...")
