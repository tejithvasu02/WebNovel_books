import os

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
for i in range(65, 93):
    p = os.path.join(CH_DIR, f"chapter_{i:03d}.md")
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            words = len(f.read().split())
        print(f"Chapter {i:03d}: exists, {words} words")
    else:
        print(f"Chapter {i:03d}: does NOT exist")
