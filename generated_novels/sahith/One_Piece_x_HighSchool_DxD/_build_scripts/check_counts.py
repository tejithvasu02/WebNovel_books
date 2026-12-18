# check_counts.py
import re

p = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD\expand_ch5_10.py"
content = open(p, encoding="utf-8").read()

blocks = re.findall(r'ch\[(\d+)\]\s*=\s*"""(.*?)"""', content, re.DOTALL)
for n, txt in blocks:
    w = len(txt.split())
    print(f"Ch {n}: {w} words {'[OK]' if w >= 1000 else '[BELOW 1000]'}")
