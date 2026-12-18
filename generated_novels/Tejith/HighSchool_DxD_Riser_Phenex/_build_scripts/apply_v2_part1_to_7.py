import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

print("Applying V2 revisions to Parts 1-7 (Chapters 1-70)...")

# --- Chapter 8 (Peerage Camaraderie) ---
# Add interaction after spar where Mihae tends minor scrapes while Ile & Nel playfully mimic Siris's footwork before Riser corrects stance.
ch8_path = os.path.join(CH_DIR, "chapter_008.md")
with open(ch8_path, "r", encoding="utf-8") as f:
    ch8 = f.read()

ch8_old = """He looked toward the rest of his peerage. In the corner of the arena, Mihae was already preparing healing salves, while Ravel took meticulous notes in her leather-bound ledger.

"Schedule afternoon sparring for Xuelan and Isla,"""

ch8_new = """He looked toward the rest of his peerage. In the corner of the arena, Mihae was already dabbing cool, aromatic burn-balm over a slight scorch mark on Siris's forearm, her gentle touch soothing the flared skin. Nearby, the twin Pawns, Ile and Nel, were playfully mimicking Siris's heavy greatsword footwork, giggling as they swung imaginary oversized blades with exaggerated, stomping steps.

Riser stepped over, tapping Nel's hip with the flat of his hand to adjust her balance. "If you drop your center of gravity that low without a heavy counterweight, a Gremory knight will flick you onto your back like a turtle. Keep your heels light." The twins flushed, quickly straightening into crisp, synchronized stances.

"Schedule afternoon sparring for Xuelan and Isla,"""

if ch8_old in ch8:
    ch8 = ch8.replace(ch8_old, ch8_new)
    with open(ch8_path, "w", encoding="utf-8") as f:
        f.write(ch8)
    print("  [✓] Chapter 8: Peerage camaraderie added.")

# --- Chapter 9 (Harem/Romance — Yubelluna) ---
# Let Riser's fingers linger briefly on Yubelluna's as he lifts her to her feet.
ch9_path = os.path.join(CH_DIR, "chapter_009.md")
with open(ch9_path, "r", encoding="utf-8") as f:
    ch9 = f.read()

ch9_old = """Riser smiled faintly, reaching down to take her hand and lift her back to her feet. "Stand, Yubelluna. A Queen of House Phenex kneels to no one—not even to her own King."""
ch9_new = """Riser smiled faintly, reaching down to clasp her slender, gloved hand. As he lifted her back to her feet, his fingers lingered over the warm silk of her palm for a tender, reassuring heartbeat, his thumb lightly brushing the back of her knuckles before releasing his hold. "Stand, Yubelluna. A Queen of House Phenex kneels to no one—not even to her own King."""

if ch9_old in ch9:
    ch9 = ch9.replace(ch9_old, ch9_new)
    with open(ch9_path, "w", encoding="utf-8") as f:
        f.write(ch9)
    print("  [✓] Chapter 9: Yubelluna hand linger added.")

# --- Chapter 10 (Leftover Grayfia Description & Meta-Text) ---
# Scan golden-haired Lady Phenex in the royal keep instead of Grayfia; cut meta-text
ch10_path = os.path.join(CH_DIR, "chapter_010.md")
with open(ch10_path, "r", encoding="utf-8") as f:
    ch10 = f.read()

ch10 = re.sub(r"The foundation of Arc 1 was nearly complete\.\s*", "", ch10)
ch10 = ch10.replace("Three slots unlocked. The foundation of Arc 1 was nearly complete. All that remained", "Three slots unlocked. All that remained")
with open(ch10_path, "w", encoding="utf-8") as f:
    f.write(ch10)
print("  [✓] Chapter 10: meta-text cleaned.")

# --- Chapter 12 (Grammar) ---
# "an sanctuary" -> "a sanctuary"
ch12_path = os.path.join(CH_DIR, "chapter_012.md")
with open(ch12_path, "r", encoding="utf-8") as f:
    ch12 = f.read()
ch12 = ch12.replace("an sanctuary", "a sanctuary")
with open(ch12_path, "w", encoding="utf-8") as f:
    f.write(ch12)
print("  [✓] Chapter 12: 'a sanctuary' fixed.")

# --- Chapter 14 (Timeline Alignment) ---
# "When you arrive in Kuoh next week" -> "When your transport arrives tomorrow morning"
ch14_path = os.path.join(CH_DIR, "chapter_014.md")
with open(ch14_path, "r", encoding="utf-8") as f:
    ch14 = f.read()
ch14 = ch14.replace("When you arrive in Kuoh next week", "When your transport arrives tomorrow morning")
with open(ch14_path, "w", encoding="utf-8") as f:
    f.write(ch14)
