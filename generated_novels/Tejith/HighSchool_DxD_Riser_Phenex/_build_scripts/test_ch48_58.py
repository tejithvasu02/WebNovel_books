import re
from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

# Ch 48
ch48_path = chapters_dir / "chapter_048.md"
text48 = ch48_path.read_text(encoding="utf-8")

# Check matches in 48
print("Ch 48 checks:")
print("1. 'leave his Pawns as decorative ornaments':", "leave his Pawns as decorative ornaments" in text48)
print("2. 'The Pawn used standard dwarven defensive leverage':", "The Pawn used standard dwarven defensive leverage" in text48)
print("3. 'A Pawn cannot overpower a Rook':", "A Pawn cannot overpower a Rook" in text48)

# Check Rooks stepping up in 48
for line in text48.splitlines():
    if "twin Rooks" in line or "Rooks step" in line or "twin Rook" in line or "Xuelan" in line:
        print("Rooks line in 48:", line)

# Ch 58
ch58_path = chapters_dir / "chapter_058.md"
text58 = ch58_path.read_text(encoding="utf-8")
print("\nCh 58 checks:")
print("1. 'walked down the steps of the dais toward the champion's tunnel':", "walked down the steps of the dais toward the champion's tunnel" in text58)
