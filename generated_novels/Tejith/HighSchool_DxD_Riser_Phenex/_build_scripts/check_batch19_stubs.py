import os, json

with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapter_summaries.json", "r", encoding="utf-8") as f:
    d = json.load(f)

print("--- CHAPTER SUMMARIES 185-194 ---")
for item in d["chapters"]:
    num = item.get("chapter_number")
    if 185 <= num <= 194:
        print(f"Ch {num}: {item.get('title')} [{item.get('arc')}]")

print("\n--- STUB CONTENTS FROM EXISTING FILES 185-194 ---")
ch_dir = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
for i in range(185, 195):
    fname = f"chapter_{i:03d}.md"
    fpath = os.path.join(ch_dir, fname)
    if os.path.exists(fpath):
        with open(fpath, "r", encoding="utf-8") as f:
            print(f"[{fname}]: {f.read().strip()}\n")
    else:
        print(f"[{fname}]: Not found\n")
