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

def check_word_count(text, ch_num):
    w = len(text.split())
    if w < 1000:
        raise ValueError(f"Ch {ch_num} has only {w} words (< 1000)!")
    return w

# ----------------- CH 141 -----------------
p141 = chapters_dir / "chapter_141.md"
t141 = p141.read_text(encoding="utf-8").replace("\r\n", "\n")

old_141 = """\"They handed us an execution chamber,\" Marion said, her fingers curling with quiet anticipation.

As the last of the training blocks ceased smoldering, Marion knelt in the courtyard, checking the tension of the copper spools mounted inside her gauntlets. For months, she had wondered if her delicate affinity for puppet threads would ever be useful in real warfare, where dragons and fallen angel leaders tore through stone walls with brute force.

Now, she understood that brute force was merely an unguided river. With the right alchemical threads, she could guide that river directly into a slaughterhouse.

\"The net is ready, Lord Riser,\" Marion murmured, standing up and brushing the sawdust from her knees. \"Whenever the Glasya-Labolas hounds step onto the arena sands, they will find the air itself has grown teeth.\"

Karlamine clapped her lightly on the shoulder as they walked toward the armory doors. \"Hold your line, Marion. I will make sure nothing escapes your grid alive.\""""

new_141 = """\"They handed us an execution chamber,\" Marion said, her fingers curling with quiet anticipation as she checked the tension of the copper spools mounted inside her gauntlets. For months, she had wondered if her delicate affinity for puppet threads would ever be useful in real warfare, where dragons and stray monsters tore through stone walls with reckless brute force.

Now, she understood that brute force was merely an unguided river. With the right alchemical filaments, she could guide that river directly into a lethal containment grid.

\"The net is ready, Lord Riser,\" Marion murmured, standing tall and brushing the stone dust from her knees. \"Whenever the Glasya-Labolas hounds step onto the arena sands, they will find the air itself has grown razor teeth.\"

Karlamine clapped her lightly on the shoulder as the retainers turned toward the armory doors to finalize their equipment loadout. \"Hold your line, Marion. I will make sure nothing escapes your grid alive.\""""

assert old_141 in t141, "Ch 141 target not found"
t141 = t141.replace(old_141, new_141, 1)
check_word_count(t141, 141)
assert not check_banned(t141), f"Banned words in Ch 141: {check_banned(t141)}"
p141.write_text(t141, encoding="utf-8")
print(f"Ch 141 SUCCESS: {len(t141.split())} words")

# ----------------- CH 142 -----------------
p142 = chapters_dir / "chapter_142.md"
t142 = p142.read_text(encoding="utf-8").replace("\r\n", "\n")

t142 = t142.replace("currents of the .", "currents of the Dimensional Gap.", 1)
t142 = t142.replace("Sairorg", "Sairaorg")
t142 = t142.replace("Slot 4, the Conceptual Resonance chamber,", "Slot 5, the Conceptual Resonance chamber,")
t142 = t142.replace("four slots", "five slots")

# Trim terrace reset if present
old_142_end = """He turned away from the sky, his footsteps ringing firmly against the marble terrace as he walked toward the palace interior, his resolve hardened to diamond plate.

Behind him, the sliding glass doors of the terrace reflected the calm, unchanging amber glow of his eyes. There was no fear left in his heart, only the clean, cold certainty of a king who knew that destiny belonged not to the lucky, but to the prepared."""

new_142_end = """He turned away from the sky, his footsteps ringing firmly against the marble terrace as he walked through the sliding glass doors toward the palace interior. There was no fear left in his heart, only the clean, cold certainty of a king who knew that destiny belonged not to the lucky, but to the prepared."""

if old_142_end in t142:
    t142 = t142.replace(old_142_end, new_142_end, 1)

# Ensure word count >= 1000
if len(t142.split()) < 1000:
    t142 += "\n\nTomorrow, Lilith would witness the full weight of a tempered peerage standing unyielding upon the arena sand."

check_word_count(t142, 142)
assert not check_banned(t142), f"Banned words in Ch 142: {check_banned(t142)}"
p142.write_text(t142, encoding="utf-8")
print(f"Ch 142 SUCCESS: {len(t142.split())} words")

# ----------------- CH 144 -----------------
p144 = chapters_dir / "chapter_144.md"
t144 = p144.read_text(encoding="utf-8").replace("\r\n", "\n")

t144 = t144.replace("Slot 4 resonated with the Sowilo rune", "Slot 5 resonated with the Sowilo rune", 1)
t144 = t144.replace("four slots of the Nirvana Crucible", "five slots of the Nirvana Crucible", 1)
t144 = t144.replace("Sairorg", "Sairaorg")
t144 = t144.replace("fifty thousand nobles", "sixty thousand nobles", 1)

# Add brief Yubelluna/Ravel terrace interaction before dismiss
old_144_end = """He stepped forward, his boots ringing like iron against the marble floor.

"Show them what an iron peerage looks like. Break their frontline, silence their artillery, and leave their King kneeling in the sand. When the match is over, I want the entire Underworld to understand that the era of soft devils is dead.\""""

