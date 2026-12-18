import os
import json

BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
with open(os.path.join(BASE, "chapter_summaries.json"), "r", encoding="utf-8") as f:
    summaries = json.load(f)

with open(os.path.join(BASE, "chapter_titles.json"), "r", encoding="utf-8") as f:
    titles = json.load(f)

print(f"Total titles: {len(titles)}, Total summaries: {len(summaries)}")
print("Type of element in summaries:", type(summaries[0]))
if isinstance(summaries[0], dict):
    print("Keys:", summaries[0].keys())
    print("Item 0:", summaries[0])
else:
    print("Item 0:", summaries[0][:150])

for i in range(7, 10):
    print(f"\n=== Chapter {i+1} ===")
    print(summaries[i])
