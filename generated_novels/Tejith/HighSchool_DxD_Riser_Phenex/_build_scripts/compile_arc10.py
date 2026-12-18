import os, re

ROOT = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex"
CH_DIR = os.path.join(ROOT, "chapters")
OUTPUT_FILE = os.path.join(ROOT, "HighSchool_DxD_Riser_Phenex_Arc10_Ch215_235.md")

BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

header = """# High School DxD: Riser Phenex
## Arc 10: ExE, Regalzeva & Transcendent Coronation (Chapters 215–235)

---
"""

content = [header]
total_words = 0
all_pass = True

print("Auditing and compiling Arc 10 (Chapters 215–235)...")
for ch in range(215, 236):
    path = os.path.join(CH_DIR, f"chapter_{ch:03d}.md")
    if not os.path.exists(path):
        print(f"ERROR: Missing {path}")
        all_pass = False
        continue
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    words = len(text.split())
    total_words += words
    found_banned = [b for b in BANNED_WORDS if re.search(r"\b" + re.escape(b) + r"\b", text, re.IGNORECASE)]
    if words < 1000 or found_banned:
        print(f"FAIL Chapter {ch}: {words} words, Banned: {found_banned}")
        all_pass = False
    else:
        print(f"  [PASS] Chapter {ch:03d}: {words:4d} words | 0 banned words")
    content.append(text.strip())
    content.append("\n\n---\n\n")

if all_pass:
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(content))
    print(f"\n[SUCCESS] Arc 10 Master Volume compiled successfully: {OUTPUT_FILE}")
    print(f"Total Chapters: 21 (Ch 215-235)")
    print(f"Total Words: {total_words:,} words (Avg: {total_words // 21} words/chapter)")
else:
    print("\n[ERROR] Arc 10 compilation halted due to audit failures.")
