import os, glob, re, hashlib
from collections import Counter

CHAPTERS_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD\chapters"

BANNED_WORDS = [
    'concussive', 'kinetic', 'pneumatic', 'hydraulic', 'titanic',
    'colossal', 'suffocating', 'fathomless', 'abyss', 'incandescent',
    'vulcanized', 'palpable', 'tapestry', 'symphony', 'testament',
    'supersonic', 'thermonuclear', 'microscopic', 'monomolecular',
    'in a fraction of a second', 'massive'
]

def audit():
    errors = []
    files = sorted(glob.glob(os.path.join(CHAPTERS_DIR, "chapter_*.txt")))
    if len(files) != 200:
        errors.append(f"Expected 200 chapter files, found {len(files)}!")

    seen_hashes = {}
    seen_headers = {}

    total_words = 0
    banned_found = Counter()

    for idx, fpath in enumerate(files, 1):
        fname = os.path.basename(fpath)
        with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read().strip()

        words = len(content.split())
        total_words += words
        if words < 700:
            errors.append(f"{fname}: word count too low ({words} words)")

        # Header check
        lines = [l.strip() for l in content.splitlines() if l.strip()]
        if not lines:
            errors.append(f"{fname}: completely empty!")
            continue
        header = lines[0]
        expected_prefix = f"# Chapter {idx}:"
        if not header.startswith(expected_prefix):
            errors.append(f"{fname}: line 1 header invalid -> '{header}' (expected prefix '{expected_prefix}')")
        
        if header in seen_headers:
            errors.append(f"{fname}: duplicate header with {seen_headers[header]} -> '{header}'")
        else:
            seen_headers[header] = fname

        # Hash check
        h = hashlib.md5(content.encode('utf-8')).hexdigest()
        if h in seen_hashes:
            errors.append(f"{fname}: EXACT duplicate of {seen_hashes[h]}!")
        else:
            seen_hashes[h] = fname

        # Banned words check
        for b in BANNED_WORDS:
            if ' ' in b:
                matches = len(re.findall(re.escape(b), content, re.I))
            else:
                matches = len(re.findall(r'\b' + b + r'\b', content, re.I))
            if matches > 0:
                banned_found[b] += matches
                errors.append(f"{fname}: contains banned word '{b}' ({matches} times)")

    print("========================================")
    print("AUDIT RESULTS FOR One_Piece_x_HighSchool_DxD")
    print("========================================")
    print(f"Total chapters audited: {len(files)}")
    print(f"Total word count: {total_words}")
    print(f"Total errors/issues: {len(errors)}")
    if banned_found:
        print("Banned word occurrences:")
        for b, cnt in banned_found.items():
            print(f"  {b}: {cnt}")
    
    if not errors:
        print("\nSUCCESS: All 200 chapters are 100% compliant with BOOK_RULES.md!")
        return True
    else:
        print(f"\nAUDIT FAILED with {len(errors)} errors. First 25 errors:")
        for e in errors[:25]:
            print("  -", e)
        return False

if __name__ == "__main__":
    audit()
