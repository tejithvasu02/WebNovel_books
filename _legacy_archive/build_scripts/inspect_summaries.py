import os, json

novel_dir = r"generated_novels\One_Piece_x_HighSchool_DxD"
with open(os.path.join(novel_dir, "chapter_summaries.json"), "r", encoding="utf-8", errors="ignore") as f:
    summaries = json.load(f)

print(f"Total items in list: {len(summaries)}")
print("Item 0:", summaries[0])
print("Item 10:", summaries[10])
print("Item 40:", summaries[40])
print("Item 80:", summaries[80])
print("Item 120:", summaries[120])
print("Item 160:", summaries[160])
print("Item 199:", summaries[199])