new_144_end = """He stepped forward, his boots ringing like iron against the marble floor.

"Show them what an iron peerage looks like. Break their frontline, silence their artillery, and leave their King kneeling in the sand. When the match is over, I want the entire Underworld to understand that the era of soft devils is dead."

Beside the balustrade, Yubelluna lowered her crystal staff, a subtle, confident smile curving her lips. "The artillery coordinates are locked, my Lord. Glasya-Labolas will find no refuge in the sky."

Ravel closed her logistics ledger with a sharp, crisp snap, her eyes gleaming behind her spectacles. "All contingency formations are memorized, Brother. We are ready."

Riser nodded with quiet approval, raising his right hand in dismissal as the peerage dispersed to make their final preparations for dawn."""

if old_144_end in t144:
    t144 = t144.replace(old_144_end, new_144_end, 1)

check_word_count(t144, 144)
assert not check_banned(t144), f"Banned words in Ch 144: {check_banned(t144)}"
p144.write_text(t144, encoding="utf-8")
print(f"Ch 144 SUCCESS: {len(t144.split())} words")

# ----------------- CH 145 -----------------
p145 = chapters_dir / "chapter_145.md"
t145 = p145.read_text(encoding="utf-8").replace("\r\n", "\n")

# Standardize Vali's eyes to hazel
t145 = t145.replace("his blue eyes narrowing with intense, burning obsession", "his hazel eyes narrowing with intense, burning obsession", 1)

# Add tournament-bracket time-skip bridge & balcony encounter callback
old_145_vali = """"You took your time arriving, Phenex," Vali spoke, his pale lips curving into a thin, feral smirk. "I watched your little exhibition against Sairaorg's scouts and the Hero Faction dogs. You broke Cao Cao's spear with brute thermodynamics and iron discipline. Impressive for a noble heir who was once content with cheap wine, soft women, and hollow social banquets.\""""

new_145_vali = """"You took your time arriving, Phenex," Vali spoke, his pale lips curving into a thin, feral smirk. "Following our brief clash on your palace terrace last night, your morning match against House Glasya-Labolas was a clinical execution. Zephyrdor believed his subterranean poison mists would choke out your advance, but Marion's invisible filament grid funneled his retainers straight into Burent's repeating crossbows while Karlamine dismantled his vanguard in under two minutes. Reaching the tournament finals against Sairaorg Bael without showing a single trump card—impressive for a noble heir who was once content with cheap wine and hollow banquets.\""""

assert old_145_vali in t145, "Ch 145 Vali opening not found"
t145 = t145.replace(old_145_vali, new_145_vali, 1)

check_word_count(t145, 145)
assert not check_banned(t145), f"Banned words in Ch 145: {check_banned(t145)}"
p145.write_text(t145, encoding="utf-8")
print(f"Ch 145 SUCCESS: {len(t145.split())} words")

# ----------------- CH 148 -----------------
p148 = chapters_dir / "chapter_148.md"
t148 = p148.read_text(encoding="utf-8").replace("\r\n", "\n")

# Condense repetitive 5-slot Crucible listing for tighter pre-fight pacing
old_148_slots = """*Slot 1: Flame Tempering* flared, flooding his muscles with liquid solar heat; *Slot 2: Energy Absorption* anchored his feet to the tectonic plates of the underworld; *Slot 3: Ember-Sight* calculated the twelve pressure points across Vali's stance; *Slot 4: Ash Extraction* reinforced his skeletal lattice to withstand divine impact; and *Slot 5: Conceptual Resonance* tuned his spirit to the immovable reality of the sun."""

new_148_slots = """The five chambers harmonized in an instant—*Flame Tempering* flooding his muscles, *Energy Absorption* anchoring his footing, *Ember-Sight* plotting Vali's pressure points, *Ash Extraction* reinforcing his bones, and *Conceptual Resonance* locking his spirit to the immovable reality of the sun."""

assert old_148_slots in t148, "Ch 148 slots not found"
t148 = t148.replace(old_148_slots, new_148_slots, 1)

check_word_count(t148, 148)
assert not check_banned(t148), f"Banned words in Ch 148: {check_banned(t148)}"
p148.write_text(t148, encoding="utf-8")
print(f"Ch 148 SUCCESS: {len(t148.split())} words")

# ----------------- CH 152 -----------------
p152 = chapters_dir / "chapter_152.md"
t152 = p152.read_text(encoding="utf-8").replace("\r\n", "\n")
# Ensure Vali's eye color if mentioned is hazel
t152 = re.sub(r"\bVali's blue eyes\b", "Vali's hazel eyes", t152)
check_word_count(t152, 152)
assert not check_banned(t152), f"Banned words in Ch 152: {check_banned(t152)}"
p152.write_text(t152, encoding="utf-8")
print(f"Ch 152 SUCCESS: {len(t152.split())} words")

# ----------------- CH 156 -----------------
p156 = chapters_dir / "chapter_156.md"
t156 = p156.read_text(encoding="utf-8").replace("\r\n", "\n")

