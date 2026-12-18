import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

print("Applying Batch 11 (Chapters 101-110) revisions...")

# --- Chapter 101: Riser Steps Onto the Snow ---
# Update Slot 4: Conceptual Resonance to Slot 5
ch101_path = os.path.join(CH_DIR, "chapter_101.md")
with open(ch101_path, "r", encoding="utf-8") as f:
    ch101 = f.read()
ch101 = ch101.replace("*Slot 4: Conceptual Resonance*", "*Slot 5: Conceptual Resonance*")
ch101 = ch101.replace("four chambers", "five chambers")
with open(ch101_path, "w", encoding="utf-8") as f:
    f.write(ch101)
print("  [✓] Chapter 101: Slot 5 Conceptual Resonance updated.")

# --- Chapter 102: Crucible Meets Asgardian Cold ---
# Update Crucible chamber count to five chambers
ch102_path = os.path.join(CH_DIR, "chapter_102.md")
with open(ch102_path, "r", encoding="utf-8") as f:
    ch102 = f.read()
ch102 = ch102.replace("The four chambers of the Crucible", "The five chambers of the Crucible")
ch102 = ch102.replace("four chambers", "five chambers")
with open(ch102_path, "w", encoding="utf-8") as f:
    f.write(ch102)
print("  [✓] Chapter 102: 5 chambers updated.")

# --- Chapter 103: Extracting the Runic Spark ---
# Update Ash Extraction from Slot 3 to Slot 4, third chamber to fourth chamber
ch103_path = os.path.join(CH_DIR, "chapter_103.md")
with open(ch103_path, "r", encoding="utf-8") as f:
    ch103 = f.read()
ch103 = ch103.replace("*Crucible Slot 3: Ash Extraction*", "*Crucible Slot 4: Ash Extraction*")
ch103 = ch103.replace("*Slot 3: Ash Extraction*", "*Slot 4: Ash Extraction*")
ch103 = ch103.replace("third chamber", "fourth chamber")
ch103 = ch103.replace("four chambers", "five chambers")
with open(ch103_path, "w", encoding="utf-8") as f:
    f.write(ch103)
print("  [✓] Chapter 103: Slot 4 Ash Extraction and fourth chamber updated.")

# --- Chapter 105: The Frost-Flame Boundary ---
# Capitalize "Physical harvest efficiency" after colon
ch105_path = os.path.join(CH_DIR, "chapter_105.md")
with open(ch105_path, "r", encoding="utf-8") as f:
    ch105 = f.read()
ch105 = ch105.replace('"physical harvest efficiency', '"Physical harvest efficiency')
ch105 = ch105.replace("four chambers", "five chambers")
with open(ch105_path, "w", encoding="utf-8") as f:
    f.write(ch105)
print("  [✓] Chapter 105: Capitalization fixed, 5 chambers.")

# --- Chapter 106: Xuelan's Tempered Gauntlets ---
# Change Siris's greatsword description from Raynare's ash to volcanic heat of the Nirvana Crucible.
# Note that Odin seals the two surviving Fenrir wolves in Asgardian stasis crystals.
ch106_path = os.path.join(CH_DIR, "chapter_106.md")
with open(ch106_path, "r", encoding="utf-8") as f:
    ch106 = f.read()
ch106 = ch106.replace(
    "The meteoric steel, alloyed with the refined ash of the fallen angel Raynare, cleaved clean through the beast's shoulder joint",
    "The meteoric steel, tempered in the volcanic heat of the Nirvana Crucible, cleaved clean through the beast's shoulder joint"
)
ch106 = ch106.replace(
    "The two wolves looked at Riser's golden-ringed eyes, whimpered softly, and dropped their towering horned heads to the snow in absolute submission.",
    "The two wolves looked at Riser's golden-ringed eyes, whimpered softly, and dropped their towering horned heads to the snow in absolute submission.\n\nFrom the raised stage, Odin raised his staff, muttering a low runic chant that manifested two glowing Asgardian stasis crystals over the cowering beasts. The shimmering amber crystals encased the two surviving wolves in suspended animation, preserving them securely under the Allfather's binding seals."
)
ch106 = ch106.replace("four chambers", "five chambers")
with open(ch106_path, "w", encoding="utf-8") as f:
    f.write(ch106)
print("  [✓] Chapter 106: Siris greatsword and Odin stasis crystals updated.")

# --- Chapter 107: Loki's Retreat Into the Fog ---
# Fix typo: "a impact vortex" -> "an impact vortex"
ch107_path = os.path.join(CH_DIR, "chapter_107.md")
with open(ch107_path, "r", encoding="utf-8") as f:
    ch107 = f.read()
ch107 = ch107.replace("a impact vortex", "an impact vortex")
ch107 = ch107.replace("four chambers", "five chambers")
with open(ch107_path, "w", encoding="utf-8") as f:
    f.write(ch107)
print("  [✓] Chapter 107: Typo 'an impact vortex' fixed.")

# --- Chapter 109: A Pact Across Pantheons ---
# Change Odin walking down corridor: Sleipnir reins -> tossing traveler's hat onto his head
ch109_path = os.path.join(CH_DIR, "chapter_109.md")
with open(ch109_path, "r", encoding="utf-8") as f:
    ch109 = f.read()
ch109 = ch109.replace(
    "turning toward the corridor with Sleipnir's reins in his hand",
    "turning toward the corridor, tossing his traveler's hat onto his head"
)
ch109 = ch109.replace("four chambers", "five chambers")
with open(ch109_path, "w", encoding="utf-8") as f:
    f.write(ch109)
print("  [✓] Chapter 109: Odin prop fixed.")

# --- AUDIT BATCH 11 (Chapters 101-110) ---
print("\nAuditing Chapters 101-110...")
all_pass = True
for num in range(101, 111):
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
    print("\nSUCCESS: Batch 11 (Chapters 101-110) is 100% compliant and verified!")
else:
    print("\nFAILURE: Some chapters in Batch 11 failed verification.")
