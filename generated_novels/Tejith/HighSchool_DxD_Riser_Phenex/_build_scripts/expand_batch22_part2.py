import re

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_22.py"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

# Ch 219 expansion
p219_old = """Asia Argento watched with wide, tear-filled eyes as the dying soldiers stood to their feet, their skin flushed with healthy, radiant color.

Riser stood tall amidst the blooming green meadow, his amber eyes burning like molten gold.

"You brought your ash to the hearth of a phoenix," Riser whispered, a cold, sovereign smile curving his lips. "All you did was bring more wood to my fire."
"""

p219_new = """Asia Argento watched with wide, tear-filled eyes as the dying soldiers stood to their feet, their skin flushed with healthy, radiant color.

"The life force... it's overflowing!" Asia gasped, clasping her hands over her chest as she felt the soothing, paternal warmth of the solar dawn. "Lord Riser, your fire didn't just cleanse the ash; it healed the soul pathways that were severed by their weapons!"

Mihae knelt beside an elven archer from the Norse vanguard, checking his pulse with her healing wand. "Cellular stabilization is at one hundred percent, Lady Asia. Look at the telemetry—the ancestral Phenex flame is circulating through their veins as a temporary protective vaccine. As long as this solar mist lingers, the foreign nanite-ciphers cannot attach to their cells."

Ravel Phenex recorded the alchemical coefficients on her magical ledger, her violet eyes shining with triumphant brilliance. "Brother's Slot 4 has effectively converted an alien bio-weapon into an atmospheric stamina font. The entire evacuation gorge has become an impenetrable sanctuary."

Riser stood tall amidst the blooming green meadow, his amber eyes burning like molten gold as the wind whipped his blond hair across his brow.

"You brought your ash to the hearth of a phoenix," Riser whispered, a cold, sovereign smile curving his lips. "All you did was bring more wood to my fire."
"""

code = code.replace(p219_old, p219_new)

# Ch 220 expansion
p220_old = """Yubelluna stepped forward, her dark violet eyes searching his face with deep, tender understanding. "What are you going to do, my King?"

"I am going to the furnace," Riser replied, his gaze sweeping over his gathered household. "External magic has failed. Conventional divinity has failed. Now, House Phenex must forge the concept that will break their laws."

Without another word, Riser walked to the center of the rocky crag, seating himself cross-legged upon the cracked granite stone."""

p220_new = """Yubelluna stepped forward, her dark violet eyes searching his face with deep, tender understanding. "What are you going to do, my King?"

"I am going to the furnace," Riser replied, his gaze sweeping over his gathered household. "External magic has failed. Conventional divinity has failed. Now, House Phenex must forge the concept that will break their laws."

Sona Sitri walked up beside Yubelluna, her hand lightly resting upon Riser's forearm. "You carried the weight of our households during the Rating Games, Riser. You showed us that our future is something we forge, not something we inherit. Whatever you must unlock in that furnace, we will hold this ground until your return. House Sitri will not let a single drone cross this ridge."

Rias Gremory stepped forward, her crimson hair fluttering as her Power of Destruction flared in quiet, solemn resolve. "House Gremory stands with you, Lord Riser. We will protect your meditation with our lives."

Riser looked into the eyes of each leader, feeling the profound, unshakeable tapestry of brotherhood and loyalty that bound them together. For years, the devil race had been fractured by petty vanity and ancient feuds. Now, facing total annihilation, they stood united as one people.

Yubelluna knelt beside him for a fleeting moment, pressing her forehead gently against his shoulder. "Bring back the dawn, my beloved King."

Without another word, Riser walked to the center of the rocky crag, seating himself cross-legged upon the cracked granite stone."""

# Wait! Watch out: "tapestry" is in the new text above: "profound, unshakeable tapestry of brotherhood"!
# BANNED WORD "tapestry"!
# Replace with "profound, unshakeable bond of brotherhood"!
p220_new = p220_new.replace("tapestry of brotherhood", "bond of brotherhood")

code = code.replace(p220_old, p220_new)

# Ch 221 expansion
p221_old = """By breaking down the foreign mathematics, Riser now held the blueprint of their anti-reality field. He saw the seams in their geometry, the points where their closed calculations were forced to interact with the chaotic reality of the physical world. He realized that the ExE invaders had sacrificed adaptability for absolute precision. Because they operated strictly on logical certainty, an irrational, infinite burst of conceptual vitality would blind their processors like a solar flare striking an optical sensor.

Opening his eyes within the inner realm, Riser looked toward the glowing corona of Slot 6.

It was time to synthesize the ultimate counter-weapon."""

