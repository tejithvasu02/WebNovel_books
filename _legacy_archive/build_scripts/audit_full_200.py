import os
import re
from chapter_catalog import CHAPTER_TITLES

BANNED_WORDS = [
    'massive', 'colossal', 'kinetic', 'concussive', 'pneumatic',
    'hydraulic', 'titanic', 'suffocating', 'fathomless', 'abyss',
    'incandescent', 'vulcanized', 'palpable', 'tapestry', 'symphony',
    'testament', 'supersonic', 'thermonuclear', 'microscopic',
    'monomolecular', 'in a fraction of a second'
]

CHAPTER_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD\chapters"

errors = []
word_counts = []
banned_matches = []
header_mismatches = []
trailer_endings = []

trailer_patterns = [
    r"the stage was set",
    r"awaited them\.$",
    r"was just beginning\.$",
    r"would never be the same\.$",
    r"the dawn had arrived\.$"
]

print("Starting Full 200-Chapter Audit...")

for ch in range(1, 201):
    filename = f"chapter_{ch:03d}.txt"
    filepath = os.path.join(CHAPTER_DIR, filename)
    
    if not os.path.exists(filepath):
        errors.append(f"Missing file: {filename}")
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    lines = content.strip().split('\n')
    if not lines:
        errors.append(f"Ch {ch} is empty!")
        continue
        
    header = lines[0].strip()
    expected_title = CHAPTER_TITLES.get(ch)
    if not expected_title:
        errors.append(f"No catalog title mapped for Ch {ch}")
    else:
        expected_header = f"# Chapter {ch}: {expected_title}"
        if header != expected_header:
            header_mismatches.append(f"Ch {ch} Header Mismatch:\n  Found:    {header}\n  Expected: {expected_header}")
            
    # Word count (excluding header)
    body_text = '\n'.join(lines[1:]).strip()
    words = len(body_text.split())
    word_counts.append(words)
    
    if words < 700:
        errors.append(f"Ch {ch} word count too low: {words} words (< 700)")
        
    # Check banned words
    for b in BANNED_WORDS:
        pattern = re.escape(b) if ' ' in b else r'\b' + b + r'\b'
        matches = list(re.finditer(pattern, body_text, re.I))
        if matches:
            banned_matches.append(f"Ch {ch} contains banned word '{b}' ({len(matches)} times)")
            
    # Check movie-trailer endings
    last_line = lines[-1].strip().lower()
    for tp in trailer_patterns:
        if re.search(tp, last_line):
            trailer_endings.append(f"Ch {ch} suspected trailer ending: '{lines[-1].strip()}'")

print(f"Total Chapters Audited: {len(word_counts)} / 200")
print(f"Min Word Count: {min(word_counts) if word_counts else 0}")
print(f"Max Word Count: {max(word_counts) if word_counts else 0}")
print(f"Average Word Count: {sum(word_counts)/len(word_counts):.1f}" if word_counts else "No words")
print(f"Total Words Across 200 Chapters: {sum(word_counts):,}")

if header_mismatches:
    print(f"\nHeader Mismatches ({len(header_mismatches)}):")
    for hm in header_mismatches[:10]:
        print(hm)
    if len(header_mismatches) > 10:
        print(f"... and {len(header_mismatches) - 10} more.")

if banned_matches:
    print(f"\nBanned Words Found ({len(banned_matches)}):")
    for bm in banned_matches:
        print(bm)

if trailer_endings:
    print(f"\nTrailer Endings Found ({len(trailer_endings)}):")
    for te in trailer_endings:
        print(te)

if errors:
    print(f"\nErrors Found ({len(errors)}):")
    for err in errors:
        print(err)

if not header_mismatches and not banned_matches and not errors:
    print("\nPERFECT AUDIT: ALL 200 CHAPTERS PASS WITH ZERO DEFECTS!")
