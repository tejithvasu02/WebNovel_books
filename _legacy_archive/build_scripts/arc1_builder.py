# arc1_builder.py - Generates Chapters 1-40 for One Piece x High School DxD
import os, sys, re
from chapter_catalog import CHAPTER_TITLES

CHAPTERS_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD\chapters"
os.makedirs(CHAPTERS_DIR, exist_ok=True)

BANNED_WORDS = [
    'concussive', 'kinetic', 'pneumatic', 'hydraulic', 'titanic',
    'colossal', 'suffocating', 'fathomless', 'abyss', 'incandescent',
    'vulcanized', 'palpable', 'tapestry', 'symphony', 'testament',
    'supersonic', 'thermonuclear', 'microscopic', 'monomolecular',
    'in a fraction of a second', 'massive'
]

def verify_and_write(ch_num, title, text):
    header = f"# Chapter {ch_num}: {title}\n\n"
    full_content = header + text.strip() + "\n"
    
    # Check banned words
    for b in BANNED_WORDS:
        if ' ' in b:
            m = re.findall(re.escape(b), full_content, re.I)
        else:
            m = re.findall(r'\b' + b + r'\b', full_content, re.I)
        if m:
            raise ValueError(f"Chapter {ch_num} contains banned word '{b}' ({len(m)} times)!")
            
    # Check word count
    words = len(full_content.split())
    if words < 700:
        raise ValueError(f"Chapter {ch_num} word count too low: {words} words!")
        
    fpath = os.path.join(CHAPTERS_DIR, f"chapter_{ch_num:03d}.txt")
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(full_content)
    print(f"Wrote {os.path.basename(fpath)}: {words} words.")

