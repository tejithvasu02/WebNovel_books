import os

novel_dir = r"generated_novels\One_Piece_x_HighSchool_DxD"
with open(os.path.join(novel_dir, "master_outline.txt"), "r", encoding="utf-8", errors="ignore") as f:
    text = f.read()

# find ARC 2, ARC 3, ARC 4
lines = text.splitlines()
recording = False
for l in lines:
    if "## ARC 2:" in l:
        recording = True
    if "## ARC 5:" in l:
        recording = False
    if recording:
        print(l)
