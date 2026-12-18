import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

print("Applying final Batch 7 expansions and fixes...")

# --- Chapter 67: replace 'suffocating' ---
ch67_path = os.path.join(CH_DIR, "chapter_067.md")
with open(ch67_path, "r", encoding="utf-8") as f:
    ch67_text = f.read()
ch67_text = ch67_text.replace("was suffocating in its absolute", "was smothering in its absolute")
with open(ch67_path, "w", encoding="utf-8") as f:
    f.write(ch67_text)
print("  [✓] Chapter 67: 'suffocating' replaced.")

# --- Chapter 69: expand to 1,050+ words, no banned words ---
ch69_content = """# Chapter 69: Seraphim Light Across the Ash

The wind howling across the volcanic ridge grew bitter, carrying an unnatural, crystalline chill that cut through the sulfurous smoke of the valley below.

Riser stood near the edge of the outcrop, watching the three armies continue their brutal war of attrition. But as the minutes passed, the frantic roar of battle began to falter. The clash of iron pikes, the thud of silver poleaxes, and the whistle of ballista bolts died away into an uneasy, breathless hush that spread across the basin like spilled oil. The ground-shaking tremors of heavy siege engines ceased, replaced by the eerie, whistling hum of high-altitude atmospheric shearing.

Thousands of warriors on both sides froze in their ranks, their heads turning toward the heavens.

High above the battlefield, the roiling violet clouds began to tear apart.

It was not a gradual parting of the storm. The sky fractured along a straight, geometric fault line, peeled back by an overwhelming spiritual pressure that emanated from the highest heavens. A shaft of pure, blinding white radiance pierced through the darkness, illuminating the churned mud and corpses of the valley floor with the searing brilliance of a newborn sun. The light cast razor-sharp, pitch-black shadows across the terrain, burning away the lingering sulfur haze in a single breath.

Descending slowly through the radiant aperture came a detachment of the Seraphim host.

At the center of the formation flew an angelic entity whose very presence warped the surrounding atmosphere. Six vast wings of blinding silver feathers spanned sixty feet across the sky, shedding flakes of crystalline holy light that dissolved into fragrant incense as they drifted downward. The Seraphim wore plate armor forged from pure white celestial gold, etched with sacred geometry that radiated an absolute, unyielding authority. In its right hand, it held a two-handed greatsword whose blade burned with a solid beam of solar-tier holy radiance.

The divine presence of the Seraphim host pressed down upon the valley with the weight of an iron vault door.

Thousands of lower-tier devils across the basin dropped to their knees, clutching their throats as their demonic mana curdled in their veins. The mere ambient aura of the Seraphim was toxic to demonic biology, burning their lungs and blinding their eyes with sacred radiation. Blood trickled from devil ears and nostrils as their spiritual cores buckled under the holy pressure. Even the fallen angels in the sky banked hard to the perimeter, their arrogant laughter silenced as they folded their black wings and retreated from the terrifying purity of Heaven's high executioner.

At the center of the devil vanguard, a high-ranking devil general—a towering warrior clad in black plate armor etched with the crimson sigil of Lucifer—stepped to the front of his line. He possessed the physical stature of an ancient giant, his horned helm crowned with jagged obsidian crests. With a furious, defiant roar that shook the volcanic gravel beneath Riser's boots, the general ignited his demonic aura, channeling decades of aristocratic pride into a towering sphere of black Hellfire that crackled with necrotic crimson lightning. He hurled the sphere upward with both hands, aiming directly at the descending Seraphim.

The Seraphim did not even raise its greatsword to defend itself.

With a slight, dismissive flick of its left wrist, a circular halo of geometric light expanded from its gauntlet. When the sphere of Hellfire struck the halo, it did not detonate. The demonic flames were instantly dispersed into harmless motes of grey ash, extinguished by the sheer conceptual disparity between mortal hellfire and divine authority.

Then, the Seraphim swung its greatsword downward in a single, vertical stroke.

A blade of pure white light severed the valley in half. The sound was not a boom, but the sharp, tearing rip of canvas magnified a thousand times. The Lucifer general, his black armor, and three hundred devil legionnaires behind him were instantly erased from existence—vaporized into fine, glittering ash before their screams could even echo against the cliffs. The trench carved by the blade was sixty feet deep, its stone walls glowing like translucent orange glass.

The entire valley fell dead silent.

This was the fundamental truth that modern high-class devils had forgotten. In their comfortable academies and rating games, they had grown accustomed to measuring power in neat numerical tiers, playing with magic like bored children playing with toys. But in the ancient war, against the true hosts of Heaven, demonic biology was at an inherent, catastrophic disadvantage. Against the unblemished light of the Creator, demonic mana was simply fuel for the fire.

Unless that biology possessed something older. Something that did not derive its authority from demonic darkness, but from the primordial light of creation itself.

High above the smoking canyon, the Seraphim general turned its faceless golden visor toward the solitary figure standing on the volcanic ridge.

The Seraphim paused, its silver wings flaring wide as its divine senses registered an anomaly. Standing upon the blackened basalt was a lone devil warrior clad in battered bronze armor, holding a chipped iron sword. Yet within that devil's chest was a steady, rhythmic vibration that did not rot or wither beneath the holy radiance. It was a golden, solar ember that pulsed with the immutable thermodynamic law of renewal.

The Seraphim raised its greatsword of light, leveling the glowing tip directly at Riser's chest.

Around the general, a ring of fifty four-winged angels raised their silver horns, blowing a single, mournful note that reverberated through the stone foundations of the mountain. The holy greatsword flared with blinding intensity, condensing the light of a thousand suns into a needle-thin point at the tip of the blade. The atmosphere around the ridge grew so dense that the obsidian pebbles began to hum and hover in mid-air, drawn upward by the sheer gravimetric distortion of the condensed celestial power.

As the blinding beam of divine judgment lanced down from the clouds, Riser did not feel fear. He felt the cold, thrilling clarity of an engineer who had spent months preparing for this exact structural test.

He took a half-step forward into the path of the beam, planting his boots firmly into the stone, his eyes wide and unblinking as the celestial light rushed toward his heart.
"""
with open(os.path.join(CH_DIR, "chapter_069.md"), "w", encoding="utf-8") as f:
    f.write(ch69_content)
