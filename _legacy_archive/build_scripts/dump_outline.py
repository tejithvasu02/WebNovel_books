import os

novel_dir = r"generated_novels\One_Piece_x_HighSchool_DxD"
with open(os.path.join(novel_dir, "master_outline.txt"), "r", encoding="utf-8", errors="ignore") as f:
    outline = f.read()

# print with line numbers or sections
print(f"Total outline length: {len(outline)} characters, {len(outline.splitlines())} lines\n")

# print the full outline
for line in outline.splitlines():
    print(line)
