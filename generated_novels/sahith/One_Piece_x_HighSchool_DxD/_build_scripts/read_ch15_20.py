import os

BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
for i in range(15, 21):
    p = os.path.join(BASE, "chapters", f"chapter_{i:03d}.txt")
    with open(p, "r", encoding="utf-8") as f:
        print(f"=== ORIGINAL CH {i} ===")
        print(f.read())
        print("=" * 60 + "\n")
