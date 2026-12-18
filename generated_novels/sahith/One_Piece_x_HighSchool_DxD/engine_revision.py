# engine_revision.py
import os
import sys
import re
import json

BASE_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
ORIGINAL_CHAPTERS_DIR = os.path.join(BASE_DIR, "chapters")
REVISED_CHAPTERS_DIR = os.path.join(BASE_DIR, "revised_chapters")
CONTINUITY_TRACKER = os.path.join(BASE_DIR, "continuity_tracker.md")
TITLES_PATH = os.path.join(BASE_DIR, "chapter_titles.json")

os.makedirs(REVISED_CHAPTERS_DIR, exist_ok=True)

with open(TITLES_PATH, "r", encoding="utf-8") as f:
    CHAPTER_TITLES = {int(k): v for k, v in json.load(f).items()}

BANNED_PHRASES = [
    'a testament to', 'little did they know', 'little did he know', 'in a dance of',
    'unbeknownst to', 'a symphony of', 'sent shivers down his spine', 'shivers down his spine',
    'shivers ran down', 'palpable tension', 'palpable', 'massive', 'colossal',
    'kinetic', 'concussive', 'pneumatic', 'hydraulic', 'titanic', 'suffocating',
    'fathomless', 'abyss', 'kaleidoscope', 'undeniable', 'unspoken', 'unbidden',
    'supersonic', 'thermonuclear', 'microscopic', 'monomolecular', 'copper-smelling blood',
    'primal terror', 'stark reminder', 'in that moment', 'the silence was deafening',
    'dance of shadows'
]

def audit_and_save_chapter(ch_num, content_text):
    title = CHAPTER_TITLES.get(ch_num, f"Chapter {ch_num}")
    text_clean = content_text.strip()
    expected_header = f"# Chapter {ch_num}: {title}"

    if not text_clean.startswith(f"# Chapter {ch_num}:"):
        full_text = f"{expected_header}\n\n{text_clean}\n"
    else:
        full_text = f"{text_clean}\n"

    # Verify banned phrases
    body_text = "\n".join(full_text.splitlines()[1:])
    found_banned = []
    for b in BANNED_PHRASES:
        if ' ' in b:
            m = re.findall(re.escape(b), body_text, re.I)
        else:
            m = re.findall(r'\b' + b + r'\b', body_text, re.I)
        if m:
            found_banned.append((b, len(m)))

    if found_banned:
        err_msg = ", ".join([f"'{b}' ({c}x)" for b, c in found_banned])
        raise ValueError(f"Chapter {ch_num} contains banned phrases: {err_msg}")

    # Verify word count >= 1000
    words = len(full_text.split())
    if words < 1000:
        raise ValueError(f"Chapter {ch_num} FAILED word count requirement: {words} words (Minimum is 1,000 words!)")

    out_file = os.path.join(REVISED_CHAPTERS_DIR, f"chapter_{ch_num:03d}.md")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(full_text)

    print(f"Verified Ch {ch_num:03d}: {words} words -> '{title}' [OK]")
    return words