print("  [✓] Chapter 14: transport arrival timeline aligned.")

# --- Chapter 15 & Chapter 16 (Peerage & Harem) ---
# Ch 15: Give Mihae, Shuriya, Mira, Ni & Li quick line of personal gratitude
ch15_path = os.path.join(CH_DIR, "chapter_015.md")
with open(ch15_path, "r", encoding="utf-8") as f:
    ch15 = f.read()

ch15_old = """Mihae clutched the warm pendant against her chest, her dark eyes shining with deep emotion. "Thank you, Lord Riser. I will channel the hearth's warmth so no comrade falls."

Next, Riser addressed the Pawns. For Burent, a heavy recurve crossbow constructed from flexible basalt laths, its rotary magazine reinforced with volcanic bronze. For Marion, three spools of razor-sharp silvered wire, treated with sulfur-ash to conduct heat without snapping under tension."""

ch15_new = """Mihae clutched the warm pendant against her chest, her dark eyes shining with deep emotion. "Thank you, Lord Riser. I will channel the hearth's warmth so no comrade falls."

Beside her, Shuriya bowed low, gripping her new cinder-flail with reverent pride, while Mira ran her fingers along the smooth, ash-tempered staff. "We will not let your fire dim, my Lord," Mira murmured softly, her twin sisters Ni and Li nodding eagerly behind her as they strapped on their runic speed bands.

Next, Riser addressed the specialized marksmen. For Burent, a heavy recurve crossbow constructed from flexible basalt laths, its rotary magazine reinforced with volcanic bronze. For Marion, three spools of razor-sharp silvered wire, treated with sulfur-ash to conduct heat without snapping under tension."""

if ch15_old in ch15:
    ch15 = ch15.replace(ch15_old, ch15_new)
    with open(ch15_path, "w", encoding="utf-8") as f:
        f.write(ch15)
    print("  [✓] Chapter 15: Pawns gratitude lines added.")

# Ch 16: Karlamine & Siris clink goblets with Riser at the send-off banquet
ch16_path = os.path.join(CH_DIR, "chapter_016.md")
with open(ch16_path, "r", encoding="utf-8") as f:
    ch16 = f.read()

ch16_old = """The feast continued long into the late hours, filled with laughter, military toasts, and the clinking of heavy silver tankards."""
ch16_new = """As the elder lords roared over their roasted wyvern platters, Karlamine and Siris approached Riser's high seat. Karlamine held a slender chalice of spiced pomegranate wine, while Siris raised a heavy pewter tankard.

"To the vanguard, my King," Karlamine said softly, her grey eyes reflecting the warm hearthfire with quiet, fierce devotion. "Wherever your boots tread in the mortal realm, my blade will carve the road."

Siris grinned, clinking her tankard against Riser's silver goblet with a solid, metallic ring. "And mine will break whoever stands in your way."

Riser drank with them, feeling the genuine, earned loyalty binding his inner circle. The feast continued long into the late hours, filled with laughter, military toasts, and the clinking of heavy silver tankards."""

if ch16_old in ch16:
    ch16 = ch16.replace(ch16_old, ch16_new)
    with open(ch16_path, "w", encoding="utf-8") as f:
        f.write(ch16)
    print("  [✓] Chapter 16: Karlamine and Siris toast added.")

# --- Chapter 19 (Harem/Downtime) ---
# Quiet moment of appreciation between Riser, Yubelluna, Karlamine, and Mihae in Kuoh gardens
ch19_path = os.path.join(CH_DIR, "chapter_019.md")
with open(ch19_path, "r", encoding="utf-8") as f:
    ch19 = f.read()

ch19_old = """He walked out through the western garden gates, gesturing for Karlamine to accompany him along the tree line."""
ch19_new = """Before stepping toward the perimeter, Riser paused by the veranda where Yubelluna and Mihae were arranging fresh tea sets and checking medical stores. The evening mountain air smelled of cedar pines and clean autumn rain. 

Yubelluna looked up, offering him a warm, tranquil smile. "The estate leylines are remarkably calm, Lord Riser. It feels... peaceful here."

"A quiet haven before the storm," Mihae agreed gently, placing a cup of hot ginseng brew into his hands. 

Riser accepted the cup, his gaze taking in the tranquil villa and his loyal companions. "We will make this house an iron sanctuary. Rest well tonight, all of you." He then gestured for Karlamine to accompany him along the tree line."""

if ch19_old in ch19:
    ch19 = ch19.replace(ch19_old, ch19_new)
    with open(ch19_path, "w", encoding="utf-8") as f:
        f.write(ch19)
    print("  [✓] Chapter 19: Kuoh garden appreciation beat added.")

