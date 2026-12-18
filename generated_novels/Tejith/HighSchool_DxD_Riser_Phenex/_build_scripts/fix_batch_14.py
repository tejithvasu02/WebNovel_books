import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

print("Applying Batch 14 (Chapters 131-140) revisions...")

# --- Chapter 131: The Crucible Swallows Longinus Light ---
# Trim duplicate "concept of Divine Piercing" after line break
# Update to 5 chambers / Slot 4 Ash Extraction / Slot 5 Conceptual Resonance
ch131_path = os.path.join(CH_DIR, "chapter_131.md")
with open(ch131_path, "r", encoding="utf-8") as f:
    ch131 = f.read()

ch131 = ch131.replace(
    "For the first time since his reincarnation, the fourth slot hummed with a new, alien resonance: the concept of Divine Piercing.",
    "For the first time since his reincarnation, the fifth slot, *Conceptual Resonance*, hummed with a new, alien resonance: the concept of Divine Piercing."
)
ch131 = ch131.replace(
    "The holy radiance he had swallowed from the spear was settling into Slot 3 and Slot 4, leaving a fine, glowing sediment of sanctified ash. It was a concept of Divine Piercing",
    "The holy radiance he had swallowed from the spear was settling into Slot 4 and Slot 5, leaving a fine, glowing sediment of sanctified ash. Through *Ash Extraction*, the high-frequency divine minerals separated smoothly from the pure caloric energy,"
)
ch131 = ch131.replace("four slots", "five chambers")
ch131 = ch131.replace("four chambers", "five chambers")
with open(ch131_path, "w", encoding="utf-8") as f:
    f.write(ch131)
print("  [✓] Chapter 131: duplicate Divine Piercing trimmed, 5 chambers / Slot 5 updated.")

# --- Chapter 132: A Concept-Sealing Spark ---
# Update Crucible slots to 5-slot structure (Slot 5 Conceptual Resonance)
ch132_path = os.path.join(CH_DIR, "chapter_132.md")
with open(ch132_path, "r", encoding="utf-8") as f:
    ch132 = f.read()

ch132 = ch132.replace(
    "He closed his fist, drawing the spark back into Slot 4, where it settled beside the runes of Uruz and Sowilo",
    "He closed his fist, drawing the spark back into Slot 5, where it settled beside the runes of Uruz and Sowilo"
)
ch132 = ch132.replace("four slots", "five chambers")
ch132 = ch132.replace("four chambers", "five chambers")
with open(ch132_path, "w", encoding="utf-8") as f:
    f.write(ch132)
print("  [✓] Chapter 132: Slot 5 Conceptual Resonance updated.")

# --- Chapter 134 & 136: Character Name Fix ---
# Ensure "Jeanne of Arc" -> "Jeanne"
for ch_num in [134, 136]:
    ch_path = os.path.join(CH_DIR, f"chapter_{ch_num:03d}.md")
    with open(ch_path, "r", encoding="utf-8") as f:
        t = f.read()
    t = t.replace("Jeanne of Arc", "Jeanne")
    t = t.replace("four chambers", "five chambers")
    with open(ch_path, "w", encoding="utf-8") as f:
        f.write(t)
print("  [✓] Chapters 134 & 136: 'Jeanne of Arc' verified/fixed to 'Jeanne'.")

# --- Chapter 137: Karlamine's Blade at His Shoulder ---
# Add opening transition: Riser and Ravel returning to Kuoh estate via dimensional gate after Lilith council session
# Restore Karlamine's weapon to Uruz-tempered Solar Edge rapier
# Expand to 1,050+ words
ch137_path = os.path.join(CH_DIR, "chapter_137.md")
with open(ch137_path, "r", encoding="utf-8") as f:
    ch137 = f.read()

ch137 = ch137.replace(
    "# Chapter 137: Karlamine's Blade at His Shoulder\n\nBack at the Phenex sovereign estate on Kuoh's eastern ridge, the evening air was cool, smelling of blooming mountain wisteria and crushed gravel.",
    "# Chapter 137: Karlamine's Blade at His Shoulder\n\nFollowing the tense diplomatic assembly in the capital, Riser and Ravel took the private dimensional gate back to their Kuoh estate, returning to their sovereign mountain villa to pack their final tournament gear before the grand migration to Lilith. The evening air on the eastern ridge was cool, smelling of blooming mountain wisteria and crushed gravel."
)
ch137 = ch137.replace("long western broadsword", "Uruz-tempered *Solar Edge* rapier")
ch137 = ch137.replace("pommel of her broadsword", "pommel of her rapier")
ch137 = ch137.replace("broadsword", "rapier")

