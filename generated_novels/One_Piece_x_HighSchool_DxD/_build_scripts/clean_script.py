import re
import sys
import os

BASE_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE_DIR)
from engine_revision import BANNED_PHRASES, audit_and_save_chapter

target_file = os.path.join(BASE_DIR, "expand_ch5_10.py")
with open(target_file, "r", encoding="utf-8") as f:
    text = f.read()

# Replacements for banned words in Ch 8-10
# massive -> heavy / vast / towering / immense
# colossal -> towering / enormous / monstrous / staggering
# kinetic -> physical / striking
# concussive -> jarring / bludgeoning / violent
# pneumatic -> iron-locked / mechanical
# hydraulic -> pressurized / surging
# titanic -> monstrous / towering
# suffocating -> choking / stifling
# abyss -> deep dark / void
# kaleidoscope -> shifting sea / storm
# undeniable -> plain / unmistakable
# unspoken -> quiet / silent
# unbidden -> uncalled / sudden
# palpable -> thick / heavy

replacements = {
    r'\bmassive\b': 'heavy',
    r'\bMassive\b': 'Heavy',
    r'\bcolossal\b': 'enormous',
    r'\bColossal\b': 'Enormous',
    r'\bkinetic\b': 'physical',
    r'\bKinetic\b': 'Physical',
    r'\bconcussive\b': 'jarring',
    r'\bConcussive\b': 'Jarring',
    r'\btitanic\b': 'towering',
    r'\bTitanic\b': 'Towering',
    r'\bsuffocating\b': 'choking',
    r'\bSuffocating\b': 'Choking',
    r'\babyss\b': 'void',
    r'\bAbyss\b': 'Void',
    r'\bkaleidoscope\b': 'storm',
    r'\bKaleidoscope\b': 'Storm',
    r'\bundeniable\b': 'unmistakable',
    r'\bUndeniable\b': 'Unmistakable',
    r'\bunspoken\b': 'silent',
    r'\bUnspoken\b': 'Silent',
    r'\bunbidden\b': 'sudden',
    r'\bUnbidden\b': 'Sudden',
    r'\bpalpable\b': 'thick',
    r'\bPalpable\b': 'Thick',
}

for pattern, repl in replacements.items():
    text = re.sub(pattern, repl, text)

with open(target_file, "w", encoding="utf-8") as f:
    f.write(text)

print("Cleaned expand_ch5_10.py")
