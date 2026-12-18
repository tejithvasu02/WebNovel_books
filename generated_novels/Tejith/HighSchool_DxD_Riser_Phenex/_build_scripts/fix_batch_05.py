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

print("Applying Part 5 fixes to Chapters 41-50...")

# 1. Chapter 41: Time skip bridge (eight weeks) & closing quote
p41 = os.path.join(base_dir, "chapter_041.md")
with open(p41, "r", encoding="utf-8") as f:
    c41 = f.read()

c41 = c41.replace("Over the past two days,", "Over the past eight weeks,")
if c41.strip().endswith('does not bow to destiny.'):
    c41 = c41.strip() + '"\n'

with open(p41, "w", encoding="utf-8") as f:
    f.write(c41)
print("  [✓] Chapter 41 patched: 8-week bridge established, quote closed.")

# 2. Chapter 42: Grayfia title and barrier fix (House Lucifer)
p42 = os.path.join(base_dir, "chapter_042.md")
with open(p42, "r", encoding="utf-8") as f:
    c42 = f.read()

c42 = c42.replace(
    "the absolute authority of the Underworld Leviathan.",
    "the absolute authority of House Lucifer."
)
c42 = c42.replace(
    "absorbed by the Leviathan field.",
    "absorbed by the Lucifer containment field."
)

with open(p42, "w", encoding="utf-8") as f:
    f.write(c42)
print("  [✓] Chapter 42 patched: Grayfia title and containment field corrected.")

# 3. Chapter 43: Smooth transition between retainers deploying and command post
p43 = os.path.join(base_dir, "chapter_043.md")
with open(p43, "r", encoding="utf-8") as f:
    c43 = f.read()

c43 = c43.replace(
    "They moved out in perfect tactical dispersed order, leaving Riser alone with Ravel beneath the pavilion roof, waiting for the opening bell of the Underworld.\n\nRiser walked down the stone stairs of the athletic pavilion, his boots clicking softly on the artificial gravel.",
    "They moved out in perfect tactical dispersed order toward the outer perimeter. Riser remained beneath the pavilion roof beside Ravel, observing the deployment through the scrying basin."
)
c43 = c43.replace(
    "He turned back toward the pavilion, where Yubelluna had laid out a silver tray with warm spiced tea. The fifteen retainers stood at their designated stations along the defensive perimeter, their eyes fixed on the misty tree line.",
    "Ravel poured two shallow cups of warm spiced tea from the tray beside the map table. Across the artificial campus, the fifteen retainers were already in position at their designated stations, their eyes fixed on the misty tree line as the countdown reached zero."
)

with open(p43, "w", encoding="utf-8") as f:
    f.write(c43)
print("  [✓] Chapter 43 patched: smoothed command post transition.")

# 4. Chapter 45: Replace pre-bell rewind with forward-moving Kiba duel
p45 = os.path.join(base_dir, "chapter_045.md")
with open(p45, "r", encoding="utf-8") as f:
    c45 = f.read()

old_rewind_45 = """Inside the Old Schoolhouse, the final seconds before the bell were suffocated by tense anticipation.

Issei paced the worn floorboards, his sneakers squeaking against the wood. His left arm was wrapped in the red gauntlet of the Welsh Dragon, the green jewel humming with an unstable, throbbing rhythm that matched his frantic pulse.

"Kiba," Issei muttered, wiping cold sweat from his forehead. "You feeling nervous?"

"A swordsman who feels no fear is a fool, Issei," Kiba replied quietly, not looking up from his buckles. "Fear sharpens the senses. But panic dulls the edge. Remember what we practiced on the riverbank. Don't charge in blind."

Rias stood at the head of the conference table, her crimson hair tied back into a high ponytail with a black silk ribbon. Her blue-green eyes were hard, fixed upon the tactical map of the academy grounds spread out before her.

"We have one objective," Rias said, her voice ringing with the pride of House Gremory. "We do not need to eliminate all fifteen of Riser's retainers. In a Rating Game, the match ends the instant the King is retired. Sona's intelligence confirmed that Riser has established his base in the athletic pavilion. We strike hard, we draw out his vanguard, and we open a path straight to the throne."

Akeno stood beside the window, looking out toward the athletic grounds. She remembered the cold, diagnostic truth Riser had spoken under the rain: *When you suppress half your soul out of spite, you don't punish your father. You only disarm yourself.*

"President," Akeno murmured softly. "Be careful. Riser is not the man he was sixty days ago. His fire is different."

"I don't care how different his fire is!" Issei roared, raising his crimson gauntlet. "I'm going to punch him so hard he forgets his own name!"

Then, Grayfia's voice thundered from the heavens, and the three bells of fate tolled across the dimensional replica."""