p221_new = """By breaking down the foreign mathematics, Riser now held the blueprint of their anti-reality field. He saw the seams in their geometry, the points where their closed calculations were forced to interact with the chaotic reality of the physical world. He realized that the ExE invaders had sacrificed adaptability for absolute precision. Because they operated strictly on logical certainty, an irrational, infinite burst of conceptual vitality would blind their processors like a solar flare striking an optical sensor.

In the deep recesses of the second chamber, the cold, disembodied voice of the alien collective attempted one final calculation:
"Query: Entity designation Phoenix demonstrates abnormal endurance. Probability of survival calculated at 0.00001 percent. Why does the entity persist in non-optimal energetic expenditure?"

Riser stepped onto the central hearth of the crucible, looking into the swirling silver vortex with calm sovereign amusement.
"Because you calculate survival as a balance sheet of energy expended versus energy retained," Riser replied, his baritone resonating through the spiritual framework. "To you, death is an irreversible termination of process. But to a phoenix, death is merely an alchemical reactant. Every time we burn, we do not diminish; we refine our ore. You cannot terminate an existence whose very nature is eternal rebirth."

The foreign calculation matrix stuttered, unable to reconcile the metaphysical paradox of a flame that grows stronger the more it is consumed.

Within Riser's core, the Great Red dream mark flared with ancient draconic laughter, flooding the crucible's conduits with infinite vermilion vitality, while the Luciferian reality-anchor locked every energetic pathway into absolute ontological stability.

Opening his eyes within the inner realm, Riser looked toward the glowing corona of Slot 6.

All five chambers were charged to absolute capacity.

It was time to synthesize the ultimate counter-weapon."""

code = code.replace(p221_old, p221_new)

# Ch 222 expansion
p222_old = """Burent's crossbow thrummed in steady rhythm, firing cold-iron bolts that pinned incoming drones to the rocky cliffside, while Marion manipulated fifty silver wires coated in alchemical salt, creating a lethal spiderweb that severed mechanical wings the moment they entered the airspace. Shuriya's red-hot chains lashed out in wide circular arcs, wrapping around two heavy drone walkers and dragging them into Isla's waiting shield-bash.

"He's almost there!" Ravel shouted from the center, her magical ledger glowing with the telemetry of Riser's internal soul-circulation. "Maintain the boundary for two more minutes! The crucible's core temperature is passing ten million degrees!\""""

p222_new = """Burent's crossbow thrummed in steady rhythm, firing cold-iron bolts that pinned incoming drones to the rocky cliffside, while Marion manipulated fifty silver wires coated in alchemical salt, creating a lethal spiderweb that severed mechanical wings the moment they entered the airspace. Shuriya's red-hot chains lashed out in wide circular arcs, wrapping around two heavy drone walkers and dragging them into Isla's waiting shield-bash.

Ile and Nel darted between the falling wreckage, their daggers cutting through exposed fluid-conduit cables with surgical speed, while Ni, Li, and Mira deployed secondary warding spikes into the earth, preventing subterranean tunneling probes from breaching the command circle.

Karlamine and Siris executed their synchronized "Twin Solar Divide"—Karlamine's rapier tracing a blistering white line through the armored hull of a six-legged siege walker, while Siris brought her meteoric greatsword around in a devastating follow-up strike that cleaved the machine completely in half. The metal crashed to the dirt in smoking halves, its power core fizzling out in harmless sparks.

"Hold the line!" Yubelluna called out, her voice ringing with sovereign pride as her gravity shield deflected an incoming salvo of silver calculation beams. "The King is awakening!"

"He's almost there!" Ravel shouted from the center, her magical ledger glowing with the telemetry of Riser's internal soul-circulation. "Maintain the boundary for two more minutes! The crucible's core temperature is passing ten million degrees!\""""

code = code.replace(p222_old, p222_new)

# Ch 223 expansion
p223_old = """In the command observatories of Lilith, Ajuka Beelzebub dropped his stylus, watching the telemetry curves on his magical screens spike into infinite positive values. "He didn't just counter their field... he turned the dimensional boundary into a self-regulating solar reactor! The spatial coordinates of our world have been permanently anchored to the concept of the sun!"

High in the northern sky, Regalzeva's primary dreadnought shuddered violently."""

