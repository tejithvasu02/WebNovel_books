import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"

def fix_file(ch_num, replacements):
    path = os.path.join(CH_DIR, f"chapter_{ch_num:03d}.md")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    
    modified = text
    for old, new in replacements:
        if old in modified:
            modified = modified.replace(old, new, 1)
            print(f"  [OK] Ch {ch_num:03d}: replaced '{old[:35]}...'")
        else:
            print(f"  [WARN] Ch {ch_num:03d}: target not found: '{old[:40]}'")
            
    with open(path, "w", encoding="utf-8") as f:
        f.write(modified)

print("Applying V3 Fixes to Chapters 1–60:")

# Ch 24: violin case -> viola case
fix_file(24, [
    ("violin case", "viola case")
])

# Ch 36: third slot -> fourth slot for Ash Extraction
fix_file(36, [
    ("The third slot, dormant since his reincarnation", "The fourth slot, dormant since his reincarnation"),
    ("third slot of the Crucible", "fourth slot of the Crucible")
])

# Ch 41: two days -> eight weeks
fix_file(41, [
    ("Over the past two days", "Over the past eight weeks")
])

# Ch 44: heavy Pawn -> heavy Knight
fix_file(44, [
    ("heavy Pawn", "heavy Knight")
])

# Ch 46: Phenex Pawn -> Phenex Knight
fix_file(46, [
    ("Phenex Pawn", "Phenex Knight")
])

# Ch 47: Pawns shouldn't have that much mass -> Knights shouldn't have that much mass
fix_file(47, [
    ("Pawns shouldn't have that much mass", "Knights shouldn't have that much mass")
])

# Ch 48: Siris as Pawn -> Knight; name Xuelan & Isla; Zeoticus quote
fix_file(48, [
    ("leave his Pawns to die", "leave his Knights to die"),
    ("unpromoted Pawn", "unpromoted Knight"),
    ("The Pawn used the weight", "The Knight used the weight"),
    ("without multiple promotions!", "without a Rook or Queen promotion!"),
    ("the twin Rooks stepped forward", "the twin Rooks, Xuelan and Isla, stepped forward")
])

# Ch 49: single Phenex Pawn -> single Phenex Knight
fix_file(49, [
    ("single Phenex Pawn", "single Phenex Knight")
])

# Ch 50: black hair -> dark-violet hair
fix_file(50, [
    ("long black hair", "long dark-violet hair")
])

# Ch 51: four to zero -> three to zero
fix_file(51, [
    ("four to zero", "three to zero")
])

# Ch 55: absorption of Destruction spheres
# Let's inspect Ch 55 surrounding text first if needed, or replace:
p55_old = "channeling the second slot of the Crucible to meet the crimson barrage."
p55_new = """channeling the second slot of the Crucible to meet the crimson barrage.

The six spinning spheres of Destruction slammed into Riser's outstretched palm, their conceptual erasure hissing violently against his golden aura. Within his chest, Slot 2 opened its thermodynamic intake. The ravenous crimson mana was drained of its erasing intent, cooled through internal caloric channels, and dissolved into harmless golden sparks that drifted across the grass as Riser walked forward untouched."""
fix_file(55, [(p55_old, p55_new)])

# Ch 56: Trim duplicate sentence
p56_dup = "He withdrew his hand from her sternum, stepping back"
with open(os.path.join(CH_DIR, "chapter_056.md"), "r", encoding="utf-8") as f:
    t56 = f.read()
if t56.count(p56_dup) > 1:
    # Find the second occurrence and remove the duplicate sentence
    first_idx = t56.find(p56_dup)
    second_idx = t56.find(p56_dup, first_idx + len(p56_dup))
    # Let's see the paragraph around second_idx
    print("Ch 56 duplicate found, trimming second occurrence...")
    # remove the line containing the second occurrence
    lines = t56.split("\n")
    dup_count = 0
    new_lines = []
    for l in lines:
        if p56_dup in l:
            dup_count += 1
            if dup_count > 1:
                continue
        new_lines.append(l)
    with open(os.path.join(CH_DIR, "chapter_056.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(new_lines))
    print("  [OK] Ch 056: duplicate trimmed.")

# Ch 58: turn back toward obsidian tray instead of champion's tunnel
fix_file(58, [
    ("walking down toward the champion's tunnel", "turning back toward the obsidian tray upon the central dais"),
    ("walking down toward the champion’s tunnel", "turning back toward the obsidian tray upon the central dais"),
    ("down toward the champion's tunnel", "back toward the obsidian tray"),
    ("down toward the champion’s tunnel", "back toward the obsidian tray")
])

# Ch 59: missing closing quote
fix_file(59, [
    ("She was spared by a King.", 'She was spared by a King."')
])

# Ch 60: Asia -> Mihae
fix_file(60, [
    ("Asia Argento and the Phenex medical staff", "Mihae and the Phenex medical staff")
])

print("\nBatch 1–60 fixes complete!")
