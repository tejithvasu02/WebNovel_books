# engine_phenex.py
import os
import sys
import re
from chapter_catalog import CHAPTER_TITLES

CHAPTERS_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
os.makedirs(CHAPTERS_DIR, exist_ok=True)

BANNED_WORDS = [
    'massive', 'colossal', 'kinetic', 'concussive', 'pneumatic', 'hydraulic',
    'titanic', 'suffocating', 'fathomless', 'abyss', 'incandescent', 'vulcanized',
    'palpable', 'tapestry', 'symphony', 'testament', 'kaleidoscope', 'undeniable',
    'unspoken', 'unbidden', 'supersonic', 'thermonuclear', 'microscopic', 'monomolecular',
    'in a fraction of a second', 'copper-smelling blood', 'scent of ozone',
    'unseen atmospheric pressure', 'primal terror', 'stark reminder', 'shivers ran down',
    'in that moment', 'the silence was deafening', 'little did he know', 'dance of shadows'
]

def write_chapter(ch_num, text):
    title = CHAPTER_TITLES[ch_num]
    text_clean = text.strip()
    if not text_clean.startswith(f"# Chapter {ch_num}:"):
        header = f"# Chapter {ch_num}: {title}\n\n"
        content = header + text_clean + "\n"
    else:
        content = text_clean + "\n"

    # Verify banned words in text body
    for b in BANNED_WORDS:
        if ' ' in b:
            m = re.findall(re.escape(b), text_clean, re.I)
        else:
            m = re.findall(r'\b' + b + r'\b', text_clean, re.I)
        if m:
            raise ValueError(f"Chapter {ch_num} contains banned word '{b}' ({len(m)} matches)!")

    # Check for "sixteen" or "16" in piece context
    if re.search(r'\b(sixteen|16)\s+(devils|retainers|pieces|combatants)\b', content, re.I):
        raise ValueError(f"Chapter {ch_num} contains invalid piece count (sixteen/16)! Must be 15.")

    words = len(content.split())
    if words < 100:
        raise ValueError(f"Chapter {ch_num} word count too low: {words} words!")

    fpath = os.path.join(CHAPTERS_DIR, f"chapter_{ch_num:03d}.txt")
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Verified Ch {ch_num:03d}: {words} words -> {title}")
    return words
