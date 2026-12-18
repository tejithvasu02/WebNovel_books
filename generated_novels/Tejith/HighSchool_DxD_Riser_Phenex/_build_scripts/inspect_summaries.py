import json, os

with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapter_summaries.json", "r", encoding="utf-8") as f:
    data = json.load(f)

for item in data["chapters"]:
    num = item.get("chapter_number")
    if 165 <= num <= 174:
        print(f"Ch {num}: {item.get('title')} [{item.get('arc')}]")
        print(f"  Summary: {item.get('summary')}")
        print(f"  Characters: {item.get('characters')}")
        print(f"  Key events: {item.get('key_events')}")

print("\n--- STUB CONTENTS FROM EXISTING CHAPTER FILES ---")
ch_dir = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
for i in range(165, 175):
    fname = f"chapter_{i:03d}.md"
    fpath = os.path.join(ch_dir, fname)
    if os.path.exists(fpath):
        with open(fpath, "r", encoding="utf-8") as cf:
            content = cf.read().strip()
            print(f"\n[{fname}]\n{content}\n")
