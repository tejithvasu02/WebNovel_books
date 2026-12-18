import os

base_dir = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
rev_dir = os.path.join(base_dir, "revised_chapters")

completed = []
missing = []
under_1000 = []

for i in range(1, 201):
    path = os.path.join(rev_dir, f"chapter_{i:03d}.md")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            words = len(f.read().split())
        completed.append((i, words))
        if words < 1000:
            under_1000.append((i, words))
    else:
        missing.append(i)

print(f"Total completed: {len(completed)} / 200")
if completed:
    print(f"Latest completed: Chapter {completed[-1][0]} ({completed[-1][1]} words)")
if under_1000:
    print(f"WARNING: Under 1,000 words: {under_1000}")
else:
    print("ALL completed chapters are strictly >= 1,000 words!")
if missing:
    print(f"Next to write: Chapter {missing[0]} to {missing[-1]}")
