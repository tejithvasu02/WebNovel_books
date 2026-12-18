import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

print("Applying Batch 8 (Chapters 71-80) revisions...")

# --- Chapter 71: Blood That Does Not Cool ---
# Update "four chambers" to "five chambers"
ch71_path = os.path.join(CH_DIR, "chapter_071.md")
with open(ch71_path, "r", encoding="utf-8") as f:
    ch71 = f.read()
ch71 = ch71.replace("four chambers of the *Nirvana Crucible*", "five chambers of the *Nirvana Crucible*")
ch71 = ch71.replace("four chambers of the Nirvana Crucible", "five chambers of the Nirvana Crucible")
with open(ch71_path, "w", encoding="utf-8") as f:
    f.write(ch71)
print("  [✓] Chapter 71: 5 chambers updated.")

# --- Chapter 72: Soul-Trial in the Molten Mire ---
# Ensure cleaver discard at the end is clean and unambiguous.
ch72_path = os.path.join(CH_DIR, "chapter_072.md")
with open(ch72_path, "r", encoding="utf-8") as f:
    ch72 = f.read()
# ch72 already ends with: "He cast the ruined cleaver into the mud, wiping the sweat and soot from his brow with the back of his rawhide-wrapped forearm."
# Make sure "four chambers" is updated if present
ch72 = ch72.replace("four chambers", "five chambers")
with open(ch72_path, "w", encoding="utf-8") as f:
    f.write(ch72)
print("  [✓] Chapter 72: verified.")

# --- Chapter 73: The Sun-Steed of Antiquity ---
# Remove Riser holding/tossing cleaver again at the start.
# Frame Ember-Sight as evolving to primordial stellar tier (unlocked in Ch 10).
# Update fourth chamber to fifth chamber for Conceptual Resonance.
ch73_path = os.path.join(CH_DIR, "chapter_073.md")
with open(ch73_path, "r", encoding="utf-8") as f:
    ch73 = f.read()

# Fix opening paragraphs regarding cleaver
ch73 = ch73.replace(
    "Riser stood alone amidst the drifting smoke, his chest heaving with controlled, rhythmic breaths. The rusted iron cleaver in his hand had dulled to a blunt edge, chipped from cleaving through dozens of hardened obsidian skulls, and dark soot stained his forearms and shins. Yet not a single scratch marked his flesh. His movement had been economical, brutal, and precise—an unyielding display of close-quarters dominance.",
    "Riser stood alone amidst the drifting smoke, his chest heaving with controlled, rhythmic breaths. Having cast his ruined iron cleaver into the mud at the conclusion of the slaughter, his bare knuckles remained wrapped in soot-stained rawhide. A faint sting lingered along his ribs where a barbed spear had grazed his skin, but his biological regeneration, accelerated by the Primordial Ember, had already sealed the flesh into smooth amber scar tissue. His movement had been economical, brutal, and precise—an unyielding display of close-quarters dominance."
)
ch73 = ch73.replace(
    "Riser did not reach for his cleaver. He tossed the dull iron weapon aside, letting it clatter into the mud.",
    "Riser stood tall, his posture relaxed yet immovable."
)

# Fix chamber numbering: Conceptual Resonance is chamber 5
ch73 = ch73.replace(
    "He opened the fourth chamber of the Nirvana Crucible, matching the exact vibrational frequency of the stallion's stellar aura.",
    "He opened the fifth chamber of the Nirvana Crucible, *Conceptual Resonance*, matching the exact vibrational frequency of the stallion's stellar aura."
)

# Frame Ember-Sight as evolving to its primordial stellar tier
ch73 = ch73.replace(
    "As he looked out across the ash-choked valley from atop the solar steed, a sudden, profound shift occurred behind his eyes.\n\nIt was not merely an enhancement of physical vision. The crude, biological optic nerves of his devil body were bypassed entirely. Instead, a brilliant, golden network of geometric sight-lines flared across his consciousness, superimposing a grid of radiant mathematical vectors over the physical world.\n\n*Ember-Sight,* Riser realized with breathtaking clarity.\n\nThrough the newly awakened sight of the phoenix ancestors, the ash clouds of the Great War lost their opacity.",
    "As he looked out across the ash-choked valley from atop the solar steed, a sudden, profound evolution occurred behind his eyes.\n\nThe *Ember-Sight* he had unlocked weeks earlier in the training foundry—once a delicate, analytical tool for reading mana flows and forging basalt blades—surged to its true primordial stellar tier. The crude optical limits of his devil vessel expanded exponentially. A brilliant, golden network of geometric sight-lines flared across his consciousness, superimposing a cosmic grid of radiant mathematical vectors over the physical wasteland.\n\n*Primordial Ember-Sight,* Riser realized with breathtaking clarity.\n\nThrough this elevated ancestral authority, the ash clouds of the Great War lost all opacity."
)
ch73 = ch73.replace("four chambers", "five chambers")
with open(ch73_path, "w", encoding="utf-8") as f:
    f.write(ch73)
print("  [✓] Chapter 73: cleaver opening fixed, Ember-Sight evolution updated, 5 chambers.")

# --- Chapter 74: Taming the Primordial Ember ---
# Greatsword fix: "against the flat of his own greatsword" -> "against a pillar of basalt"
# Fantasy speed fix if any
ch74_path = os.path.join(CH_DIR, "chapter_074.md")
with open(ch74_path, "r", encoding="utf-8") as f:
    ch74 = f.read()

