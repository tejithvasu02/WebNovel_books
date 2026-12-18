import re, sys, os
BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import BANNED_PHRASES

with open(os.path.join(BASE, "build_ch15_ch20.py"), "r", encoding="utf-8") as f:
    text = f.read()

# Replace massive with heavy or thick
text = re.sub(r'\bmassive\b', 'heavy', text)
text = re.sub(r'\bMassive\b', 'Heavy', text)

with open(os.path.join(BASE, "build_ch15_ch20.py"), "w", encoding="utf-8") as f:
    f.write(text)

# Check all chapters
matches = re.findall(r'ch\[(\d+)\]\s*=\s*\"\"\"(.*?)\"\"\"', text, re.DOTALL)
for num, content in matches:
    words = len(content.split())
    found = []
    for b in BANNED_PHRASES:
        pattern = r'\b' + re.escape(b) + r'\b' if ' ' not in b else re.escape(b)
        m = re.findall(pattern, content, re.I)
        if m:
            found.append(f"{b} ({len(m)}x)")
    print(f"Chapter {num}: {words} words | Banned: {found}")
