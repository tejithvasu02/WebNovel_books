import os
import json

BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
with open(os.path.join(BASE, "chapter_summaries.json"), "r", encoding="utf-8") as f:
    summaries = json.load(f)

with open(os.path.join(BASE, "chapter_titles.json"), "r", encoding="utf-8") as f:
    titles = json.load(f)

for i in range(41, 61):
    t = titles.get(str(i))
    s = summaries[i-1]
    print(f"Chapter {i}: {t}")
    print(f"   Summary: {s[:220]}...\n")
