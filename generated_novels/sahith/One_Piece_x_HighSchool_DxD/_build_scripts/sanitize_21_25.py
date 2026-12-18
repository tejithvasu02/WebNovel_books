import re, sys, os
BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import BANNED_PHRASES

with open(os.path.join(BASE, "expand_ch21_25_full.py"), "r", encoding="utf-8") as f:
    text = f.read()

# Replace any banned words if found
replacements = {
    r'\bmassive\b': 'heavy',
    r'\bMassive\b': 'Heavy',
    r'\bconcussive\b': 'jarring',
    r'\bConcussive\b': 'Jarring',
    r'\bcolossal\b': 'enormous',
    r'\bColossal\b': 'Enormous',
    r'\bkinetic\b': 'striking',
    r'\bKinetic\b': 'Striking',
    r'\btitanic\b': 'towering',
    r'\bTitanic\b': 'Towering',
    r'\bsuffocating\b': 'stifling',
    r'\bSuffocating\b': 'Stifling',
    r'\babyss\b': 'void',
    r'\bAbyss\b': 'Void',
    r'\bpneumatic\b': 'mechanical',
    r'\bPneumatic\b': 'Mechanical',
}

for pat, rep in replacements.items():
    text = re.sub(pat, rep, text)

with open(os.path.join(BASE, "expand_ch21_25_full.py"), "w", encoding="utf-8") as f:
    f.write(text)

print("Checked & sanitized expand_ch21_25_full.py")
