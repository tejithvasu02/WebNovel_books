import os

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

def check(text, num):
    for b in BANNED_WORDS:
        if b in text.lower():
            print(f"  [!] BANNED WORD '{b}' in Ch {num}!")
    words = len(text.split())
    print(f"  Ch {num}: {words} words.")
    if words < 1000:
        print(f"  [!] UNDER 1000 WORDS!")

# ==============================================================================
# Chapter 78 Expansion & Seamless Merge
# ==============================================================================
ch78_text = """# Chapter 78: Shattering the Soul-Chains

At the threshold between the ancestral memory and the living world, one final barrier blocked Riser's return to his physical body.

Suspended in the dark borderland between spirit and flesh, Riser's soul encountered a web of dark, rusted chains. They were wrapped tightly around his spiritual torso and limbs, anchored into the deep genetic code of his devil vessel. 

These were not external curses placed by an enemy. They were the *Soul-Chains*—the psychic shackles forged by five centuries of aristocratic decadence, complacency, and generational cowardice. Every time an ancestor had chosen comfort over discipline, every time a clan heir had relied on regeneration instead of martial mastery, and every time House Phenex had bowed its head to avoid a conflict, another link had been added to these ethereal chains.

They were the invisible chains that kept modern high-class devils weak, limiting their spiritual density and preventing their power from ever crossing the threshold into true Satan-class authority. For five hundred years, the elders of the Underworld had believed this ceiling was a natural biological limit decreed by the laws of demonic biology. They assumed that without the pureblood lineage of the original Four Satans, an heir from the seventy-two pillars could never reach the pinnacle of cosmic power.

It was an illusion born of laziness.

*Break them,* the voice of his own unyielding will commanded, echoing through every chamber of his consciousness.

Riser did not attempt to pick the locks. He did not seek a delicate magical solution, nor did he beg the ancestral shade for assistance. He stood tall in the void, planting his spiritual footing upon the bedrock of his own discipline.

He drew his spiritual breath deep into his core. Within his chest, all five chambers of the *Nirvana Crucible* spun at maximum velocity: *Flame Tempering* flared with golden heat; *Energy Absorption* drew upon the boundless reserves of the Primordial Ember; *Ember-Sight* mapped the precise stress lines of the cosmic chains; *Ash Extraction* reinforced his spiritual bones with crystalline density; and *Conceptual Resonance* aligned his entire existence with the concept of absolute, unyielding sovereignty.

"I am Riser Phenex," he declared into the borderland void, his voice ringing with the force of an erupting volcano. "And I answer to no chains!"

A magnificent, roaring burst of pure solar fire detonated from the center of his chest.

The white-gold flames washed over the rusted chains. The links turned cherry-red, then white-hot, groaning under the immense thermodynamic pressure. The ancient impurities, the cowardly hesitation of past generations, and the phantom weight of aristocratic sloth were consumed in the heat of the primordial furnace. Cracks of blinding light spread along the metal, and with a deafening sound like shattering glass, the soul-chains burst into a million glittering fragments of harmless ash that dissolved into the void.

The restriction was obliterated.

A torrent of pure, unhindered demonic and solar mana rushed through Riser's meridians, expanding his spiritual reservoir by four times its previous capacity. The threshold that separated ordinary high-class nobles from the realm of top-tier warriors was breached in a single, glorious heartbeat.

The shattering of the generational soul-chains was not merely a personal liberation; it was the cleansing of a five-hundred-year-old family curse.

As the glittering cinders of the broken shackles dissolved into the borderland void, Riser felt the heavy, dense ceiling that had capped his demonic development simply vanish. His spiritual meridians, once constricted like silt-choked pipes, widened into broad, rushing rivers of liquid fire and pure demonic authority. The dense, crushing pressure that radiated from his core was no longer that of an upper-tier noble; it was the terrifying, gravitational presence of a true Satan-class entity.

When he opened his physical eyes on the basalt dais seventy feet beneath the Kuoh estate, the atmospheric pressure in the subterranean chamber spiked instantly.

The residual frost on the vaulted ceiling evaporated with a loud hiss, and the thick copper conduits along the floor began to hum with vibrant geomantic power. The air in the vault crackled with invisible electrical potential, ionized by the solar heat radiating from his skin. Karlamine and Yubelluna, both hardened veterans of dozens of battles, instinctively fell to one knee, their breathing hitched as the sheer, majestic aura of their King washed over them.

Riser stood up smoothly, stepping down from the basalt dais. The heat beneath his boots was intense enough to vitrify the stone, yet his gait was effortless, every muscle moving with fluid, predatory grace.

He looked at his two retainers, his amber eyes glowing with calm, unshakeable warmth. "Stand, both of you. You held the gate while I walked through the fire. A King does not allow his trusted vanguard to kneel in the dirt."

Karlamine and Yubelluna rose, their eyes shining with fierce pride and adoring loyalty. Yubelluna adjusted her dark violet tresses, her fingers trembling slightly as she lowered her golden staff. She could sense the profound evolution in Riser's spiritual core—a furnace so vast and self-sustaining that even the ambient mana of Kuoh seemed to bend toward his presence.

"Report, Karlamine," Riser said, his voice carrying the deep resonance of forged steel. "Give me the exact movements of the church agents and the fallen."

Karlamine straightened her posture, resting her hand on the wire-wrapped hilt of her rapier. "The church envoys, Xenovia Quarta and Irina Shidou, entered the Gremory clubroom two hours ago. They presented a formal request for cooperation to retrieve the stolen Excaliburs, but Rias Gremory hesitated, unsure of how to proceed without her brother's direct intervention. Meanwhile, Kokabiel's vanguard—a detachment of fifty rogue fallen skirmishers and three Cerberus beasts—has established an encampment in the northern forest near the abandoned chapel."

"Kokabiel moves faster than expected," Yubelluna added, stepping forward to present a detailed magical scrying parchment. "Our scouts report that he has already positioned barrier anchors around Kuoh Academy. He intends to provoke a three-way war before the Four Satans can assemble their forces."

Riser's lips curved into a cold, predatory smile.

"Fifty skirmishers and three dogs," Riser murmured softly, flexing his fingers as golden sparks danced across his knuckles. "A fitting tribute for the opening of the new era. Kokabiel believes he can burn the world to force the Creator's hand, but he does not realize that the flames he summons will only feed my forge. Yubelluna, assemble the retinue. Tell Siris to grease her greatsword, and tell Ravel to prepare the perimeter beacons. Tonight, House Phenex goes hunting."
"""