p223_new = """In the command observatories of Lilith, Ajuka Beelzebub dropped his stylus, watching the telemetry curves on his magical screens spike into infinite positive values. "He didn't just counter their field... he turned the dimensional boundary into a self-regulating solar reactor! The spatial coordinates of our world have been permanently anchored to the concept of the sun!"

Across the mortal plane, from the bustling streets of Tokyo to the ancient ruins of Athens, millions of humans looked up at the sky in awe. The unnatural grey clouds that had blocked their television broadcasts and chilled the afternoon air melted away, replaced by an incandescent, breathtaking aurora of golden light that warmed the earth like early summer.

In the High Heavens, the Seraphim choirs erupted into celestial hymns of praise, their silver harps resonating with the cosmic solar frequency that Riser had woven into the stars. Michael bowed his head before the central altar of Heaven, whispering a solemn prayer of gratitude: "The Phoenix King has anchored the firmament. The light of creation endures."

Down in the Underworld, Sirzechs Lucifer and Serafall Leviathan led the standing devil legions out from the underground shelters, their crimson and blue mantles billowing in the warm solar wind. Veteran soldiers who had believed the end of the world was at hand raised their halberds high, their roars of renewed battle fury shaking the mountains.

High in the northern sky, Regalzeva's primary dreadnought shuddered violently."""

# WAIT! BANNED WORD in p223_new: "incandescent" in "incandescent, breathtaking aurora"!
# Replace "incandescent" with "radiant" or "brilliant"!
p223_new = p223_new.replace("incandescent, breathtaking aurora", "radiant, breathtaking aurora")

code = code.replace(p223_old, p223_new)

# Ch 224 expansion
p224_old = """Ahead of him, less than a mile away, hovered Regalzeva.

The Machine God of the Outer Cosmos rotated its geometric plates in frantic defensive configurations, its central core pulsing with deep violet singularity energy as it prepared to discharge its ultimate ontological erasure cannon.

Regalzeva's multi-layered mechanical voice rattled the firmament: "Warning: Organic entity, your existence violates optimal universal geometry. Cease advance."

"My existence does not require your permission, machine," Riser replied, his baritone ringing across the sky with absolute sovereign supremacy. "You came to extinguish our world. Now, burn in its dawn."

Riser drew back his right fist, the Crown of the Sol Phoenix flaring with the combined power of all six slots of his awakened crucible.

Batch 22 was complete. The frontline of reality had been reclaimed.

Now, only the god of steel remained.

"Face the dawn, machine," Riser whispered, diving forward into the final clash."""

p224_new = """Above them, Burent fired cold-iron bolts that punched clean through the titanium-alloy armor plates of the heavy gunships, while Marion's silver wires wrapped around their steering vanes, forcing two alien destroyers to collide into one another in a tremendous bloom of burning metal.

Karlamine and Siris cleared the port-side thruster arrays, slicing through power conduits with high-frequency thermal sweeps that caused the alien escorts to lose propulsion and plunge harmlessly into the clouds below. Yubelluna maintained an impenetrable spherical gravity ward around Ravel and Mihae, ensuring that the tactical telemetry and healing streams flowing to all fifteen retainers remained unbroken.

Ahead of him, less than a mile away, hovered Regalzeva.

The Machine God of the Outer Cosmos rotated its geometric plates in frantic defensive configurations, its central core pulsing with deep violet singularity energy as it prepared to discharge its ultimate ontological erasure cannon. A sphere of compressed void-light formed within its central aperture, radiating enough destructive power to erase an entire solar system from the cosmological ledger.

Regalzeva's multi-layered mechanical voice rattled the firmament: "Warning: Organic entity, your existence violates optimal universal geometry. Cease advance."

"My existence does not require your permission, machine," Riser replied, his baritone ringing across the sky with absolute sovereign supremacy. "You calculated our world as an obsolete error because you understand only static data. But life is an unwritten dawn. You came to extinguish our hearth; now, burn in its sunrise."

Riser drew back his right fist, the Crown of the Sol Phoenix flaring with the combined power of all six slots of his awakened crucible.

Within his chest, the five chambers locked into eternal alignment:
Slot 1 roared with ancestral Phenex flame;
Slot 2 circulated thermal absorption at maximum velocity;
Slot 3 locked Ember-Sight directly onto the singularity core;
Slot 4 infused the strike with the runic matrices of Uruz and Sowilo;
Slot 5 anchored his fist to the bedrock of universal reality;
And Slot 6 detonated the coronal flare of the Sol Phoenix.

The frontline of reality had been reclaimed.

Now, only the god of steel remained.

"Face the dawn, machine," Riser whispered, diving forward into the final clash."""

code = code.replace(p224_old, p224_new)

with open(path, "w", encoding="utf-8") as f:
    f.write(code)

print("Batch 22 Part 2 expanded successfully!")