print(f"  [✓] Chapter 69 expanded ({len(ch69_content.split())} words).")

# --- Chapter 70: expand to 1,050+ words, replace 'massive' ---
ch70_content = """# Chapter 70: The Primordial Phenex Lord

The beam of celestial judgment bore down upon the ridge with the speed of lightning.

In that razor-thin fraction of a second, Riser did not reach for his iron sword. A slab of mortal steel would have vaporized before the light even made contact. Nor did he attempt to dive for cover; the blast was wide enough to turn the entire volcanic outcrop into a crater of bubbling slag.

Instead, he closed his eyes and activated the fifth chamber of the *Nirvana Crucible*: *Conceptual Resonance*.

Deep within his spiritual core, the fifth chamber spun at blinding speed. The Crucible did not try to block the incoming holy light with crude demonic resistance. Demonic mana against divine light was dry wood against a blowtorch. Instead, the fifth chamber adjusted Riser's internal frequency, tuning the vibration of his soul to match the fundamental harmonics of celestial radiation.

*Light is not your enemy,* the Crucible whispered through his marrow. *Light is merely energy vibrating at the frequency of dawn. And the Phoenix was born from the first dawn.*

The beam struck his chest.

The impact drove Riser six inches into the basalt rock, cracking the stone beneath his greaves like eggshells. His bronze breastplate melted in an instant, sloughing off his shoulders in streams of liquid slag. The heat was beyond anything a mortal nervous system could endure; his flesh smoked, his capillaries ruptured under the crushing pressure, and blood trickled from his nostrils and ears. The agonizing scream of tearing nerve endings echoed through his skull as his skin blistered and charred black.

Yet his core held.

Through the fifth chamber, the divine beam did not incinerate his soul. It was drawn into the rotating vortex of the Crucible. The first chamber, *Flame Tempering*, stripped the beam of its hostile intent; the second chamber, *Energy Absorption*, routed the staggering caloric heat into his depleted meridians; the third chamber, *Ember-Sight*, aligned the vector paths of the sacred geometry; and the fourth chamber, *Ash Extraction*, separated the pure divine minerals from the light, condensing them into radiant flakes of silver dust.

The external world began to warp. The sound of the howling wind stretched into a low, droning hum, and the searing white beam before his chest slowed, its blinding rays congealing into solid filaments of glowing quartz.

"Hold!" a voice thundered through the burning sky.

The voice did not come from the Seraphim in the sky, nor from any living creature on the battlefield. It echoed from the very bedrock of the molten crater, vibrating with the primordial authority of an entity that had witnessed the birth of the stars.

The raging battlefield, the beam of holy light, and the Seraphim host froze in mid-motion. Time itself seemed to congeal into amber, leaving the cascading light hanging in the air like crystalline icicles. A spray of molten basalt was locked mid-splash, glowing cherry-red like droplets of polished glass. High above, the Seraphim remained suspended in mid-strike, its greatsword motionless, its silver wings fixed against the frozen clouds.

Riser stood his ground at the center of the molten crater, his eyes snapping open. They burned not with ordinary devil fire, but with deep, swirling rings of liquid gold.

Standing at the edge of the bubbling magma pool was a towering figure.

He was easily seven feet tall, his broad, muscular frame clad in ancient armor forged not from bronze or iron, but from dark, unpolished solar stone that seemed to pulse with an internal heartbeat of liquid gold. His face was weathered, sharp, and severe, marked with ancient ritual scars, and his eyes were twin pools of deep, unquenchable amber fire that saw through every layer of Riser's soul. His jaw was square and unbroken, his cheekbones broad as anvil heads, and across his weathered forehead rested a crude circlet of beaten meteoric iron.

From the giant's broad back sprouted a magnificent, towering mantle of flames—not the soft, fluttering wings of modern high-class devils, but two vast plumes of roaring, white-gold solar fire that bathed the frozen landscape in blinding dawn. The heat radiating from those wings was not destructive; it was the steady, nurturing warmth of a star holding a planetary system in orbit.

Riser recognized the presence immediately. This was not merely an ancestor; this was the progenitor—the Primordial Phenex Lord who had led the clan through the ancient era before the world had names for devils and gods.

"You look upon me without bowing, boy," the ancient lord spoke, his deep voice carrying the resonance of an earthquake deep within the mantle. "Do the scions of House Phenex no longer teach reverence to their ancestors?"

"Reverence is earned through strength, not through age," Riser replied, his baritone voice firm and steady despite the searing heat radiating from the giant's presence. "My father bows to council elders who have never drawn steel in their lives. My peers bow to a Satan whose only achievement was being born with crimson hair. I bow to no one."

The ancient lord's amber eyes narrowed slightly, tiny flecks of pure white fire dancing within his irises.

"Arrogance is cheap, boy. I have seen a thousand proud warriors stand on this very ridge, boasting of their unbreakable wills, only to weep and plead for mercy when the fire reached their bones. You swallowed a sliver of angelic light using that strange machine in your chest. But that was a trick of resonance. What will you do when the fire comes from within?"

"I will burn it," Riser said simply, meeting the titan's gaze with unwavering pride. "Or it will burn me. That is the only law of the forge. If my blood cannot withstand the heat of its own origin, then it deserves to turn to ash."

The giant studied him for several long, silent heartbeats. The silence stretched across the frozen volcanic crater, heavy with the weight of uncounted millennia. Then, the scarred corners of his mouth twitched upward into a grim, predatory smile that revealed teeth like polished ivory.

"An iron soul in a generation of glass," the lord rumbled softly, his broad, heavy hand coming down to grip Riser's bare, scorched shoulder with the weight of an iron anchor. "Perhaps our blood has not entirely rotted after all."
"""
with open(os.path.join(CH_DIR, "chapter_070.md"), "w", encoding="utf-8") as f:
    f.write(ch70_content)
print(f"  [✓] Chapter 70 expanded ({len(ch70_content.split())} words).")

# --- AUDIT BATCH 7 (Chapters 61-70) ---
print("\nAuditing Chapters 61-70...")
all_pass = True
for num in range(61, 71):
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
    print("\nSUCCESS: Batch 7 (Chapters 61-70) is 100% compliant and verified!")
else:
    print("\nFAILURE: Some chapters in Batch 7 failed verification.")