new_forward_45 = """Across the courtyard lawn, Kiba Yuuto accelerated into a blur of silver speed.

His summoned demon sword sliced through the damp morning mist, his boots barely touching the grass as he circled toward Karlamine's flank. In every previous sparring match against devil nobles, Kiba's speed had overwhelmed his opponents within three exchanges. Devils were accustomed to grand gestures and wide elemental blasts; against a Knight moving at five hundred feet per second, their incantations faltered before the syllables could form.

Karlamine did not attempt to match his speed.

She held the *Solar Edge* rapier in a low, classical fencing guard, her basalt-alloy fuller absorbing the ambient morning light. Her eyes did not follow Kiba's feet; they tracked his hips and the angle of his shoulders.

*Clang!*

The blades met with a high-pitched, ringing crack that echoed off the academy brickwork.

Kiba's silver sword rebounded violently. Instead of biting into her guard or knocking her off balance, the strike felt as though it had collided with an iron anvil anchored to the center of the earth. The Uruz-tempered density of Karlamine's blade absorbed the full force of his thrust, transferring zero vibration to her wrist while sending a numbing shockwave rattling up Kiba's forearms.

"Your form is fast, Gremory Knight," Karlamine said calmly, stepping forward into his guard with a blinding, needle-straight counter-thrust. "But your blade lacks mass."

Kiba was forced to execute a desperate backflip, the tip of Karlamine's rapier parting his school blazer an inch from his collarbone. He landed on the wet grass twenty feet back, breathing heavily, his summoned sword trembling in his grip.

Before he could reset his stance, the ground beneath his boots trembled as Siris and the twin Pawns, Ile and Nel, emerged from the tree line, closing the circle around the western courtyard."""

c45 = c45.replace(old_rewind_45.strip(), new_forward_45.strip())
with open(p45, "w", encoding="utf-8") as f:
    f.write(c45)
print("  [✓] Chapter 45 patched: replaced mid-chapter rewind with continuous Kiba duel.")

# 5. Chapter 47: Siris rank to Knight
p47 = os.path.join(base_dir, "chapter_047.md")
with open(p47, "r", encoding="utf-8") as f:
    c47 = f.read()

c47 = c47.replace('"You\'re a Pawn," Koneko murmured,', '"You\'re a Knight," Koneko murmured,')
c47 = c47.replace('Pawns shouldn\'t have that kind of mass.', 'Knights shouldn\'t have that kind of mass.')
c47 = c47.replace('With a terrifying surge of mutated Pawn authority,', 'With a terrifying surge of heavy Knight authority,')

with open(p47, "w", encoding="utf-8") as f:
    f.write(c47)
print("  [✓] Chapter 47 patched: Siris restored to Knight.")

# 6. Chapter 48: Siris rank and Rook roster fix
p48 = os.path.join(base_dir, "chapter_048.md")
with open(p48, "r", encoding="utf-8") as f:
    c48 = f.read()

c48 = c48.replace(
    '"A Pawn... holding a Rook in a direct physical exchange?" Zeoticus muttered,',
    '"A Knight... overpowering a Rook in a direct physical exchange?" Zeoticus muttered,'
)
c48 = c48.replace(
    'the twin Rooks of House Phenex, clad in identical suits of dark basalt armor and holding heavy heater shields.',
    'the two Rooks of House Phenex, Xuelan with her fire-infused gauntlets and Isla with her basalt buckler.'
)

with open(p48, "w", encoding="utf-8") as f:
    f.write(c48)
print("  [✓] Chapter 48 patched: Zeoticus dialogue and Rook roster (Xuelan & Isla).")

# 7. Chapter 49: Piece count math ("That makes two")
p49 = os.path.join(base_dir, "chapter_049.md")
with open(p49, "r", encoding="utf-8") as f:
    c49 = f.read()

c49 = c49.replace('"That makes three, Karlamine.', '"That makes two, Karlamine.')
with open(p49, "w", encoding="utf-8") as f:
    f.write(c49)
print("  [✓] Chapter 49 patched: casualty math corrected to 'That makes two'.")

# 8. Chapter 50: Akeno backstory (Himejima clan extremists)
p50 = os.path.join(base_dir, "chapter_050.md")
with open(p50, "r", encoding="utf-8") as f:
    c50 = f.read()

old_akeno_50 = "the day rogue fallen angels had stormed her mother's shrine in the mountains, butchering her human mother while her father, Baraqiel, arrived too late to stop the slaughter."
new_akeno_50 = "the day Himejima clan human extremists had stormed her mother's shrine in the mountains, butchering Shuri because she had borne a child with a fallen angel, while her father, Baraqiel, arrived too late to stop the slaughter."

c50 = c50.replace(old_akeno_50, new_akeno_50)
with open(p50, "w", encoding="utf-8") as f:
    f.write(c50)
print("  [✓] Chapter 50 patched: Akeno backstory aligned with canon Himejima clan.")

# Audit Chapters 41-50
print("\nAuditing Chapters 41-50...")
all_pass = True
for ch_num in range(41, 51):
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
    print("\nSUCCESS: Batch 5 (Chapters 41-50) is 100% compliant and verified!")
else:
    print("\nWARNING: Some chapters failed audit in Batch 5.")
