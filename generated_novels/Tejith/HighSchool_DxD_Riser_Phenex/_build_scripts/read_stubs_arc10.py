import os

ROOT = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
for ch in range(215, 236):
    p = os.path.join(ROOT, f"chapter_{ch:03d}.md")
    print(f"\n=== CH {ch} ===")
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            print(f.read().strip())
