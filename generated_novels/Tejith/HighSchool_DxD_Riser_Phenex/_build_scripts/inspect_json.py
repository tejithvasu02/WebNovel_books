import json

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapter_summaries.json"
with open(path, "r", encoding="utf-8") as f:
    data = json.load(f)

keys_set = set()
for ch in data["chapters"]:
    keys_set.update(ch.keys())
print("All keys present in data['chapters'] entries:", keys_set)

print("\nChapter 5 entry:")
print(json.dumps(data["chapters"][4], indent=2))
print("\nChapter 10 entry:")
print(json.dumps(data["chapters"][9], indent=2))
