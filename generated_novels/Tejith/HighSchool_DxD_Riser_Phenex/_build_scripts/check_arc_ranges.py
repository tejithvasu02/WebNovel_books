import json

with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapter_summaries.json", "r", encoding="utf-8") as f:
    d = json.load(f)

arc_ranges = {}
for item in d["chapters"]:
    arc = item.get("arc", "Unknown")
    num = item.get("chapter_number")
    if arc not in arc_ranges:
        arc_ranges[arc] = [num, num]
    else:
        arc_ranges[arc][0] = min(arc_ranges[arc][0], num)
        arc_ranges[arc][1] = max(arc_ranges[arc][1], num)

for arc, (start, end) in arc_ranges.items():
    print(f"{arc}: Chapters {start} - {end} (Total {end - start + 1} chapters)")
