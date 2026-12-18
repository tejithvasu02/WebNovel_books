import os, sys
sys.path.insert(0, r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts")
import build_and_verify_batch_23 as b

chapters = [
    (225, b.ch225_title, b.ch225_content),
    (226, b.ch226_title, b.ch226_content),
    (227, b.ch227_title, b.ch227_content),
    (228, b.ch228_title, b.ch228_content),
    (229, b.ch229_title, b.ch229_content),
    (230, b.ch230_title, b.ch230_content),
    (231, b.ch231_title, b.ch231_content),
    (232, b.ch232_title, b.ch232_content),
    (233, b.ch233_title, b.ch233_content),
    (234, b.ch234_title, b.ch234_content),
    (235, b.ch235_title, b.ch235_content),
]

for num, title, text in chapters:
    full_text = f"# Chapter {num}: {title}\n\n" + text.strip() + "\n"
    words = len(full_text.split())
    banned = [w for w in b.BANNED_WORDS if w in full_text.lower()]
    print(f"Ch {num:03d}: {words:4d} words | Banned: {banned}")
