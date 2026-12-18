with open(r'c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD\build_ch196_200.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
blocks = re.findall(r'chapters\[(19[6-9]|200)\]\s*=\s*\"\"\"(.*?)\"\"\"', text, re.DOTALL)
for ch, b in blocks:
    print(f"Ch {ch}: {len(b.split())} words")




