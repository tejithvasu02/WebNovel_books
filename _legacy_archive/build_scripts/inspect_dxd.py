import os, glob, hashlib, re, json
from collections import Counter

novel_dir = r"generated_novels\One_Piece_x_HighSchool_DxD"
chapters_dir = os.path.join(novel_dir, "chapters")

print("=== 1. SYNOPSIS SUMMARY ===")
with open(os.path.join(novel_dir, "synopsis.md"), "r", encoding="utf-8", errors="ignore") as f:
    synopsis = f.read()
print(synopsis[:1500])
print("\n... [truncated synopsis]\n")

print("=== 2. MASTER OUTLINE ARCS ===")
with open(os.path.join(novel_dir, "master_outline.txt"), "r", encoding="utf-8", errors="ignore") as f:
    outline = f.read()
# Print lines with ARC or Chapter ranges
for line in outline.splitlines():
    if "ARC " in line or "Arc Title" in line or "Chapter Breakdown" in line or line.startswith("## ") or line.startswith("### "):
        print(line)

print("\n=== 3. CHAPTER DUPLICATION & HASH CHECK ===")
files = sorted(glob.glob(os.path.join(chapters_dir, "chapter_*.txt")))
hashes = {}
exact_duplicates = []
word_counts = []
banned_words = [
    'concussive', 'kinetic', 'pneumatic', 'hydraulic', 'titanic',
    'colossal', 'suffocating', 'fathomless', 'abyss', 'incandescent',
    'vulcanized', 'palpable', 'tapestry', 'symphony', 'testament',
    'supersonic', 'thermonuclear', 'microscopic', 'monomolecular',
    'in a fraction of a second', 'massive'
]
banned_counts = Counter()

first_lines = []

for idx, fpath in enumerate(files, 1):
    with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read().strip()
    words = len(content.split())
    word_counts.append(words)
    
    # Header
    lines = [l.strip() for l in content.splitlines() if l.strip()]
    header = lines[0] if lines else "EMPTY"
    first_lines.append((idx, header))

    # Hash
    h = hashlib.md5(content.encode('utf-8')).hexdigest()
    if h in hashes:
        exact_duplicates.append((hashes[h], idx))
    else:
        hashes[h] = idx

    # Banned words
    for b in banned_words:
        if ' ' in b:
            matches = len(re.findall(re.escape(b), content, re.I))
        else:
            matches = len(re.findall(r'\b' + b + r'\b', content, re.I))
        if matches > 0:
            banned_counts[b] += matches

print(f"Total chapters: {len(files)}")
print(f"Exact duplicates found: {len(exact_duplicates)}")
for orig, dupe in exact_duplicates:
    print(f"  Chapter {dupe} is exact duplicate of Chapter {orig}")

print(f"\nWord count stats:")
print(f"  Min: {min(word_counts)}, Max: {max(word_counts)}, Avg: {sum(word_counts)/len(word_counts):.1f}")
print(f"  Chapters < 500 words: {[i+1 for i, w in enumerate(word_counts) if w < 500]}")

print("\nBanned word occurrences across manuscript:")
for b, cnt in banned_counts.most_common():
    print(f"  {b}: {cnt}")

print("\nSample chapter headers (first 10 and last 10):")
for idx, h in first_lines[:10]:
    print(f"  Ch {idx:03d}: {h}")
print("  ...")
for idx, h in first_lines[-10:]:
    print(f"  Ch {idx:03d}: {h}")
