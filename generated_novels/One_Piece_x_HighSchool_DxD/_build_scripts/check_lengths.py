# check_lengths.py
with open(r'c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD\build_ch151_155.py', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'chapters\[(\d+)\]\s*=\s*\"\"\"(.*?)\"\"\"', text, re.DOTALL)
for ch_num, content in matches:
    print(f'Ch {ch_num}: {len(content.split())} words')
