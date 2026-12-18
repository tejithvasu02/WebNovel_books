import re

with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters\chapter_048.md", "r", encoding="utf-8") as f:
    t48 = f.read()

print("--- Ch 48 Pawn occurrences ---")
for m in re.finditer(r".{0,40}Pawn.{0,40}", t48, re.IGNORECASE):
    print(m.group(0))

with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters\chapter_058.md", "r", encoding="utf-8") as f:
    t58 = f.read()

print("\n--- Ch 58 ending ---")
print("\n".join(t58.split("\n")[-10:]))
