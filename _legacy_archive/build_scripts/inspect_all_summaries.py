import os, json

novel_dir = r"generated_novels\One_Piece_x_HighSchool_DxD"
with open(os.path.join(novel_dir, "chapter_summaries.json"), "r", encoding="utf-8", errors="ignore") as f:
    summaries = json.load(f)

for i in range(0, 200, 10):
    print(f"\n--- CHAPTERS {i+1} to {min(i+10, 200)} ---")
    for j in range(i, min(i+10, 200)):
        s = summaries[j] if j < len(summaries) else "None"
        # truncate s
        if len(s) > 120:
            s = s[:120] + "..."
        print(f"Ch {j+1:03d}: {s}")
