import json, os

base_dir = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(base_dir, "chapter_summaries.json")

with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

for idx, entry in enumerate(data[90:105], start=91):
    print(f"Ch {idx}:\n{entry}\n")
