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

def check_banned(text):
    return [b for b in BANNED_WORDS if re.search(b, text, re.IGNORECASE)]

# --- FIX CH 48 ---
p48 = chapters_dir / "chapter_048.md"
txt48 = p48.read_text(encoding="utf-8")

# 1. line 4
old_48_l4 = 'A Pawn cannot overpower a Rook without a Rook or Queen promotion!'
new_48_l4 = 'A Knight cannot overpower a Rook without a Rook or Queen promotion!'
assert old_48_l4 in txt48, "Ch 48 line 4 not found"
txt48 = txt48.replace(old_48_l4, new_48_l4, 1)

# 2. line 6
old_48_l6 = 'My son did not leave his Pawns as decorative ornaments.'
new_48_l6 = 'My son did not leave his Knights as decorative ornaments.'
assert old_48_l6 in txt48, "Ch 48 line 6 not found"
txt48 = txt48.replace(old_48_l6, new_48_l6, 1)

# 3. line 55
old_48_l55 = '"The Pawn used standard dwarven defensive leverage.'
new_48_l55 = '"The Knight used standard dwarven defensive leverage.'
assert old_48_l55 in txt48, "Ch 48 line 55 not found"
txt48 = txt48.replace(old_48_l55, new_48_l55, 1)

p48.write_text(txt48, encoding="utf-8")
print(f"Ch 48 fixed: {len(txt48.split())} words, banned: {check_banned(txt48)}")

# --- FIX CH 126 ---
p126 = chapters_dir / "chapter_126.md"
txt126 = p126.read_text(encoding="utf-8")
old_126 = "vibrating with the silent authority of four integrated Crucible slots."
new_126 = "vibrating with the silent authority of five integrated Crucible slots."
assert old_126 in txt126, "Ch 126 target not found"
txt126 = txt126.replace(old_126, new_126, 1)
p126.write_text(txt126, encoding="utf-8")
print(f"Ch 126 fixed: {len(txt126.split())} words, banned: {check_banned(txt126)}")

# --- FIX CH 129 ---
p129 = chapters_dir / "chapter_129.md"
txt129 = p129.read_text(encoding="utf-8")
old_129 = 'throwing his entire soul into the sixth movement, angling the iron tip directly toward Riser\'s collarbone.'
new_129 = 'throwing his entire soul into the broken-axis follow-through, angling the iron tip directly toward Riser\'s collarbone.'
assert old_129 in txt129, "Ch 129 target not found"
txt129 = txt129.replace(old_129, new_129, 1)
p129.write_text(txt129, encoding="utf-8")
print(f"Ch 129 fixed: {len(txt129.split())} words, banned: {check_banned(txt129)}")

# --- FIX CH 137 ---
p137 = chapters_dir / "chapter_137.md"
txt137 = p137.read_text(encoding="utf-8")
old_137_block = """She wiped the blade with a soft flannel cloth, slid it into its scabbard with a crisp click, and walked out into the courtyard to supervise the loading of the supply wagons.
Karlamine rose smoothly to her feet, sheathing her rapier with a crisp, metallic click that echoed across the stone terrace. She looked into Riser's amber eyes with quiet, resolute devotion. "The entire Underworld will be watching in two days, my King. Sixty noble houses, the Four Great Satans, and every ambitious young devil in the realm. But none of them have bled in the caldera. None of them carry the discipline of the forge. When House Phenex steps onto the arena sand, we will remind them why the Phoenix is immortal."

Riser rested a hand upon her armored shoulder, his grip firm and approving. "Well spoken, Karlamine. Tomorrow, we return to the capital as conquerors." """

new_137_block = """Karlamine lowered her blade, wiped the steel with a soft flannel cloth, and slid it into its scabbard with a crisp, metallic click that echoed through the quiet armory. She looked into Riser's amber eyes with quiet, resolute devotion. "The entire Underworld will be watching in two days, my King. Sixty noble houses, the Four Great Satans, and every ambitious young devil in the realm. But none of them have bled in the caldera. None of them carry the discipline of the forge. When House Phenex steps onto the arena sand, we will remind them why the Phoenix is immortal."

Riser rested a hand upon her armored shoulder, his grip firm and approving. "Well spoken, Karlamine. Tomorrow, we return to the capital as conquerors."

With a final, disciplined salute, she turned on her heel and strode out toward the courtyard to supervise the loading of the heavy supply wagons."""

# Normalize newlines if needed
txt137_norm = txt137.replace("\r\n", "\n")
old_137_norm = old_137_block.strip().replace("\r\n", "\n")
new_137_norm = new_137_block.strip().replace("\r\n", "\n")

assert old_137_norm in txt137_norm, "Ch 137 block not found"
txt137_norm = txt137_norm.replace(old_137_norm, new_137_norm, 1)
p137.write_text(txt137_norm, encoding="utf-8")
print(f"Ch 137 fixed: {len(txt137_norm.split())} words, banned: {check_banned(txt137_norm)}")
