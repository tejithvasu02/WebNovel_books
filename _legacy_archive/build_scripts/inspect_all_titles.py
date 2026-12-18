import os, glob

chapters_dir = r"generated_novels\One_Piece_x_HighSchool_DxD\chapters"
files = sorted(glob.glob(os.path.join(chapters_dir, "chapter_*.txt")))

for i in range(0, 200, 10):
    batch = files[i:i+10]
    print(f"\n--- CHAPTERS {i+1} to {min(i+10, 200)} ---")
    for fpath in batch:
        with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
            lines = [l.strip() for l in f if l.strip()]
        ch_name = os.path.basename(fpath)
        h = lines[0] if lines else "EMPTY"
        first_p = lines[1][:100] if len(lines) > 1 else ""
        print(f"{ch_name}: {h} | {first_p}...")
