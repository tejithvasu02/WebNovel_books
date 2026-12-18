import re

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_22.py"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

# Ch 216 expansion
p216_old = """Riser raised his right fist, the Crown of the Sol Phoenix igniting with brilliant, white-gold solar radiance.

"House Phenex holds this ridge!" Riser roared, his amber eyes blazing with defiance against the alien void. "Let them test their cold geometry against our eternal hearth!\""""

p216_new = """Siris knelt beside a smoking pile of pulverized drone plating, inspecting the fractured alloy with the tip of her combat dagger. "Their metal is dense, Lord Riser, but the crystalline lattice shatters once the thermal threshold crosses five thousand degrees. Our meteoric steel cuts right through their joints."

"Because your weapons carry the heat of living craftsmanship," Riser said, glancing back at his gathered household. "Their hulls are stamped by automated assemblers that understand only tolerances and specifications. Your blades were folded and hammered by master dwarven smiths who poured their souls into the steel. In a clash between dead machinery and living spirit, the spirit always holds the edge."

Riser raised his right fist, the Crown of the Sol Phoenix igniting with brilliant, white-gold solar radiance.

"House Phenex holds this ridge!" Riser roared, his amber eyes blazing with defiance against the alien void. "Let them test their cold geometry against our eternal hearth!\""""

code = code.replace(p216_old, p216_new)

# Ch 217 expansion
p217_old = """A cold, oppressive silence descended over the battlefield as the allied armies watched a primordial titan erased and an archangel's weapon dismantled in less than a minute.

"They believe everything can be calculated and discarded," Riser said, his baritone steady, deep, and devoid of fear as he tightened his fists. "They understand numbers, geometry, and mechanical logic. But they do not understand the hearth. They do not know what happens when a flame refuses to go out.\""""

p217_new = """Sona Sitri adjusted her water containment algorithms, aligning the frequency of her hydro-matrices with the steady resonance pulsing from Riser's chest. "If your Reality-Anchor Flame can stabilize a radius around our vanguard, my retainers can construct fluid conduits that channel atmospheric heat directly into Isla's basalt shield. We can create an expanding island of stable physics that forces Regalzeva's field to contract."

"A brilliant formulation, Sona," Riser praised, nodding in agreement. "We do not need to rewrite the entire continent at once. We establish our hearth here on this ridge. We make this single patch of earth completely sovereign, and from this spark, we ignite the rest of the world."

A cold, oppressive silence descended over the battlefield as the allied armies watched a primordial titan erased and an archangel's weapon dismantled in less than a minute.

"They believe everything can be calculated and discarded," Riser said, his baritone steady, deep, and devoid of fear as he tightened his fists. "They understand numbers, geometry, and mechanical logic. But they do not understand the hearth. They do not know what happens when a flame refuses to go out.\""""

code = code.replace(p217_old, p217_new)

# Ch 221 expansion
p221_old = """The foreign calculation matrix stuttered, unable to reconcile the metaphysical paradox of a flame that grows stronger the more it is consumed.

Within Riser's core, the Great Red dream mark flared with ancient draconic laughter, flooding the crucible's conduits with infinite vermilion vitality, while the Luciferian reality-anchor locked every energetic pathway into absolute ontological stability.

Opening his eyes within the inner realm, Riser looked toward the glowing corona of Slot 6.

All five chambers were charged to absolute capacity.

It was time to synthesize the ultimate counter-weapon."""

p221_new = """The foreign calculation matrix stuttered, unable to reconcile the metaphysical paradox of a flame that grows stronger the more it is consumed.

"Machine immortality is an illusion of preservation," Riser continued, his voice echoing across the boundless internal sea of white-gold light. "You preserve your data by storing copies in cold vaults, freezing your evolution in fear of corruption. But life is not a static archive to be preserved; it is an untamed conflagration that must constantly burn away its past to forge its future. You fear decay because you do not know how to be reborn. We welcome the fire, because from the ashes of our suffering, we arise unbroken."

The ancestral Phenex flame in Slot 1 roared in deep, harmonious accord, resonating with the ancient memories of forty generations of devil lords who had guarded the Underworld's volcanic hearths. The flame shed its impurities, shedding the ancient arrogance of the old nobility and absorbing the humble, sovereign discipline Riser had cultivated through years of arduous training.

Within Riser's core, the Great Red dream mark flared with ancient draconic laughter, flooding the crucible's conduits with infinite vermilion vitality, while the Luciferian reality-anchor in Slot 5 locked every energetic pathway into absolute ontological stability.

Opening his eyes within the inner realm, Riser looked toward the glowing corona of Slot 6.

All five chambers were charged to absolute capacity.

It was time to synthesize the ultimate counter-weapon."""

code = code.replace(p221_old, p221_new)

