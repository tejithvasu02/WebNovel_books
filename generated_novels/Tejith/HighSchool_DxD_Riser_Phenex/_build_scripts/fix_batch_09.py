import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

print("Applying Batch 9 (Chapters 81-90) revisions...")

# --- Chapter 82: The Anvil of the Vanguard ---
# Rename title from "Karlamine's Vigil by the Bed" to "The Anvil of the Vanguard"
ch82_path = os.path.join(CH_DIR, "chapter_082.md")
with open(ch82_path, "r", encoding="utf-8") as f:
    ch82 = f.read()
ch82 = ch82.replace("# Chapter 82: Karlamine's Vigil by the Bed", "# Chapter 82: The Anvil of the Vanguard")
with open(ch82_path, "w", encoding="utf-8") as f:
    f.write(ch82)
print("  [✓] Chapter 82 retitled to 'The Anvil of the Vanguard'.")

# --- Chapter 84: The Anvil of Ancient Kings ---
# Add brief summit foreshadowing alongside Kokabiel's preparations
ch84_path = os.path.join(CH_DIR, "chapter_084.md")
with open(ch84_path, "r", encoding="utf-8") as f:
    ch84 = f.read()
ch84 = ch84.replace(
    'Ravel adjusted her spectacles, her brass-cornered ledger open upon the small folding table.',
    'Ravel adjusted her spectacles, her brass-cornered ledger open upon the small folding table. "Sirzechs Lucifer and Governor Azazel have already initiated preliminary diplomatic exchanges for the upcoming Three Factions peace summit right here in Kuoh," she briefed him quietly. "Kokabiel knows that a signed treaty will extinguish his dream of reigniting the Great War. Staging an atrocity in Kuoh before the leaders assemble is his only remaining move."'
)
ch84 = ch84.replace("four chambers", "five chambers")
with open(ch84_path, "w", encoding="utf-8") as f:
    f.write(ch84)
print("  [✓] Chapter 84: Summit foreshadowing added, 5 chambers.")

# --- Chapter 85: Satan-Class Pressure Awoken ---
# Update Crucible to five chambers
# Fix Rias's eye color from violet to blue-green
ch85_path = os.path.join(CH_DIR, "chapter_085.md")
with open(ch85_path, "r", encoding="utf-8") as f:
    ch85 = f.read()

ch85 = ch85.replace(
    'The four chambers harmonized into a single, seamless vortex: *Flame Tempering* supplied unyielding combustion; *Energy Absorption* channeled caloric momentum; *Ash Extraction* reinforced his physical marrow; and *Conceptual Resonance* projected his sovereign authority outward into the world.',
    'The five chambers harmonized into a single, seamless vortex: *Flame Tempering* supplied unyielding combustion; *Energy Absorption* channeled caloric momentum; *Ember-Sight* aligned the resonance vectors; *Ash Extraction* reinforced his physical marrow; and *Conceptual Resonance* projected his sovereign authority outward into the world.'
)
ch85 = ch85.replace(
    '"Akeno!" Rias gasped, her violet eyes wide with profound shock.',
    '"Akeno!" Rias gasped, her blue-green eyes wide with profound shock.'
)
ch85 = ch85.replace("four chambers", "five chambers")
with open(ch85_path, "w", encoding="utf-8") as f:
    f.write(ch85)
print("  [✓] Chapter 85: 5 chambers updated, Rias blue-green eyes fixed.")

# --- Chapter 87: Planting the Iron Seeds ---
# Retitle to "# Chapter 87: Planting the Iron Seeds"
# Cut opening line claiming he just left the foundry
ch87_path = os.path.join(CH_DIR, "chapter_087.md")
with open(ch87_path, "r", encoding="utf-8") as f:
    ch87 = f.read()

ch87 = ch87.replace("# Chapter 87: Return to the Living World", "# Chapter 87: Planting the Iron Seeds")
ch87 = ch87.replace(
    "The autumn air of the mortal world was crisp, clean, and carrying the faint, pleasant scent of salt spray from the distant ocean and woodsmoke from mortal chimneys. After the dense sulfur of the Great War's memory-matrix and the intense heat of the subterranean foundry, the cool morning breeze felt remarkably tranquil against his skin.",
    "The autumn air of the mortal world was crisp, clean, and carrying the faint, pleasant scent of salt spray from the distant ocean and woodsmoke from mortal chimneys. As the six boundary anchors settled into the bedrock of Kuoh, the cool morning breeze felt remarkably tranquil against his skin."
)
ch87 = ch87.replace(
    "The transition from the deep subterranean foundry back to the living world marked a profound psychological shift.",
    "Deploying the six boundary anchors across Kuoh marked a profound psychological shift."
)
ch87 = ch87.replace("four chambers", "five chambers")
with open(ch87_path, "w", encoding="utf-8") as f:
    f.write(ch87)
print("  [✓] Chapter 87: Retitled to 'Planting the Iron Seeds', foundry opening lines adjusted.")

# --- Chapter 88: The Gremory Heiress's Visit ---
# Change "Forty-eight hours ago" to "Less than a week ago"
ch88_path = os.path.join(CH_DIR, "chapter_088.md")
with open(ch88_path, "r", encoding="utf-8") as f:
    ch88 = f.read()

ch88 = ch88.replace(
    'Forty-eight hours ago, you were prepared to unleash the full Power of Destruction against my chest rather than accept an honorable resolution.',
    'Less than a week ago, you were prepared to unleash the full Power of Destruction against my chest rather than accept an honorable resolution.'
)
# Ensure Rias's eye color is consistent
ch88 = ch88.replace("her blue eyes", "her blue-green eyes")
with open(ch88_path, "w", encoding="utf-8") as f:
    f.write(ch88)
print("  [✓] Chapter 88: 'Less than a week ago' timeline bridge and eye color fixed.")

# --- Chapter 89: Terms of an Equal ---
# Retitle to "# Chapter 89: Terms of an Equal"
ch89_path = os.path.join(CH_DIR, "chapter_089.md")
with open(ch89_path, "r", encoding="utf-8") as f:
    ch89 = f.read()

ch89 = ch89.replace("# Chapter 89: Akeno's Confession in the Solar", "# Chapter 89: Terms of an Equal")
ch89 = ch89.replace("four chambers", "five chambers")
with open(ch89_path, "w", encoding="utf-8") as f:
    f.write(ch89)
print("  [✓] Chapter 89: Retitled to 'Terms of an Equal', 5 chambers verified.")

# --- AUDIT BATCH 9 (Chapters 81-90) ---
print("\nAuditing Chapters 81-90...")
all_pass = True
for num in range(81, 91):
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
    print("\nSUCCESS: Batch 9 (Chapters 81-90) is 100% compliant and verified!")
else:
    print("\nFAILURE: Some chapters in Batch 9 failed verification.")
