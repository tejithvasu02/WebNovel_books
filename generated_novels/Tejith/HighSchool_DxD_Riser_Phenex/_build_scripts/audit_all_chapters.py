import re
from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

BANNED_WORDS = [
    r"\btapestry\b", r"\btestament\b", r"\bpalpable\b", r"\bdance of\b",
    r"\bsymphony\b", r"\bshivers down\b", r"\bunbeknownst\b",
    r"\blittle did they know\b", r"\bhydraulic\b", r"\bkinetic\b",
    r"\bmicroscopic\b", r"\bmassive\b", r"\bcolossal\b",
    r"\bsuffocating\b", r"\bincandescent\b", r"\bconcussive\b"
]

def audit():
    total_chapters = 235
    errors = []
    word_counts = {}
    
    print(f"--- AUDITING CHAPTERS 1 TO {total_chapters} ---")
    for i in range(1, total_chapters + 1):
        f = chapters_dir / f"chapter_{i:03d}.md"
        if not f.exists():
            errors.append(f"MISSING FILE: chapter_{i:03d}.md")
            continue
        txt = f.read_text(encoding="utf-8")
        words = len(txt.split())
        word_counts[i] = words
        
        if words < 1000:
            errors.append(f"Ch {i:03d}: ONLY {words} words (< 1000 target)")
            
        banned_found = []
        for b in BANNED_WORDS:
            matches = re.findall(b, txt, re.IGNORECASE)
            if matches:
                banned_found.extend(matches)
        if banned_found:
            errors.append(f"Ch {i:03d}: BANNED WORDS FOUND -> {banned_found}")
            
    print(f"Total checked: {len(word_counts)}")
    print(f"Minimum word count: {min(word_counts.values())} words (Chapter {min(word_counts, key=word_counts.get)})")
    print(f"Maximum word count: {max(word_counts.values())} words (Chapter {max(word_counts, key=word_counts.get)})")
    total_words = sum(word_counts.values())
    avg_words = total_words / len(word_counts)
    print(f"Total novel words: {total_words:,} words (Average: {avg_words:.1f} words/chapter)")
    
    if errors:
        print(f"\nFAILURE! {len(errors)} issues detected:")
        for e in errors[:20]:
            print("  ", e)
    else:
        print("\nALL 235 CHAPTERS ARE 100% CLEAN AND PASS AUDIT!")

if __name__ == "__main__":
    audit()