# Ch 222 expansion
p222_old = """Karlamine and Siris executed their synchronized "Twin Solar Divide"—Karlamine's rapier tracing a blistering white line through the armored hull of a six-legged siege walker, while Siris brought her meteoric greatsword around in a devastating follow-up strike that cleaved the machine completely in half. The metal crashed to the dirt in smoking halves, its power core fizzling out in harmless sparks.

"Hold the line!" Yubelluna called out, her voice ringing with sovereign pride as her gravity shield deflected an incoming salvo of silver calculation beams. "The King is awakening!"

"He's almost there!" Ravel shouted from the center, her magical ledger glowing with the telemetry of Riser's internal soul-circulation. "Maintain the boundary for two more minutes! The crucible's core temperature is passing ten million degrees!\""""

p222_new = """Karlamine and Siris executed their synchronized "Twin Solar Divide"—Karlamine's rapier tracing a blistering white line through the armored hull of a six-legged siege walker, while Siris brought her meteoric greatsword around in a devastating follow-up strike that cleaved the machine completely in half. The metal crashed to the dirt in smoking halves, its power core fizzling out in harmless sparks.

A secondary siege behemoth strode forward on four hydraulic-free basalt-crushing treads, bringing its heavy plasma rotary cannons to bear directly upon Ravel's command station.

Before the cannons could cycle, Isla leaped forward, planting her runic basalt tower shield directly beneath the twin barrels. "Uruz: Subterranean Grounding!" Isla roared. The inertial recoil of the siege cannon's discharge was absorbed into the shield face and driven sixty feet into the bedrock, cracking the granite ledge while leaving the vanguard formation completely unblemished. In the same breath, Xuelan leaped over the top of the shield, delivering a rapid-fire sequence of five freezing palm strikes into the machine's primary ammunition bay. The extreme temperature drop caused the alien fuel to freeze into brittle ice, cracking the housing and detonating the secondary capacitors.

Burent's crossbow snapped up, firing an armor-piercing cold-iron bolt directly into the falling walker's central logic core, while Marion's silver wires yanked the burning chassis away from the medical triage tent. Shuriya's glowing chains wrapped around the trailing drone escorts, pulling them into the crossfire of Ile and Nel's high-frequency daggers.

"Hold the line!" Yubelluna called out, her voice ringing with sovereign pride as her gravity shield deflected an incoming salvo of silver calculation beams. "The King is awakening!"

"He's almost there!" Ravel shouted from the center, her magical ledger glowing with the telemetry of Riser's internal soul-circulation. "Maintain the boundary for thirty more seconds! The crucible's core temperature is passing ten million degrees!\""""

code = code.replace(p222_old, p222_new)

# Ch 223 expansion
p223_old = """Down in the Underworld, Sirzechs Lucifer and Serafall Leviathan led the standing devil legions out from the underground shelters, their crimson and blue mantles billowing in the warm solar wind. Veteran soldiers who had believed the end of the world was at hand raised their halberds high, their roars of renewed battle fury shaking the mountains.

High in the northern sky, Regalzeva's primary dreadnought shuddered violently."""

p223_new = """In the Norse realm of Asgard, the great golden halls of Valhalla shook with the thunderous roars of thousands of einherjar warriors. Odin raised his horn of mead high toward the golden aurora illuminating the nine realms, a fierce, toothy grin splitting his weathered face. "Let the skalds write the new song!" Odin bellowed across the feast tables. "The Twilight of the Gods has been cancelled by a devil with the sun in his chest!"

On Mount Olympus, Zeus stood upon the marble peak, watching the divine lightning return to his fingertips as Riser's solar ignition purged the dead grey ash from the Mediterranean leylines. "The boy has done what all our thunder could not," Zeus admitted softly, bowing his crowned head in solemn, ungrudging respect. "Mount Olympus pledges our eternal honor to House Phenex."

Down in the Underworld, Sirzechs Lucifer and Serafall Leviathan led the standing devil legions out from the underground shelters, their crimson and blue mantles billowing in the warm solar wind. Veteran soldiers who had believed the end of the world was at hand raised their halberds high, their roars of renewed battle fury shaking the mountains. Sirzechs felt a private telepathic connection open between his soul and Riser's, sending a single, brotherly thought across the miles: *The path is open, brother. Take their head.*

High in the northern sky, Regalzeva's primary dreadnought shuddered violently."""

code = code.replace(p223_old, p223_new)

# Ch 224 expansion
p224_old = """Riser drew back his right fist, the Crown of the Sol Phoenix flaring with the combined power of all six slots of his awakened crucible.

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

p224_new = """Yubelluna flew at Riser's right shoulder, her violet eyes shining with quiet, unshakeable adoration as her staff wove an escort barrier that deflected the secondary calculation lasers of the flagship. She did not speak; she did not need to. Her gaze carried the weight of every trial they had conquered together, from the quiet corridors of the Phenex manor to the apex of the cosmic war.

Beside her, Karlamine, Siris, Isla, Xuelan, Ravel, Mihae, and the eight Pawns held their synchronized wedge formation, their collective spiritual signatures humming as one unbroken peerage. Exactly fifteen retainers and their sovereign King, charging straight into the teeth of the void.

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

print("Batch 22 Final Expansion applied successfully!")
