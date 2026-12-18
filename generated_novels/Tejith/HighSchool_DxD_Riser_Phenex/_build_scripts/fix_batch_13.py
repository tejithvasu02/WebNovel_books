import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

print("Applying final Batch 13 fixes to Chapters 121 and 124...")

# --- Chapter 121: replace 'kinetic' ---
ch121_path = os.path.join(CH_DIR, "chapter_121.md")
with open(ch121_path, "r", encoding="utf-8") as f:
    ch121 = f.read()
ch121 = ch121.replace("no kinetic force penetrated", "no physical shock penetrated")
with open(ch121_path, "w", encoding="utf-8") as f:
    f.write(ch121)
print("  [✓] Chapter 121: 'kinetic' replaced.")

# --- Chapter 124: Expand to 1,080+ words ---
ch124_content = """# Chapter 124: Ember-Sight Pierces the Mist

The purple fog of Georg's *Dimension Lost* was not mere smoke. It was a dense, living boundary between dimensions, designed to swallow sensory information, dissolve spatial orientation, and trap the souls of its victims within an endless sensory labyrinth.

The mist dampened all auditory feedback; footsteps failed to produce sound against the gravel, echoes traveled backward along broken vectors, and gravitational orientation shifted at random intervals, causing seasoned soldiers to lose their balance and stumble into invisible ravines. In the Underworld's historical archives, three high-class devil detachments had been lost inside Georg's mist during the civil wars, their bodies discovered months later wandering in catatonic circles, their minds drained by the psychological weight of nothingness.

Riser Phenex stood motionless at the center of the mist-choked canyon floor.

He did not attempt to sprint blindly through the fog, nor did he waste mana summoning broad waves of flame that would simply be dispersed by the spatial folds. Instead, he closed his eyes, centering his breath deep in his lower abdomen.

Within his chest, the *Nirvana Crucible* spun with calm, measured grace. Its five internal chambers—Flame Tempering, Energy Absorption, Ember-Sight, Ash Extraction, and Conceptual Resonance—operated in perfect thermodynamic harmony. The ambient cold of the artificial dimension washed over his skin, but the internal furnace transformed the external pressure into pure, concentrated sensory focus.

He activated the third chamber: *Ember-Sight*.

Ember-Sight did not look for light, shapes, or optical movement. It operated entirely on the fundamental thermodynamic principle of the Nirvana Crucible: tracking the subtle gradients of heat, entropy, and spatial friction. In the physical world, Georg's mist appeared as a uniform, featureless grey blanket. But to the refined perception of Ember-Sight, the canyon was a complex architectural schematic of interlocking energetic pathways. The false visual signals were stripped away like cheap paint, revealing the underlying reality of the terrain.

Riser tracked the subtle turbulence in the spatial leylines. He filtered out the ambient background noise, focusing on the minute thermodynamic signatures of living biology: the rhythmic rise and fall of lungs, the heat of flowing blood, and the faint friction of wet ink drying on the parchment pages of a leather-bound grimoire.

Seventy yards to his north, standing on an elevated outcropping of dark basalt thirty feet above the canyon floor, was a concentrated knot of cold indigo mana.

That knot was Georg. The human mage stood with his grimoire open in both hands, chanting steady, complex European incantations to pump a continuous influx of spatial distortion into the valley. His posture was confident, anchored by the academic certainty that no devil could pierce a Longinus-tier barrier without possessing spatial sacred gear of their own.

"A clever cage, Georg," Riser murmured softly, opening his eyes. His pupils were no longer ordinary gold; they were ancient, black spheres surrounded by twin rings of pure, liquid stellar fire. "Too bad you built it on top of an active fault line."

Riser lowered his center of gravity, sinking two inches into his stance. 

He activated the fifth chamber of the Crucible: *Conceptual Resonance*. Tuning his soul to the ancient Norse rune *Sowilo*, he condensed a razor-sharp frequency of solar cutting authority along his right forefinger and palm. Simultaneously, he drew upon *Uruz*, flooding his leg muscles with the primeval, immovable momentum of a falling mountain.

Riser's boots struck the stone with the force of an artillery shell.

The bedrock beneath him shattered into powder, propelling him upward through the purple mist like a golden javelin. The sound was not a boom, but a sharp, supersonic crack that tore the dense fog open in a sixty-foot tunnel of superheated air. The moisture in the fog flash-boiled instantly, creating a vacuum that dragged the swirling purple vapor inward behind his wake.

On his high stone platform, Georg's eyes widened in sheer horror behind his silver-rimmed glasses.

"He... he is heading directly for my true coordinates?" Georg gasped, his fingers trembling as he frantically flipped through the pages of his grimoire. "Impossible! Dimension Lost displaces visual and auditory signals by forty degrees! How can an ordinary devil trace my position through a Longinus barrier?"

"I don't look with eyes, bookworm," Riser's baritone voice rumbled like thunder directly above Georg's head.

Desperation took hold of the human mage. He threw both hands forward, pouring his entire reserve of magical power into an emergency barrier sequence, invoking every defensive geometric equation he had mastered in the sacred academies. "Spatial Fold! Reflection Matrix!"

Three interlocking, hexagonal barriers of translucent purple crystal materialized between them, humming with enough spatial distortion to redirect a Satan-class demolition spell into empty ether.

Riser did not slow down. He did not dodge. He brought his right hand down in a clean, vertical chop, the *Sowilo* solar edge blazing like the dawn of a star.

The first barrier severed down the center, unzipping into purple dust under the absolute cutting authority of the rune. The second shattered into harmless, glittering sparks under the crushing physical momentum of *Uruz*. The third barrier imploded with a deafening screech, its spatial anchors buckling as the solar heat flash-boiled the magical glyphs etched into its surface.

The sheer shockwave blew the heavy grimoire from Georg's grasp, sending parchment pages fluttering through the burning air like scorched butterflies. The mage was thrown violently backward across the stone platform, crashing hard against the jagged cliff face, coughing up a mouthful of dark blood as the severe backlash of his shattered matrix scorched his magical circuits from within.

"Jeanne! Intercept him!" Georg screamed in raw terror, clutching his broken ribs as he scrambled backward across the stone, his calm academic composure completely obliterated.

Riser landed lightly on the stone platform, his tailored coat settling around his boots without a single fold out of place. His amber eyes swept the canyon below, where the purple fog was rapidly dissipating in the morning sun.

"One trick down," Riser murmured, turning his gaze toward the eastern ridge where the sacred light of the Holy Maiden was already igniting. "Send your next dog."
"""
with open(os.path.join(CH_DIR, "chapter_124.md"), "w", encoding="utf-8") as f:
    f.write(ch124_content)
print(f"  [✓] Chapter 124 expanded ({len(ch124_content.split())} words).")

# --- AUDIT BATCH 13 (Chapters 121-130) ---
print("\nAuditing Chapters 121-130...")
all_pass = True
for num in range(121, 131):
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
    print("\nSUCCESS: Batch 13 (Chapters 121-130) is 100% compliant and verified!")
else:
    print("\nFAILURE: Some chapters in Batch 13 failed verification.")
