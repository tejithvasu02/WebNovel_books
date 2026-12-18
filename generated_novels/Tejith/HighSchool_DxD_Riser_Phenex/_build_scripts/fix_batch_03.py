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

print("Applying Part 3 fixes to Chapters 21-30...")

# 1. Chapter 28: Callback to dawn reconnaissance
p28 = os.path.join(base_dir, "chapter_028.md")
with open(p28, "r", encoding="utf-8") as f:
    c28 = f.read()

target28 = "leaving behind an empty spiritual husk that rogue supernatural scavengers were eager to occupy."
replace28 = "leaving behind an empty spiritual husk that rogue supernatural scavengers were eager to occupy. This abandoned Shinto shrine was the exact location where Riser had cataloged a faint, jagged fallen-angel signature from his bedroom balcony at dawn on their first morning in Kuoh."

if target28 in c28:
    c28 = c28.replace(target28, replace28)
    with open(p28, "w", encoding="utf-8") as f:
        f.write(c28)
    print("  [✓] Chapter 28 patched: added callback to Ch 20 dawn reconnaissance.")

# 2. Chapter 30: Masquerade consistency
p30 = os.path.join(base_dir, "chapter_030.md")
with open(p30, "r", encoding="utf-8") as f:
    c30 = f.read()

target30 = 'Your mortal civilian is sleeping peacefully by the fence. Call an ambulance to pick him up before he catches pneumonia.'
replace30 = 'Your mortal civilian is sleeping peacefully by the fence. Have your retainers move him near the train station clinic before he catches pneumonia, and let the mortal authorities assume he fainted from a blown electrical transformer.'

if target30 in c30:
    c30 = c30.replace(target30, replace30)
    with open(p30, "w", encoding="utf-8") as f:
        f.write(c30)
    print("  [✓] Chapter 30 patched: updated Masquerade protocol for mortal watchman.")

# Audit Chapters 21-30
print("\nAuditing Chapters 21-30...")
all_pass = True
for ch_num in range(21, 31):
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
    print("\nSUCCESS: Batch 3 (Chapters 21-30) is 100% compliant and verified!")
else:
    print("\nWARNING: Some chapters failed audit in Batch 3.")
