import os, sys
sys.path.insert(0, r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts")
import expand_and_finalize_batch_21 as b

chapters = [
    (205, b.ch205_title, b.ch205_content),
    (206, b.ch206_title, b.ch206_content),
    (207, b.ch207_title, b.ch207_content),
    (208, b.ch208_title, b.ch208_content),
    (209, b.ch209_title, b.ch209_content),
    (210, b.ch210_title, b.ch210_content),
    (211, b.ch211_title, b.ch211_content),
    (212, b.ch212_title, b.ch212_content),
    (213, b.ch213_title, b.ch213_content),
    (214, b.ch214_title, b.ch214_content),
]

for num, title, text in chapters:
    full_text = f"# Chapter {num}: {title}\n\n" + text.strip() + "\n"
    words = len(full_text.split())
    banned = [w for w in b.BANNED_WORDS if w in full_text.lower()]
    print(f"Ch {num:03d}: {words:4d} words | Banned: {banned}")