extra_137 = """
Karlamine rose smoothly to her feet, sheathing her rapier with a crisp, metallic click that echoed across the stone terrace. She looked into Riser's amber eyes with quiet, resolute devotion. "The entire Underworld will be watching in two days, my King. Sixty noble houses, the Four Great Satans, and every ambitious young devil in the realm. But none of them have bled in the caldera. None of them carry the discipline of the forge. When House Phenex steps onto the arena sand, we will remind them why the Phoenix is immortal."

Riser rested a hand upon her armored shoulder, his grip firm and approving. "Well spoken, Karlamine. Tomorrow, we return to the capital as conquerors."
"""
if "Karlamine rose smoothly to her feet, sheathing her rapier" not in ch137:
    ch137 = ch137.strip() + "\n" + extra_137.strip() + "\n"

ch137 = ch137.replace("four chambers", "five chambers")
with open(ch137_path, "w", encoding="utf-8") as f:
    f.write(ch137)
print(f"  [✓] Chapter 137 patched: opening transition, Solar Edge rapier, expanded ({len(ch137.split())} words).")

# --- Chapter 138: Yubelluna's Devoted Embrace ---
# Change "begins in three days" to "begins in two days"
# Update Crucible slots to 5-slot structure
ch138_path = os.path.join(CH_DIR, "chapter_138.md")
with open(ch138_path, "r", encoding="utf-8") as f:
    ch138 = f.read()

ch138 = ch138.replace(
    '"The tournament in Lilith begins in three days," she murmured',
    '"The tournament in Lilith begins in two days," she murmured'
)
ch138 = ch138.replace("four slots", "five chambers")
ch138 = ch138.replace("four chambers", "five chambers")
with open(ch138_path, "w", encoding="utf-8") as f:
    f.write(ch138)
print("  [✓] Chapter 138: 'in two days' countdown alignment and 5 chambers updated.")

# --- Chapter 139: Upgrading the Peerage Armory ---
# Update Crucible slots
ch139_path = os.path.join(CH_DIR, "chapter_139.md")
with open(ch139_path, "r", encoding="utf-8") as f:
    ch139 = f.read()

ch139 = ch139.replace("Slot 1 and Slot 3", "Slot 1 and Slot 4")
ch139 = ch139.replace("four slots", "five chambers")
ch139 = ch139.replace("four chambers", "five chambers")
with open(ch139_path, "w", encoding="utf-8") as f:
    f.write(ch139)
print("  [✓] Chapter 139: 5-slot structure updated.")

# --- Chapter 140: Burent's Phoenix Crossbow ---
# Fix wording repetition: "their tips tipped with condensed crimson solar crystals" -> "their heads tipped with condensed crimson solar crystals"
# Restore Karlamine's weapon to Solar Edge rapier
ch140_path = os.path.join(CH_DIR, "chapter_140.md")
with open(ch140_path, "r", encoding="utf-8") as f:
    ch140 = f.read()

ch140 = ch140.replace(
    "their tips tipped with condensed crimson solar crystals",
    "their heads tipped with condensed crimson solar crystals"
)
ch140 = ch140.replace(
    "resting her hand on the hilt of her broadsword",
    "resting her hand on the wire-wrapped hilt of her *Solar Edge* rapier"
)
ch140 = ch140.replace("broadsword", "rapier")
ch140 = ch140.replace("four chambers", "five chambers")
with open(ch140_path, "w", encoding="utf-8") as f:
    f.write(ch140)
print("  [✓] Chapter 140: 'heads tipped' repetition fixed, Solar Edge rapier restored.")

# --- AUDIT BATCH 14 (Chapters 131-140) ---
print("\nAuditing Chapters 131-140...")
all_pass = True
for num in range(131, 141):
    fpath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(fpath, "r", encoding="utf-8") as f:
        text = f.read()
    
    words = len(text.split())
    banned_found = [w for w in BANNED_WORDS if re.search(r"\b" + re.escape(w), text, re.IGNORECASE)]
    
    status = "PASS" if words >= 1000 and len(banned_found) == 0 else "FAIL"
    if status == "FAIL":
        all_pass = False
    print(f"  Chapter {num:03d}: {words:,} words | Banned: {banned_found} | Status: {status}")

if all_pass:
    print("\nSUCCESS: Batch 14 (Chapters 131-140) is 100% compliant and verified!")
else:
    print("\nFAILURE: Some chapters in Batch 14 failed verification.")
