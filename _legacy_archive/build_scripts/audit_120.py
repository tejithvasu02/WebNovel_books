import glob, os, hashlib, re
from collections import Counter
from chapter_catalog import CHAPTER_TITLES

BANNED_WORDS = [
    'concussive', 'kinetic', 'pneumatic', 'hydraulic', 'titanic',
    'colossal', 'suffocating', 'fathomless', 'abyss', 'incandescent',
    'vulcanized', 'palpable', 'tapestry', 'symphony', 'testament',
    'supersonic', 'thermonuclear', 'microscopic', 'monomolecular',
    'in a fraction of a second', 'massive'
]

CHAPTERS_DIR = r'c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD\chapters'

errors = []
total_words = 0
for ch in range(1, 121):
    fpath = os.path.join(CHAPTERS_DIR, f'chapter_{ch:03d}.txt')
    if not os.path.exists(fpath):
        errors.append(f'Ch {ch}: file missing!')
        continue
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read().strip()
    words = len(content.split())
    total_words += words
    if words < 700:
        errors.append(f'Ch {ch}: word count {words} < 700')
    title = CHAPTER_TITLES[ch]
    expected_header = f'# Chapter {ch}: {title}'
    lines = content.splitlines()
    if not lines or lines[0].strip() != expected_header:
        errors.append(f'Ch {ch}: invalid header {lines[0] if lines else "EMPTY"}')
    for b in BANNED_WORDS:
        pattern = re.escape(b) if ' ' in b else r'\b' + b + r'\b'
        if re.search(pattern, content, re.I):
            errors.append(f'Ch {ch}: contains banned word "{b}"')

print(f'Audited Chapters 1-120: Total words = {total_words}, Errors = {len(errors)}')
if errors:
    for e in errors[:10]:
        print(' -', e)
