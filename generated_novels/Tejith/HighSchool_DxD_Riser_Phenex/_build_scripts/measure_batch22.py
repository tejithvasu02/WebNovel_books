import os, sys
sys.path.insert(0, r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts")
import build_and_verify_batch_22 as b

chapters = [
    (215, b.ch215_title, b.ch215_content),
    (216, b.ch216_title, b.ch216_content),
    (217, b.ch217_title, b.ch217_content),
    (218, b.ch218_title, b.ch218_content),
    (219, b.ch219_title, b.ch219_content),
    (220, b.ch220_title, b.ch220_content),
    (221, b.ch221_title, b.ch221_content),
    (222, b.ch222_title, b.ch222_content),
    (223, b.ch223_title, b.ch223_content),
    (224, b.ch224_title, b.ch224_content),
]

for num, title, text in chapters:
    full_text = f"# Chapter {num}: {title}\n\n" + text.strip() + "\n"
    words = len(full_text.split())
    banned = [w for w in b.BANNED_WORDS if w in full_text.lower()]
    print(f"Ch {num:03d}: {words:4d} words | Banned: {banned}")
