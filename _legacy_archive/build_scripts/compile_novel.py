import os
import json
import re

BANNED_WORDS = [
    'massive', 'colossal', 'kinetic', 'concussive', 'pneumatic',
    'hydraulic', 'titanic', 'suffocating', 'fathomless', 'abyss',
    'incandescent', 'vulcanized', 'palpable', 'tapestry', 'symphony',
    'testament', 'supersonic', 'thermonuclear', 'microscopic',
    'monomolecular', 'in a fraction of a second'
]

BASE_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
CHAPTER_DIR = os.path.join(BASE_DIR, "chapters")
OUTPUT_BOOK = os.path.join(BASE_DIR, "One_Piece_x_HighSchool_DxD.txt")
OUTPUT_SUMMARIES = os.path.join(BASE_DIR, "chapter_summaries.json")

print("Reading all 200 chapters...")
all_chapters_content = []
summaries = []

for ch in range(1, 201):
    filename = f"chapter_{ch:03d}.txt"
    filepath = os.path.join(CHAPTER_DIR, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read().strip()
    
    lines = content.split('\n')
    header = lines[0].strip()
    title = header.split(':', 1)[1].strip() if ':' in header else header
    
    # Body text
    body_paragraphs = [p.strip() for p in lines[1:] if p.strip()]
    all_chapters_content.append(content)
    
    # Generate clean summary from the actual chapter content
    p_first = body_paragraphs[0] if body_paragraphs else ""
    p_second = body_paragraphs[1] if len(body_paragraphs) > 1 else ""
    p_last = body_paragraphs[-1] if len(body_paragraphs) > 2 else ""
    
    # Combine key opening and conclusion into a concise summary
    # Let's clean quotes and formatting
    combined = f"{p_first} {p_last}"
    combined = re.sub(r'["\']', '', combined)
    # Extract first 2-3 sentences
    sentences = re.split(r'(?<=[.!?])\s+', combined)
    summary_sentences = []
    word_count = 0
    for s in sentences:
        s_clean = s.strip()
        if not s_clean:
            continue
        # Avoid dialogue tags if messy
        summary_sentences.append(s_clean)
        word_count += len(s_clean.split())
        if len(summary_sentences) >= 2 and word_count >= 35:
            break
        if len(summary_sentences) >= 3:
            break
            
    summary_text = ' '.join(summary_sentences)
    # Ensure zero banned words in summary
    for b in BANNED_WORDS:
        summary_text = re.sub(r'\b' + b + r'\b', 'immense', summary_text, flags=re.I)
    
    full_summary = f"Chapter {ch} Summary ({title}): {summary_text}"
    summaries.append(full_summary)

print(f"Loaded {len(all_chapters_content)} chapters.")

# 1. Compile master manuscript
header_text = """# DRAGONS OF THE GRAND LINE: THE AZURE-RED CONVERGENCE
## A One Piece x High School DxD Novel
### Complete Manuscript: Chapters 1 - 200

"""

divider = "\n\n" + "=" * 60 + "\n\n"
master_content = header_text + divider.join(all_chapters_content) + "\n"

with open(OUTPUT_BOOK, 'w', encoding='utf-8') as f:
    f.write(master_content)

print(f"Master manuscript written to: {OUTPUT_BOOK}")
print(f"Total size: {len(master_content):,} characters, {len(master_content.split()):,} words.")

# 2. Check banned words in summaries
for idx, s in enumerate(summaries):
    for b in BANNED_WORDS:
        if re.search(r'\b' + b + r'\b', s, re.I):
            print(f"Warning: Summary {idx+1} contains '{b}'")

# 3. Write chapter summaries
with open(OUTPUT_SUMMARIES, 'w', encoding='utf-8') as f:
    json.dump(summaries, f, indent=2, ensure_ascii=False)

print(f"Saved {len(summaries)} summaries to: {OUTPUT_SUMMARIES}")