# ==============================================================================
# Chapter 99 Expansion & Polish
# ==============================================================================
ch99_text = """# Chapter 99: Fenrir's Frost Upon the Academy

The instant Loki tore open the emerald dimensional rift, Kuoh Academy's grand auditorium transformed into an arctic abbatoir.

The ambient temperature inside the vast stone hall plummeted sixty degrees in the span of a single heartbeat. High above the polished granite floor, the vaulted stone ceiling shuddered as gale-force winds of screaming Niflheim frost battered the protective runic wards. Representatives of the Three Factions leaped to their feet in unified alarm—Sirzechs Lucifer's crimson aura flaring into a protective mantle around Grayfia, Seraph Michael drawing his holy gold broadsword, and Azazel dropping his trademark smirk as light-spears ignited in his palms.

Along the elevated premier balcony on the eastern wall, the Phenex retinue held their ground with rigid, iron composure. Karlamine's hand rested on the pommel of her Uruz-tempered *Solar Edge*, Siris braced her meteoric greatsword against the stone parapet, and Xuelan and Isla stepped in front of Ravel and Asia, their eyes fixed on the predators below.

The heavy stained-glass windows along the upper clerestory shattered inward in a blinding spray of diamond frost. Gale-force winds of screaming arctic malice poured through the breach, carrying the frozen stench of Niflheim—the realm of primordial, unliving cold where neither gods nor mortals could draw breath. The air grew so bitter that moisture in the atmosphere crystallized into sharp needles of floating ice, glinting like frozen daggers beneath the swinging chandeliers.

Across the auditorium floor, dozens of mid-tier devil and fallen guards collapsed instantly, their lungs seizing as the freezing air flash-froze their bronchial tubes. Thick sheets of black glacial ice raced across the polished granite floor, creeping up the tiered stone risers and encasing the emergency barrier projectors in crystalline permafrost.

Standing upon the elevated stage, Sirzechs Lucifer and Seraph Michael flared their respective auras, raising a dual crimson-and-gold barrier to shield the diplomatic delegates. Azazel cursed under his breath, summoning his golden spear to guard the southern exit. But Loki was not targeting the Four Great Satans or the archangels directly. He knew the divine leaders could withstand his northern blizzard; his goal was slaughter, chaos, and the total humiliation of the peace accord.

"Feast, my children!" Loki's deranged screech echoed above the howling gale as he hovered within the spatial rupture. "Tear their flesh! Gorge yourselves upon the soft nobility of the southern realms!"

From the roaring emerald rift, four monstrous silhouettes plunged into the auditorium.

They were not ordinary wolves. They were the direct spawn of the god-eating wolf Fenrir—beasts of catastrophic legend bred for the slaughter of divine pantheons. Their muscular frames stood nine feet tall at the shoulder, covered in coarse, matted fur as black as pitch, from which plumes of freezing white mist continuously drifted. Their claws were curved sickles of black glacial ice that gouged deep, frozen furrows into the granite floor, and their jaws snapped with the sound of iron bear traps.

The four beasts hit the floor in a coordinated pack dive, immediately scattering the confused perimeter guards like wooden pins.

One wolf lunged toward the Gremory box, where Kiba and Koneko barely managed to deflect its icy claws with their combined weight. Kiba's Holy-Demonic swords clashed against the beast's frozen hide with showers of white sparks, while Koneko drove a senjutsu shockwave into its flank, forcing the creature to circle back with an enraged growl. A second wolf charged the Sitri student council position, forcing Sona and Tsubaki to erect three layers of water mirrors that shattered almost instantaneously under the beast's freezing mass.

Along the floor aisles, holy knights and devil warriors scrambled to establish a unified perimeter, but the freezing miasma numbed their reflexes, slowing their spellcasting circles to a crawl. The beasts moved with supernatural agility, leaping between stone pillars and leaving trails of black frost that froze the stone to absolute brittleness.

The largest and most vicious of the four—the alpha of the litter, bearing a jagged scar across its blind left eye—did not waste time with the ground combatants. Its predatory senses locked onto the elevated premier balcony on the eastern wall.

In that balcony sat Ravel Phenex and Asia Argento.

The alpha wolf coiled its powerful hindquarters, its black claws digging deep into the granite, and sprang with terrifying force.

It hurtled through the air like a black avalanche, its jaws wide, six-inch fangs of glacial ice glistening with god-slaying venom, aimed directly at the balcony rail where Asia and Ravel stood.

"Asia! Ravel!" Karlamine shouted, drawing the *Solar Edge* as Siris lunged forward with her meteoric greatsword, while Xuelan and Isla raised their basalt bucklers to absorb the impact. But the closing velocity of the beast was terrifyingly fast—a blur of arctic death traveling faster than mortal eyes could track.

Asia fell back against the balustrade, her green eyes wide with horror as the shadow of the falling monster engulfed her vision. She clutched her hands to her chest, whispering a desperate prayer as the freezing maw descended upon her.

Then, a blur of golden motion severed the cold air.

Riser Phenex did not issue an order. He did not draw a blade. He sprang from the edge of the premier box, his tailored black coat snapping in the arctic gale, his body a golden comet of absolute physical authority.

He met the alpha wolf in mid-air above the snow-covered aisle.

Placing himself directly between the monster and the balcony, Riser extended his bare hands into the freezing maw. His right palm clamped around the beast's upper snout, while his left fingers hooked like iron vices under the creature's lower jaw.

The impact sounded like two iron locomotives colliding at full speed.

The physical shockwave blasted the falling snow outward in a hundred-foot ring, shattering the granite floor beneath their boots. Riser's boots struck the stone, gouging two deep trenches through the flagstones as he absorbed the beast's downward momentum.

The wolf thrashed furiously, its god-slaying venom hissing against Riser's skin, its frozen claws tearing through the air inches from his chest. The black frost sought to bite into his flesh, but the moment the venom touched his palms, the Nirvana Crucible roared inside his chest, turning the toxic chill into fuel for the solar furnace.

Yet Riser's grip did not slip an inch. Standing rock-solid amidst the blizzard, his amber eyes burning with primordial solar fire, he held the snapping jaws of Fenrir's spawn locked wide open with his bare hands.
"""

# Write files and check
with open(os.path.join(CH_DIR, "chapter_078.md"), "w", encoding="utf-8") as f:
    f.write(ch78_text)
check(ch78_text, 78)

with open(os.path.join(CH_DIR, "chapter_099.md"), "w", encoding="utf-8") as f:
    f.write(ch99_text)
check(ch99_text, 99)
