import re

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_22.py"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

# Ch 215 expansion
p215_old = """Riser stepped to the central war table, placing his hand upon the glowing map of creation.

"House Phenex takes the vanguard," Riser declared, his amber eyes burning with unyielding determination. "Let us see if their cold calculations can extinguish an immortal sun."
"""
p215_new = """Before departing the palace, Riser walked to the private inner chamber where Lord and Lady Phenex waited alongside his elder brothers.

Lady Phenex stepped forward, her graceful features pale with maternal anxiety, but her hands were steady as she placed them gently against Riser's chest, right over the spinning hearth of the Nirvana Crucible.
"You carry the life of our entire household on your shoulders, my son," she whispered, tears glistening in her eyes. "From the day you awakened your golden wings in the ancestral caldera, I knew your fire was different. Do not let this cold universe take your warmth."

Riser placed his warm hand over his mother's fingers, offering her a calm, reassuring smile. "A phoenix does not die in the winter, mother. We bring the spring. Stay within the deep sanctuary with father; when I return, the sky will belong to us."

Lord Phenex bowed his head with profound, unreserved pride. "Lead our people, Riser. House Phenex stands behind your dawn."

Descending into the grand courtyard, Riser inspected his fifteen retainers. Every piece stood in immaculate formation beneath the fluttering golden banner: Yubelluna at his right hand, Karlamine and Siris with their blades drawn, Isla and Xuelan anchoring the front, Ravel and Mihae managing the logistical communications, and the eight Pawns—Burent, Marion, Shuriya, Ile, Nel, Ni, Li, and Mira—standing tall with their runic armaments ready.

Riser stepped to the central war table, placing his hand upon the glowing map of creation.

"House Phenex takes the vanguard," Riser declared, his amber eyes burning with unyielding determination. "Let us see if their cold calculations can extinguish an immortal sun."
"""

code = code.replace(p215_old, p215_new)

# Ch 216 expansion
p216_old = """Riser turned to his eight Pawns: "Burent, Marion, Shuriya, deploy grounding lines across intersection three! Ile, Nel, Ni, Li, Mira, establish the physical perimeter! We do not yield an inch of this soil!"

Riser raised his right fist, the Crown of the Sol Phoenix igniting with brilliant, white-gold solar radiance."""

p216_new = """Riser turned to his eight Pawns: "Burent, Marion, Shuriya, deploy grounding lines across intersection three! Ile, Nel, Ni, Li, Mira, establish the physical perimeter! We do not yield an inch of this soil!"

The eight Pawns moved with clockwork coordination. Marion flicked her fingers, anchoring fifty high-tensile silver wires across the basalt gorge, creating a tension web designed to snare incoming low-altitude reconnaissance probes. Burent mounted her cold-iron crossbow upon a rocky outcrop, her scope calibrated to target mechanical propulsion joints, while Shuriya slung her red-hot chains across the choke point to intercept ground walkers.

Ile, Nel, Ni, Li, and Mira deployed heavy grounding rods into the granite bedrock, linking their demonic mana into Isla's runic matrix to form an unbreakable earthen bulwark.

High above, Ravel monitored the structural integrity of the canyon walls. "Brother, the spatial stress readings on the gorge are stabilizing! The runic anchors are holding the bedrock together despite their conceptual negation fields!"

Riser raised his right fist, the Crown of the Sol Phoenix igniting with brilliant, white-gold solar radiance."""

code = code.replace(p216_old, p216_new)

# Ch 217 expansion
p217_old = """"Damn it all!" Azazel cursed, slamming his wrench against the smoking chassis. "The machine god's field isn't absorbing the light; it's defining light as a non-reactive physical state! In its presence, light has zero energy!"

A cold, oppressive silence descended over the battlefield as the allied armies watched a primordial titan erased and an archangel's weapon dismantled in less than a minute."""

p217_new = """"Damn it all!" Azazel cursed, slamming his wrench against the smoking chassis. "The machine god's field isn't absorbing the light; it's defining light as a non-reactive physical state! In its presence, light has zero energy!"

Ajuka Beelzebub stepped forward, his green Keter Formula matrices glowing around his temples. "It is an axiomatic lockdown. Regalzeva's core operates on the fundamental assumption that organic life is an error state. By asserting that premise across a five-mile radius, its hull acts as an ontological absolute. To penetrate that hull, an attack must possess an ontological density greater than the foreign universe's base code."

"And standard spells lack that density because they are drawn from the surrounding environment," Riser noted, his eyes narrowing as he analyzed the shifting geometry of the machine god's hull. "A devil draws mana from the atmosphere; an angel draws holy light from the heavens. When Regalzeva poisons the atmosphere, their reservoir runs dry. But an internal fire—a hearth that generates its own fuel from immortal will—does not depend on the environment."

A cold, oppressive silence descended over the battlefield as the allied armies watched a primordial titan erased and an archangel's weapon dismantled in less than a minute."""

code = code.replace(p217_old, p217_new)

# Ch 218 expansion
p218_old = """Zeus and Odin were hauled back to the Phenex command ridge by medical squads, their divine robes torn and scorched. Zeus looked up at Riser, his ancient pride humbled by the sight of a young devil noble standing where gods had just fallen.

"Young devil..." Zeus rasped, clutching his bruised chest. "Our thunder could not pierce their veil. How do you intend to fight a creature that denies the very concept of the divine?"

"By not asking for its permission to exist, Lord Zeus," Riser replied, his amber eyes flaring with quiet fire as he looked out over the advancing armada. "You fought as gods expecting reverence. We fight as mortals who built our own fire from ash. The gods have fallen back. House Phenex advances!\""""

p218_new = """Zeus and Odin were hauled back to the Phenex command ridge by medical squads, their divine robes torn and scorched. Zeus looked up at Riser, his ancient pride humbled by the sight of a young devil noble standing where gods had just fallen.

"Young devil..." Zeus rasped, clutching his bruised chest. "Our thunder could not pierce their veil. How do you intend to fight a creature that denies the very concept of the divine?"

Odin leaned against his broken spear, spitting blood onto the gravel with a grim, gravelly laugh. "The boy understands what we forgot on our thrones, Zeus. In Asgard, the ancient skalds sang of the Twilight of the Gods—Ragnarok. They warned that when the beings from beyond the stars arrive, titles and golden thrones mean nothing. Only steel, bone, and stubborn will endure."

"By not asking for its permission to exist, Lord Zeus," Riser replied, his amber eyes flaring with quiet fire as he looked out over the advancing armada. "You fought as gods expecting reverence. We fight as mortals who built our own fire from ash. When you rely on the prayers of mortals to sustain your divinity, an enemy who does not pray leaves you powerless. But a warrior who earned his edge through sweat and blood answers only to his own hearth."

Karlamine stepped up to the Asgardian valkyrie captains who were tending to Odin's wounds, demonstrating the balanced stance of House Phenex. "Align your center of gravity, valkyries. Do not channel runic lightning into their hulls; use your spearheads to pierce their mechanical rotation joints. A machine cannot calculate an incoming blade if the wielder moves without magical intent."

The valkyrie captains nodded with fierce, renewed determination, wiping the blood from their silver cheekguards and reforming their spear lines behind the Phenex Knights.

Riser drew his ceremonial coat tight around his shoulders. "The gods have fallen back. House Phenex advances!\""""

code = code.replace(p218_old, p218_new)

with open(path, "w", encoding="utf-8") as f:
    f.write(code)

print("Batch 22 Part 1 expanded successfully!")