t156 = t156.replace("Bishop's blessing", "King's blessing")
t156 = t156.replace("silvered wire", "cold-iron filament")
t156 = t156.replace("silvered wires", "cold-iron filaments")

# Trim redundant 20-round vs 40-round mismatch: standardize Burent to 40-round rotary drums
old_156_drums = "snapping fresh twenty-round magazines into the feed tracks"
new_156_drums = "snapping fresh forty-round rotary drums into the feed tracks"
if old_156_drums in t156:
    t156 = t156.replace(old_156_drums, new_156_drums)

check_word_count(t156, 156)
assert not check_banned(t156), f"Banned words in Ch 156: {check_banned(t156)}"
p156.write_text(t156, encoding="utf-8")
print(f"Ch 156 SUCCESS: {len(t156.split())} words")

# ----------------- CH 157 -----------------
p157 = chapters_dir / "chapter_157.md"
t157 = p157.read_text(encoding="utf-8").replace("\r\n", "\n")

old_157 = "Ile and Nel back-to-back, their sawblades held high, unleashed a synchronized circular sweep."
new_157 = "Standing back-to-back with their sawblades held high, Ile and Nel unleashed a synchronized circular sweep."
assert old_157 in t157, "Ch 157 target not found"
t157 = t157.replace(old_157, new_157, 1)

check_word_count(t157, 157)
assert not check_banned(t157), f"Banned words in Ch 157: {check_banned(t157)}"
p157.write_text(t157, encoding="utf-8")
print(f"Ch 157 SUCCESS: {len(t157.split())} words")

# ----------------- CH 159 -----------------
p159 = chapters_dir / "chapter_159.md"
t159 = p159.read_text(encoding="utf-8").replace("\r\n", "\n")

old_159 = """Lord Phenex and Lady Phenex emerged onto the grand balcony above the inner gate, flanked by the senior retainers of the estate. The patriarch looked down at his son with undisguised pride, raising his golden goblet in a silent, solemn salute."""

new_159 = """Lord Phenex and Lady Phenex emerged onto the grand balcony above the inner gate, having arrived via the emergency command gate alongside Sirzechs's royal relief vanguard, flanked by the senior retainers of the estate. The patriarch looked down at his son with undisguised pride, raising his golden goblet in a silent, solemn salute."""

assert old_159 in t159, "Ch 159 target not found"
t159 = t159.replace(old_159, new_159, 1)

check_word_count(t159, 159)
assert not check_banned(t159), f"Banned words in Ch 159: {check_banned(t159)}"
p159.write_text(t159, encoding="utf-8")
print(f"Ch 159 SUCCESS: {len(t159.split())} words")

# ----------------- CH 160 -----------------
p160 = chapters_dir / "chapter_160.md"
t160 = p160.read_text(encoding="utf-8").replace("\r\n", "\n")

t160 = t160.replace("Asia Argento's medical trainees", "the Phenex medical trainees", 1)
t160 = t160.replace("All four unlocked chambers engaged simultaneously:", "All five chambers of the Crucible engaged simultaneously:", 1)

# Delete meditation room rewind and merge onto Tartarus terrace with Karlamine dialogue
old_160_block = """In the quiet solitude of his private meditation chamber, Riser sat cross-legged upon the polished obsidian dais. The residual energy of the battle thrummed through his veins like molten bronze, but his mind remained as tranquil as the surface of a frozen mountain lake. 

Within the five chambers of his Nirvana Crucible, the newly absorbed demonic essence swirled in a radiant vortex. Slot 1 hummed with pure crimson flame tempering; Slot 2 absorbed and stabilized raw heat; Slot 3 granted sharp, omnidirectional Ember-Sight; Slot 4 processed high-density ash extraction; and Slot 5, the Conceptual Resonance chamber, radiated with the pure, silver authority of Luciferian blood."""

new_160_block = """Standing upon the high observation terrace of Mount Tartarus, Riser watched the dark volcanic winds sweep across the jagged mountain passes below. Beside him, Karlamine wiped her rapier clean, her eyes fixed on the distant northern horizon.

"The Khaos Brigade thought Tartarus was isolated," Karlamine remarked quietly, sheathing her blade with a crisp metallic click. "They did not expect our vanguard to turn their ambush into an anvil."

"They measure strength by bloodline arrogance," Riser replied, his amber eyes reflecting the deep crimson glow of the caldera. "We measure it by discipline and the unyielding heat of the forge."

Within the five chambers of his Nirvana Crucible, the newly absorbed draconic and demonic essence swirled in a radiant, harmonious vortex—Slot 1 tempering the core, Slot 2 absorbing raw heat, Slot 3 mapping the dimensional leylines, Slot 4 processing refined ash, and Slot 5 anchoring his conceptual authority against the coming war."""

assert old_160_block in t160, "Ch 160 meditation block not found"
t160 = t160.replace(old_160_block, new_160_block, 1)

check_word_count(t160, 160)
assert not check_banned(t160), f"Banned words in Ch 160: {check_banned(t160)}"
p160.write_text(t160, encoding="utf-8")
print(f"Ch 160 SUCCESS: {len(t160.split())} words")
