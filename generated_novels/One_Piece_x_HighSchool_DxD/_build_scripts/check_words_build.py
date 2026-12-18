import re
import sys
import os

BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import BANNED_PHRASES

with open(os.path.join(BASE, "build_ch08_ch14.py"), "r", encoding="utf-8") as f:
    text = f.read()

# Find chapter strings
matches = re.findall(r'ch\[(\d+)\]\s*=\s*\"\"\"(.*?)\"\"\"', text, re.DOTALL)
for num, content in matches:
    words = len(content.split())
    found_banned = []
    for b in BANNED_PHRASES:
        pattern = r'\b' + re.escape(b) + r'\b' if ' ' not in b else re.escape(b)
        m = re.findall(pattern, content, re.I)
        if m:
            found_banned.append(f"{b} ({len(m)}x)")
    print(f"Chapter {num}: {words} words | Banned: {found_banned}")