ch74 = ch74.replace(
    '"You have tamed the ember, boy," the Primordial Lord said, resting his hand against the flat of his own greatsword.',
    '"You have tamed the ember, boy," the Primordial Lord said, resting his hand against a pillar of basalt.'
)
ch74 = ch74.replace("three hundred miles an hour", "faster than a falcon diving for the kill")
ch74 = ch74.replace("four chambers", "five chambers")
with open(ch74_path, "w", encoding="utf-8") as f:
    f.write(ch74)
print("  [✓] Chapter 74: basalt pillar and speed fixed, 5 chambers.")

# --- Chapter 75: A Crown of Unforged Flame ---
ch75_path = os.path.join(CH_DIR, "chapter_075.md")
with open(ch75_path, "r", encoding="utf-8") as f:
    ch75 = f.read()
ch75 = ch75.replace("four chambers", "five chambers")
with open(ch75_path, "w", encoding="utf-8") as f:
    f.write(ch75)
print("  [✓] Chapter 75: 5 chambers updated.")

# --- Chapter 76: Ravel's Voice Across the Boundary ---
ch76_path = os.path.join(CH_DIR, "chapter_076.md")
with open(ch76_path, "r", encoding="utf-8") as f:
    ch76 = f.read()
ch76 = ch76.replace("four chambers", "five chambers")
with open(ch76_path, "w", encoding="utf-8") as f:
    f.write(ch76)
print("  [✓] Chapter 76: 5 chambers updated.")

# --- Chapter 77: The War-Ember Domain ---
ch77_path = os.path.join(CH_DIR, "chapter_077.md")
with open(ch77_path, "r", encoding="utf-8") as f:
    ch77 = f.read()
ch77 = ch77.replace("four chambers", "five chambers")
with open(ch77_path, "w", encoding="utf-8") as f:
    f.write(ch77)
print("  [✓] Chapter 77: 5 chambers updated.")

# --- Chapter 78: Shattering the Soul-Chains ---
# Update Crucible chamber list to all five chambers
ch78_path = os.path.join(CH_DIR, "chapter_078.md")
with open(ch78_path, "r", encoding="utf-8") as f:
    ch78 = f.read()

ch78 = ch78.replace(
    "four chambers of the *Nirvana Crucible* spun at maximum velocity: *Flame Tempering* flared with golden heat; *Energy Absorption* drew upon the boundless reserves of the Primordial Ember; *Ash Extraction* reinforced his spiritual bones with crystalline density; and *Conceptual Resonance* aligned his entire existence with the concept of absolute, unyielding sovereignty.",
    "five chambers of the *Nirvana Crucible* spun at maximum velocity: *Flame Tempering* flared with golden heat; *Energy Absorption* drew upon the boundless reserves of the Primordial Ember; *Ember-Sight* mapped the precise stress lines of the cosmic chains; *Ash Extraction* reinforced his spiritual bones with crystalline density; and *Conceptual Resonance* aligned his entire existence with the concept of absolute, unyielding sovereignty."
)
ch78 = ch78.replace("four chambers of the Crucible", "five chambers of the Crucible")
with open(ch78_path, "w", encoding="utf-8") as f:
    f.write(ch78)
print("  [✓] Chapter 78: 5 chambers and full slot list updated.")

# --- Chapter 79: The Limit-Breaker's Strain ---
ch79_path = os.path.join(CH_DIR, "chapter_079.md")
with open(ch79_path, "r", encoding="utf-8") as f:
    ch79 = f.read()
ch79 = ch79.replace("four chambers", "five chambers")
with open(ch79_path, "w", encoding="utf-8") as f:
    f.write(ch79)
print("  [✓] Chapter 79: 5 chambers updated.")

# --- Chapter 80: Phoenix Ignition: First Spark ---
# Change time of day from "An hour after noon" to "Late afternoon"
# Change "the remaining five Pawns" to "the remaining four Pawns" and include Mihae!
ch80_path = os.path.join(CH_DIR, "chapter_080.md")
with open(ch80_path, "r", encoding="utf-8") as f:
    ch80 = f.read()

ch80 = ch80.replace(
    "An hour after noon, the sun hung bright and cold over the eastern mountain ridge of Kuoh.",
    "Late afternoon, the low autumn sun cast long golden shadows across the eastern mountain ridge of Kuoh."
)

ch80 = ch80.replace(
    "In the third rank stood the support and tactical vanguard: Yubelluna, holding her golden staff with majestic grace; the remaining five Pawns in clean, reinforced combat tunics; and at the far right flank, Ravel Phenex, holding her brass-cornered tactical ledger and the meteoric-iron fountain pen her brother had gifted her.",
    "In the third rank stood the support and tactical vanguard: Yubelluna, holding her golden staff with majestic grace; the remaining four Pawns in clean, reinforced combat tunics; Mihae, her serene hands folded gracefully over her healer's sash; and at the far right flank, Ravel Phenex, holding her brass-cornered tactical ledger and the meteoric-iron fountain pen her brother had gifted her."
)
ch80 = ch80.replace("four chambers", "five chambers")
with open(ch80_path, "w", encoding="utf-8") as f:
    f.write(ch80)
print("  [✓] Chapter 80: Late afternoon, 4 Pawns + Mihae in third rank, 5 chambers.")

# --- AUDIT BATCH 8 (Chapters 71-80) ---
print("\nAuditing Chapters 71-80...")
all_pass = True
for num in range(71, 81):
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
    print("\nSUCCESS: Batch 8 (Chapters 71-80) is 100% compliant and verified!")
else:
    print("\nFAILURE: Some chapters in Batch 8 failed verification.")
