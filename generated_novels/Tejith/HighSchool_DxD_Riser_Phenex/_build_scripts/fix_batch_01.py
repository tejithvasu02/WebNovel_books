import os
import re

base_dir = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"

banned_words = [
    r"\bmassive\b", r"\bcolossal\b", r"\bkinetic\b", r"\bconcussive\b",
    r"\bpneumatic\b", r"\bhydraulic\b", r"\btitanic\b", r"\bsuffocating\b",
    r"\bfathomless\b", r"\babyss\b", r"\bincandescent\b", r"\bvulcanized\b",
    r"\bpalpable\b", r"\btapestry\b", r"\bsymphony\b", r"\btestament\b",
    r"\bkaleidoscope\b", r"\bundeniable\b", r"\bunspoken\b", r"\bunbidden\b",
    r"\bsupersonic\b", r"\bthermonuclear\b", r"\bmicroscopic\b", r"\bmonomolecular\b",
    r"shiver down", r"breath (?:he|she|they) didn't know", r"copper-smelling",
    r"scent of ozone", r"primal terror", r"stark reminder", r"in that moment",
    r"silence was deafening", r"little did (?:he|she|they) know", r"dance of shadows"
]

print("Applying Part 1 fixes to Chapters 1-10...")

# 1. Chapter 2: Fix ledger & Vulcanus overlap
p2 = os.path.join(base_dir, "chapter_002.md")
with open(p2, "r", encoding="utf-8") as f:
    c2 = f.read()

target2 = 'He pushed the ledger back to her side of the table. "Order a batch from the clan\'s private master smith this afternoon. High-density basalt alloy, forty percent volcanic slag core, reinforced with fire-resistant binding enchantments. It won\'t look as shiny in the catalogs, but it won\'t snap when she hits something harder than an ornamental shield."'
replace2 = 'He pushed the ledger back to her side of the table. "Make a note of the wear patterns on Karlamine\'s rapiers and Siris\'s blades. We will speak with Master Vulcanus about reformulating their alloys once we have evaluated the entire peerage\'s physical output in the amphitheater. For now, pull the tournament catalog blades from her rack. I want to see how she moves when she isn\'t worried about scratching expensive silver."'

if target2 in c2:
    c2 = c2.replace(target2, replace2)
    with open(p2, "w", encoding="utf-8") as f:
        f.write(c2)
    print("  [✓] Chapter 2 patched: saved basalt blueprint and Vulcanus discussion for Ch 6.")
else:
    print("  [!] Chapter 2 target string not found directly.")

# 2. Chapter 3: Fix Ember-Sight unlock timing
p3 = os.path.join(base_dir, "chapter_003.md")
with open(p3, "r", encoding="utf-8") as f:
    c3 = f.read()

target3 = "*Flow perception. The first stirrings of Ember-Sight.*"
replace3 = "*Flow perception. An unstable, flickering heat-sense—unformed, raw, and waiting to be stabilized once the hearth itself is fully tempered.*"

if target3 in c3:
    c3 = c3.replace(target3, replace3)
    with open(p3, "w", encoding="utf-8") as f:
        f.write(c3)
    print("  [✓] Chapter 3 patched: framed Ember-Sight as unstable precursor, unlocking in Ch 10.")
else:
    print("  [!] Chapter 3 target string not found directly.")

# 3. Chapter 9: Closing quotation mark
p9 = os.path.join(base_dir, "chapter_009.md")
with open(p9, "r", encoding="utf-8") as f:
    c9 = f.read()

if c9.strip().endswith('"As you command, my King.'):
    c9 = c9.strip() + '"\n'
    with open(p9, "w", encoding="utf-8") as f:
        f.write(c9)
    print("  [✓] Chapter 9 patched: added missing closing quotation mark.")

# 4. Chapter 10: Grayfia aura removal, cut meta-line, closing quote
p10 = os.path.join(base_dir, "chapter_010.md")
with open(p10, "r", encoding="utf-8") as f:
    c10 = f.read()

c10 = c10.replace("*Grayfia Lucifuge.*", "*Lady Phenex.*")
c10 = c10.replace(
    "Riser narrowed his eyes, observing the distant silver light. Even in repose, the Strongest Queen's aura was immaculate, a freezing veil of absolute control that hovered over the guest pavilion like an unmoving glacier.",
    "Riser narrowed his eyes, observing the distant solar radiance resting within the matriarch's private solarium. Even in quiet repose, his mother's aura was immaculate, a steady, ancient flame that had anchored the southern territories for centuries."
)
c10 = c10.replace(
    "Three slots unlocked. The foundation of Arc 1 was nearly complete. All that remained in the Underworld was the formal submission of the duel terms to the Gremory household before departing for the human world.",
    "Three slots unlocked. The initial foundation of the Nirvana Crucible was now fully tempered. All that remained in the Underworld was the formal submission of the duel terms to the Gremory household before departing for the human world."
)
if c10.strip().endswith('react to a Phenex who knows how to play the game.'):
    c10 = c10.strip() + '"\n'

with open(p10, "w", encoding="utf-8") as f:
    f.write(c10)
print("  [✓] Chapter 10 patched: removed Grayfia sleeping aura, removed meta-text, fixed quote.")

# Audit Chapters 1-10
print("\nAuditing Chapters 1-10...")
all_pass = True
for ch_num in range(1, 11):
    p = os.path.join(base_dir, f"chapter_{ch_num:03d}.md")
    with open(p, "r", encoding="utf-8") as f:
        text = f.read()
        
    words = len(re.findall(r"\b\w+\b", text))
    found_banned = []
    for b in banned_words:
        m = re.findall(b, text, flags=re.IGNORECASE)
        if m:
            found_banned.extend(m)
            
    status = "PASS" if words >= 1000 and not found_banned else "FAIL"
    if status == "FAIL":
        all_pass = False
    print(f"  Chapter {ch_num:03d}: {words:,} words | Banned: {found_banned} | Status: {status}")

if all_pass:
    print("\nSUCCESS: Batch 1 (Chapters 1-10) is 100% compliant and verified!")
else:
    print("\nWARNING: Some chapters failed audit in Batch 1.")
