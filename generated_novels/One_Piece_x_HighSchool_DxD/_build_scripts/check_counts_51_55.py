import sys, os, re
BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
with open(os.path.join(BASE, "build_ch51_55.py"), "r", encoding="utf-8") as f:
    text = f.read()

matches = dict(re.findall(r'ch\[(\d+)\]\s*=\s*\"\"\"(.*?)\"\"\"', text, re.DOTALL))
for k, v in matches.items():
    print(f"Ch {k}: {len(v.split())} words")