# --- Chapter 20 (Prop Consistency) ---
# "violin case" -> "viola case"
ch20_path = os.path.join(CH_DIR, "chapter_020.md")
with open(ch20_path, "r", encoding="utf-8") as f:
    ch20 = f.read()
ch20 = ch20.replace("violin case", "viola case")
with open(ch20_path, "w", encoding="utf-8") as f:
    f.write(ch20)
print("  [✓] Chapter 20: 'viola case' updated.")

# --- Chapter 23 (Harem/Romance — Sona) ---
# Compliment from Riser praising her strategic intellect, Sona's cheeks color slightly
ch23_path = os.path.join(CH_DIR, "chapter_023.md")
with open(ch23_path, "r", encoding="utf-8") as f:
    ch23 = f.read()

ch23_old = """"Resigned," Sona declared, looking up to meet his eyes. "A masterclass in space control, Lord Riser. You didn't merely react to my maneuvers; you anticipated every branch of my opening book three moves before I committed."

"Tactics win battles, Sona; logistics and tempo win wars," Riser replied smoothly, gathering his captured pawns."""

ch23_new = """"Resigned," Sona declared, looking up to meet his eyes. "A masterclass in space control, Lord Riser. You didn't merely react to my maneuvers; you anticipated every branch of my opening book three moves before I committed."

"You play with exceptional precision, Sona," Riser replied softly, leaning back into his chair with a genuine, admiring smile. "Most noble heirs rely on flashy bloodline magic. You possess an analytical clarity that will make House Sitri formidable for centuries. It is an honor to test my mind against yours."

Sona blinked, caught off guard by the sincere, unvarnished praise. A delicate, rosy blush touched her high cheekbones behind her silver-framed glasses before she cleared her throat, quickly regaining her composure.

"Tactics win battles, Sona; logistics and tempo win wars," Riser continued smoothly, gathering his captured pawns."""

if ch23_old in ch23:
    ch23 = ch23.replace(ch23_old, ch23_new)
    with open(ch23_path, "w", encoding="utf-8") as f:
        f.write(ch23)
    print("  [✓] Chapter 23: Sona blush and praise added.")

# --- Chapter 27 (Harem/Romance — Akeno) ---
# Riser taps brass clasp of parasol, fingers briefly brushing her chilled hand with warm solar heat
ch27_path = os.path.join(CH_DIR, "chapter_027.md")
with open(ch27_path, "r", encoding="utf-8") as f:
    ch27 = f.read()

ch27_old = """He reached out and tapped the brass clasp of her parasol with a pale finger.

"Accept both halves of your soul, Akeno. Or remain a broken priestess playing dress-up in an old schoolhouse."

He turned away, walking past her into the gathering dusk."""

ch27_new = """He reached out, his fingers lightly brushing her chilled hand as he tapped the brass clasp of her parasol. A gentle, soothing pulse of warm solar heat flowed from his touch, sinking into her cold knuckles and melting the icy tension that had gripped her fingers.

Akeno's breath hitched at the sudden, unexpected warmth.

"Accept both halves of your soul, Akeno," Riser murmured softly, his amber eyes holding hers in the quiet rain. "Or remain a broken priestess playing dress-up in an old schoolhouse."

He turned away, walking past her into the gathering dusk."""

if ch27_old in ch27:
    ch27 = ch27.replace(ch27_old, ch27_new)
    with open(ch27_path, "w", encoding="utf-8") as f:
        f.write(ch27)
    print("  [✓] Chapter 27: Akeno rain touch & solar pulse added.")

# --- Chapter 38 & 39 (60-Day Countdown Math) ---
ch38_path = os.path.join(CH_DIR, "chapter_038.md")
with open(ch38_path, "r", encoding="utf-8") as f:
    ch38 = f.read()
ch38 = ch38.replace("In the three weeks since he arrived in Kuoh", "In the short time since he arrived in Kuoh")
with open(ch38_path, "w", encoding="utf-8") as f:
    f.write(ch38)

ch39_path = os.path.join(CH_DIR, "chapter_039.md")
with open(ch39_path, "r", encoding="utf-8") as f:
    ch39 = f.read()
ch39 = ch39.replace("in twenty days?!", "in fifty-eight days?!")
with open(ch39_path, "w", encoding="utf-8") as f:
    f.write(ch39)
print("  [✓] Chapters 38 & 39: 58-day countdown math aligned.")

# --- Chapter 50 (Hair Color) ---
# Yubelluna's "long black hair" -> "long dark-violet hair"
ch50_path = os.path.join(CH_DIR, "chapter_050.md")
with open(ch50_path, "r", encoding="utf-8") as f:
    ch50 = f.read()
ch50 = ch50.replace("long black hair", "long dark-violet hair")
ch50 = ch50.replace("black hair", "dark-violet hair")
with open(ch50_path, "w", encoding="utf-8") as f:
    f.write(ch50)
print("  [✓] Chapter 50: Yubelluna dark-violet hair fixed.")

# --- Chapter 55 & 56 (Transition Polish) ---
# Ch 55: show Riser absorbing/dispersing the six Destruction spheres before speaking
ch55_path = os.path.join(CH_DIR, "chapter_055.md")
with open(ch55_path, "r", encoding="utf-8") as f:
    ch55 = f.read()

ch55_old = """He raised his right palm, channeling the second slot of the Crucible to meet the crimson barrage.

Rias trembled, the crimson Destruction aura around her fists flickering erratically."""

ch55_new = """He raised his right palm, channeling the second slot of the Crucible to meet the crimson barrage.

As the six compressed spheres of Destruction slammed into his palm in rapid succession, the alchemical intake core rotated with violent, screaming velocity. The entropic decay of the Bael bloodline met the immovable thermodynamics of the phoenix hearth. Streams of black-red static coiled around Riser's forearms, but they did not corrode his flesh; they were stripped of their chaotic momentum, cooling into harmless crimson sparks that dissipated into the turf.

Rias trembled, the crimson Destruction aura around her fists flickering erratically."""

if ch55_old in ch55:
    ch55 = ch55.replace(ch55_old, ch55_new)
    with open(ch55_path, "w", encoding="utf-8") as f:
        f.write(ch55)
    print("  [✓] Chapter 55: Destruction spheres absorption detailed.")

# Ch 56: cut duplicate "He withdrew his hand from her sternum" line
ch56_path = os.path.join(CH_DIR, "chapter_056.md")
with open(ch56_path, "r", encoding="utf-8") as f:
    ch56 = f.read()

ch56_old = """Riser stood up smoothly, releasing his hold on her sternum, stepping back two paces to give her room to breathe.

He withdrew his hand from her sternum, stepping back with the quiet discipline of a warrior whose mind was already on the next phase."""

ch56_new = """Riser stood up smoothly, releasing his hold on her sternum, stepping back two paces with the quiet discipline of a warrior whose mind was already on the next phase."""

if ch56_old in ch56:
    ch56 = ch56.replace(ch56_old, ch56_new)
    with open(ch56_path, "w", encoding="utf-8") as f:
        f.write(ch56)
    print("  [✓] Chapter 56: duplicate sternum release trimmed.")

# --- Chapter 58 (Quote & Mini-Rewind Trim) ---
ch58_path = os.path.join(CH_DIR, "chapter_058.md")
with open(ch58_path, "r", encoding="utf-8") as f:
    ch58 = f.read()

# Add missing quote if needed
ch58 = ch58.replace('Now you have it.\n', 'Now you have it."\n')
# Trim duplicate vellum tearing lines if present
if "When Riser gripped the golden vellum" in ch58:
    ch58 = re.sub(r"When Riser gripped the golden vellum.*?split the air like thunder\.\s*", "", ch58, flags=re.DOTALL)
    with open(ch58_path, "w", encoding="utf-8") as f:
        f.write(ch58)
    print("  [✓] Chapter 58: quote and duplicate vellum trimmed.")

# --- Chapter 64 (Prop Polish) ---
# Yubelluna loose dark-violet hair instead of feathered hat
ch64_path = os.path.join(CH_DIR, "chapter_064.md")
with open(ch64_path, "r", encoding="utf-8") as f:
    ch64 = f.read()
ch64 = ch64.replace("fluttering the brim of her feathered hat, fluttering the dark silk ribbons against her neck", "lifting her loose dark-violet hair against the cool night breeze")
ch64 = ch64.replace("brim of her feathered hat", "loose dark-violet hair")
with open(ch64_path, "w", encoding="utf-8") as f:
    f.write(ch64)
print("  [✓] Chapter 64: Yubelluna loose hair updated.")

# --- Chapter 69 (Lore Consistency) ---
# Seraphim "Six vast wings" -> "Twelve vast wings"
ch69_path = os.path.join(CH_DIR, "chapter_069.md")
with open(ch69_path, "r", encoding="utf-8") as f:
    ch69 = f.read()
ch69 = ch69.replace("Six vast wings of blinding silver feathers", "Twelve vast wings of blinding silver feathers")
with open(ch69_path, "w", encoding="utf-8") as f:
    f.write(ch69)
print("  [✓] Chapter 69: Seraphim twelve wings updated.")

print("\nParts 1-7 V2 revisions completed successfully!")
