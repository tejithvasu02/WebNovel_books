# build_phenex_ch06_10.py
import os
import re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
os.makedirs(CH_DIR, exist_ok=True)

BANNED_PHRASES = [
    "massive", "colossal", "kinetic", "concussive", "pneumatic", "hydraulic",
    "titanic", "suffocating", "fathomless", "abyss", "incandescent", "vulcanized",
    "palpable", "tapestry", "symphony", "testament", "kaleidoscope", "undeniable",
    "unspoken", "unbidden", "supersonic", "thermonuclear", "microscopic", "monomolecular",
    "shiver down", "breath he didn't know", "breath she didn't know", "copper-smelling",
    "scent of ozone", "primal terror", "stark reminder", "in that moment",
    "silence was deafening", "little did he know", "dance of shadows"
]

chapters = {}

chapters[6] = ("A Ledger of Tempered Steel", """# Chapter 6: A Ledger of Tempered Steel

The private solar on the second floor smelled of cedar wax and dried lavender. 

Through the tall arched windows, the violet afternoon light of the Underworld fell across the polished floorboards, illuminating an expansive drafting table covered in mechanical blueprints, metallurgical sketches, and opened ledgers. Outside, across the terraced courtyards of the Phenex estate, the jagged basalt crags of the southern mountains rose like dark teeth against an ash-tinted sky.

Ravel sat behind the cedar table with three thick volumes stacked near her elbow. Her blonde hair, meticulously curled into two elaborate drills, was pinned back with small tortoiseshell combs to prevent the curls from dragging across wet ink. A pair of brass-rimmed reading glasses rested on the bridge of her small nose. Though only twelve by the calendar of the Great Houses, her shoulders bore the rigid, unyielding discipline of a seasoned quartermaster.

"The Clan smiths in the western foundries sent back their initial estimates," Ravel said, her quill scratching a series of neat numbers into the margin of a requisition scroll. "Procuring three hundred pounds of porous volcanic basalt from the lower caldera flues will cost four hundred thousand devil marks. Folding that mineral into high-carbon iron requires seven distinct heating cycles under constant magical pressure. If we outfit Karlamine and Siris first, we will drain half your quarterly allowance before the first week of the month ends."

Riser stood on the other side of the drafting table, leaning his knuckles against the ironwood surface as he studied the cross-section of a devil's rapier. He wore a simple black tunic with silver fastenings at the collar, having discarded the heavy embroidered mantle he usually wore to impress lesser nobles.

"Spend it," Riser said, his tone casual and absolute. "An allowance sitting in a vault does not turn aside an enemy's edge. What did the forgemaster say about the heat threshold?"

Ravel turned the page, her blue eyes narrowing as she scanned the smith's notes. "Master Vulcanus claims standard charcoal pits cannot reach the thermal intensity needed to bond pulverized basalt to cold-hammered steel. He insists that only pure hellfire or dragon breath can sustain the required heat for forty minutes without cracking the billet. He advised us to abandon the project and purchase standard enchanted silver-nickel blades from the Glasya-Labolas merchants instead."

Riser tapped the sketch of the rapier hilt with a pale index finger. "The Glasya-Labolas merchants sell parade swords meant for dueling clubs, not battlefields. If Karlamine pours her full aura into silver-nickel during an intense clash, the core metal softens within three exchanges. I'll provide the heat for the forge myself."

Ravel's hand froze. The quill hovered above the parchment, a round drop of black ink trembling on the steel nib. She slowly looked up, staring at him over the rims of her glasses.

"You?" she asked, her voice cracking slightly before settling into sharp disbelief. "Brother, noble heirs of the Seventy-Two Pillars do not swing sledges in a soot pit. If Father hears that the heir of House Phenex is pumping bellows like an unranked apprentice, he will bellow until the roof beams shake."

"Father will drink half a flagon of volcanic whiskey and tell every lord in the capital that his son discovered a superior way to temper war-steel," Riser replied, dry amusement tugging at the corner of his mouth. "The patriarch values power and reputation above all else. If Karlamine's sword snaps during the Rating Game against the Gremory peerage, the entire Underworld will laugh at us for buying parade toys from merchants. Come with me to the armory courtyard."

Ravel sighed, blowing lightly on the wet ink before setting her quill into its bronze stand. She removed her glasses, placed them in a velvet-lined case, and smoothed the pleats of her ruffled violet dress. "If you ruin another pair of leather boots, I am deducting it from your wine cellar budget."

They walked out of the solar and moved down the winding stone corridor, their footfalls muffled by thick runner rugs woven from mountain goat wool. Servants paused along the walls, bowing low as they passed, their expressions carefully neutral. In the past, Riser would have ignored them or tossed casual insults about their speed. Today, he walked with a steady, measured stride, his posture relaxed yet alert, taking note of the window guards and the structural thickness of the exterior masonry.

The southern courtyard was open to the cool air, ringed by a covered colonnade where weapon racks stood under heavy oilcloth tarpaulins. At the center of the flagstones, Karlamine and Siris were already engaged in a slow, technical sparring routine. 

Karlamine moved with the fluid grace of a highborn duelist. Her blonde ponytail whipped through the air as she extended her silver rapier in a lightning-quick thrust, her white tunic pristine despite the dust. Facing her, Siris held a broad iron practice sword with both hands, her muscular arms bracing as she parried the lighter weapon with a dull clang of steel on steel. Siris was half a head taller, her broad shoulders and dark skin giving her the presence of a mountain fortress.

"Halt," Riser called out as he reached the edge of the flagstones.

Both Knights froze mid-motion, immediately lowering their guards and turning toward him. They stepped into line and dropped to one knee, fists pressed against the flagstones in the traditional salute of a Phenex retainer.

"My King," Karlamine said, her grey eyes rising to meet his. "We were drilling the second response pattern as requested."

"Rise," Riser said, gesturing with two fingers. "Show me your blade, Karlamine."

Karlamine stood, drawing her rapier and presenting the hilt to him across both palms. Riser took the weapon by the leather-wrapped grip. The balance was respectable, light in the hand, but as he ran his thumb along the fuller, he felt the delicate silver inlays that traced the clan's bird crest.

He channelled a tiny thread of demonic flame into the pommel—no thicker than a match head. The silver filigree flashed bright red, but beneath his fingers, the steel gave off a faint, discordant hum. The blade did not conduct the heat; it absorbed it into the core, the metal expanding tiny, imperceptible fractions that weakened its structural rigidity.

"Just as I thought," Riser said, tossing the rapier back to Karlamine, who caught it cleanly by the hilt. "Fine craftsmanship for slicing through linen shirts in an exhibition match. Against an armored Rook or a devil wielding holy steel, three heavy impacts will warp the tang."

Karlamine looked down at her weapon, her jaw tightening. "It was forged in the capital, my lord. The master smith swore it would hold against three circles of demonic mana."

"He swore that because he wanted twenty thousand marks from our steward," Riser said bluntly. "In two months, you will be facing Kiba Yuuto. He carries high-speed holy-demonic sword techniques. If you meet his edge with decorative silver, you will be fighting with a broken hilt inside two minutes."

Siris stepped forward, resting the flat of her heavy practice blade on her shoulder. "Lord Riser, what steel can withstand that kind of friction without adding twenty pounds of dead iron?"

"Volcanic basalt fused into carbon steel," Riser answered, turning his eyes toward the smoking peaks on the horizon. "A porous mineral that drinks fire instead of bleeding it into the air. When you push your aura into the hilt, the metal will lock the heat into its crystalline matrix, sharpening your edge instead of dulling it."

Ravel stood by the courtyard archway, clutching her ledger against her chest. "The Clan records mention basalt-folded steel was used during the Great War, before the Evil Piece system was established. But without an elder dragon or an elemental forge, modern smiths cannot melt the mineral evenly."

"They don't have the Nirvana Crucible," Riser said quietly, stepping toward the courtyard gates. "Ravel, tell the stable masters to ready two black drakes. Siris, Karlamine, remain here and drill the Pawns on defensive rings. Tomorrow morning, we go to the western caldera."

Karlamine bowed deeply, her fingers gripping her old rapier with fresh resolve. "We will be ready, my King."

Riser turned away, feeling the quiet warmth within his chest pulse with steady purpose. The pieces on the board were beginning to find their true weight.""")

chapters[7] = ("The Volcanic Foundry", """# Chapter 7: The Volcanic Foundry

The heat inside the western district foundry rolled through the heavy timber doors like an open furnace draft.

Soot clung to the high stone rafters, blackening the iron pulleys that suspended clay crucibles above the smelting trenches. A dozen burly devils with soot-smeared shoulders and heavy leather aprons hauled on the iron chains of the bellows, their muscles shining with sweat beneath the orange glare of liquid metal. The air was thick with the scent of hot iron, sulfur gas, and wet sand.

At the central anvil stood Master Vulcanus. He was a broad, square-set devil with a thick grey beard braided into three iron rings, his lineage having served the House of Phenex as master armorers since the Great War. He rested a heavy iron hammer against the face of the anvil, squinting with obvious skepticism as Riser walked across the flagstones in a plain leather vest and rolled-up linen sleeves, accompanied by Ravel, who held a scented handkerchief against her nose.

"Lord Riser," Vulcanus grunted, inclining his head just enough to satisfy formal etiquette. "Lady Ravel sent word that you wanted basalt-folded steel. With respect, young master, it's foolishness. You can't bind mineral stone into high-carbon iron without the metal becoming brittle as dried biscuit under the sledge."

"You can't bind it because your coals burn too cold," Riser said, coming to a halt beside the white-hot smelting pit.

Vulcanus's beard bristled. "Too cold? These trenches burn at fourteen hundred degrees! We melt wyvern bone in these hearths, young lord!"

"Fourteen hundred is fine for horseshoe nails and decorative spears," Riser said calmly. He stepped onto the flagstones bordering the pit, looking down into the boiling orange ore. "Clear the trench and bring the basalt dust."

The surrounding smiths exchanged uneasy glances, looking to their master for direction. Vulcanus scowled, his thick hands tightening around his hammer handle as he stepped between Riser and the open hearth. 

"Young lord, this is no parlor game," Vulcanus growled, lowering his voice out of respect for Ravel's presence. "The heat from that trench will singe your eyebrows off. If you stumble into the slag, your regenerative blood will keep you alive while your skin melts off three times before we can haul you out with iron chains. Return to the manor and let me forge the blades with traditional tempered bronze."

Riser didn't raise his voice, nor did he adopt the petulant snarl of the old Riser. He simply met the veteran armorer's gaze with calm, immovable focus. 

"Master Vulcanus, your grandfather forged weapons for the Phenex vanguard when the Four Great Satans still walked the earth," Riser said, his voice cutting through the hiss of steam and the clank of chains. "Did he make excuses about heat thresholds when the fallen angels rained holy javelins down upon the front lines?"

The old smith flinched, his weathered jaw clenching tight. "That was the Great War. We had dragon blood and primordial covenants back then."

"We have House Phenex," Riser replied evenly. "Step aside."

He stepped directly before the iron-bound clay crucible filled with eighty pounds of glowing, semi-liquid ore. The radiant heat washed across his face like a desert wind, yet inside his chest, the Nirvana Crucible stirred. The dark stone hearth in his soul flared to life, its embers swirling in an eager, hungry vortex.

Riser reached out his bare hands.

"Brother, stop!" Ravel cried out from the doorway, her composure breaking.

"My lord, get back!" Vulcanus yelled, lunging forward with a pair of long iron tongs.

Riser's bare palms clamped directly onto the lip of the white-hot clay container.

A collective gasp echoed across the foundry floor. The smiths turned their faces away, bracing for the sickening smell of charred flesh and the agonized screams of an injured high noble. But there was no smoke, no peeling blisters. 

Beneath Riser's ribs, the Heat-Absorption Core opened wide. It drank the blistering thermal energy radiating from the glowing container like dry desert sand soaking up fresh water. The blistering heat around the rim did not burn his skin; it was siphoned through his palms, routed through his meridians, and pulled straight into the Nirvana Crucible. Instead of suffering damage, his demonic stamina surged, his reserves filling to the brim with recycled energy.

Within three heartbeats, the ambient air within two feet of his hands dropped noticeably in temperature. 

Riser drew a deep, steady breath. He focused his demonic aura down his forearms, releasing the Ancestral Phenex Flame.

It did not billow outward in an unruly crimson ball of fire. Guided by the Crucible's internal discipline, the fire concentrated into an intense, compressed mantle of bright gold. The golden aura wrapped around the glowing ore, penetrating deep into the molten core and driving the internal temperature of the crucible past two thousand two hundred degrees.

The orange liquid turned blinding white, humming with a high-pitched vibration that made the teeth in Vulcanus's jaw ache.

"Throw in the basalt powder," Riser commanded, his voice level and unshaken despite the staggering heat pouring through his arms.

Vulcanus froze, staring at Riser's smooth, unburned skin with wide, disbelieving eyes. Then, centuries of ingrained blacksmith discipline snapped him into action. "The powder, you half-wits! Dump the bucket now!"

Two burly apprentices hurried forward, dumping a wooden bucket of fine black volcanic powder directly into the white-hot metal. 

Riser's compressed golden flame seized the mineral dust instantly. The sheer thermal density forced the pulverized rock into the crystalline structure of the liquid steel, burning away every trace of silicate slag while locking the volcanic resonance into the iron lattice. The molten alloy hissed, throwing off small showers of violet sparks, before settling into a smooth, iridescent fluid that pulsed with a deep crimson undertone.

"Bring the second ingot of carbon iron," Riser ordered, keeping the temperature locked at the apex.

Vulcanus himself hauled the heavy ingot with his tongs, dropping it into the mixture. Riser held the heat for twelve unbroken minutes, sweating lightly, his jaw clenched as he regulated the thermal flow between his spiritual hearth and his physical hands. The heat was immense, but the Crucible held firm, digesting the strain and converting it into tempered resilience.

"Pour it into the molds," Riser said at last, releasing his grip on the container and stepping back. 

He shook his hands once; his skin was pale, unmarked, and glowing with faint golden embers that quickly faded back into his flesh.

Vulcanus and his three senior smiths hauled the clay crucible with long iron tongs, pouring the glowing metal into two prepared sand molds on the floor. One mold was shaped for Karlamine's slender rapier; the other was a broad five-foot channel for Siris's greatsword. As the dark, crimson-tinted steel filled the channels, cooling into a smooth, black-red sheen, the old master dropped his tongs and sank onto the edge of an anvil, staring at Riser.

"That's not ordinary devil fire," Vulcanus breathed, wiping soot from his brow with trembling fingers. "That's primordial metallurgy. I haven't seen a flame burn with that kind of density since my grandfather's time. The grain on that steel... it will hold five times the mana of high-grade Damascus."

"Make sure the rapier's balance rests three ounces forward of the crossguard," Riser told him, turning toward the foundry doors where Ravel stood in stunned silence. "And temper Siris's blade with mountain oil. We test them in the yard at dawn."

Vulcanus stood up, bowing from the waist with deep, genuine respect. "It will be done, Lord Riser. By sunrise, your Knights will hold steel worthy of kings."

Riser walked out into the cool caldera air, feeling the Heat-Absorption Core settle quietly within his chest. The first tool had been forged.""")

chapters[8] = ("Sparring in the Sulfur Pit", """# Chapter 8: Sparring in the Sulfur Pit

The morning air in the lower training amphitheater smelled of damp sand and ground sulfur.

A perimeter of dark basalt pillars enclosed the arena, carved with suppression runes to keep the sound of clashing weapons and bursting mana from echoing across the residential quarters. Fourteen retainers stood along the eastern wall, their attention locked onto the center of the ring. Even the twin chainsaw-wielding Pawns, Ile and Nel, had quieted their usual bickering, standing shoulder to shoulder with their eyes wide.

Karlamine stood in the center of the sand, holding her newly delivered rapier before her, turning the weapon in slow, deliberate arcs. The blade was darker than ordinary steel, shot through with a fine crimson grain that resembled cooling magma frozen inside obsidian.

"The balance is remarkable," Karlamine murmured, her grey eyes reflecting the dull sheen of the metal. "It carries more mass than my old blade, but when I push my demonic aura into the hilt, the metal doesn't push back. It drinks the heat and hums."

"It was forged to conduct your fire rather than resist it," Riser said, standing twenty paces away in a plain shirt and leather breeches, his arms hanging loosely at his sides. "Now let us see if your wrists can handle the weight. Siris, step in with her."

Siris grunted, lifting her broad greatsword from the weapon rack. The tall, heavily muscled Knight adjusted the leather straps of her cuirass and moved to Karlamine's flank, her five-foot weapon held in a low, two-handed guard. The blade looked like a slab of dark volcanic glass, heavy enough to crush an ox with a single blow.

"Both of us at once?" Siris asked, her deep voice carrying a note of caution. "Lord Riser, you aren't wearing armor. Even with your regeneration, a solid cleave from this steel—"

"If you waste another breath worrying about my skin, I'll have Xuelan throw you both into the caldera flues," Riser said flatly. "Draw your guard and attack."

Siris did not hesitate a second time. She exhaled a sharp breath, her boots kicking up sprays of damp sand as she swept her five-foot greatsword in a wide horizontal arc meant to force Riser to retreat. The broad steel whistled through the air with enough force to cleave a stone pillar.

Riser didn't step back. He stepped forward.

With a smooth, sliding pivot of his left boot, Riser moved inside the sword's lethal radius, entering the narrow pocket of air between Siris's hands and the blade's fulcrum. His left palm slapped the flat of her blade near the crossguard, deadening the forward momentum and sending the heavy tip plunging deeply into the sand.

Before Siris could wrench the heavy steel free, Karlamine struck.

The blonde Knight moved with blinding speed, her rapier darting forward like a striking serpent, aimed dead center at Riser's exposed ribs. The crimson grain along the blade flared with bright red heat, hissing against the cool morning air.

Riser shifted his torso half an inch to the right. The narrow steel whistled past his linen shirt, grazing the fabric without drawing blood. 

His right hand snapped out. Rather than grabbing the blade, his palm caught the back of Karlamine's wrist, using a sharp, downward lever to break her attacking angle. In the same fluid breath, his right shoulder drove firmly into Siris's chest plate, using the larger knight's forward momentum to knock her off balance just as she managed to dislodge her buried greatsword.

Both Knights tumbled into the sand in a cloud of grey dust.

They rolled to their feet immediately, blades raised, their breathing fast and ragged. Neither had landed a scratch, but their eyes were burning with intense, professional focus.

"Better," Riser said, stepping back and brushing a speck of grit from his knuckles. "Karlamine, your recovery was sharp. You didn't drop your shoulder that time. Siris, you overcommitted on the opening swing, but you kept your feet under your hips. Take two minutes of water, then run the sequence again."

Karlamine sheathed her weapon with a crisp metallic snap, bowing from the waist. "Yes, my King."

Along the eastern wall, Xuelan stepped forward. The Rook was dressed in loose black trousers and wraps around her fists, her sharp, almond eyes studying Riser with intense interest. "Lord Riser, your movements are different. In the past, you relied entirely on broad flame blasts to push opponents away. You never closed the distance on foot."

"Broad flame blasts waste mana and give skilled swordsmen time to read the trajectory," Riser said, taking a sip from a clay water jug handed to him by Ravel. "Against high-speed opponents, every inch of wasted motion is an invitation to be decapitated. When the Rating Game begins, Rias Gremory will rely on Kiba Yuuto to harass our perimeter while Akeno rains lightning from above. If our Knights cannot pin their vanguard in close quarters, we lose control of the field."

Siris wiped sweat from her forehead with the back of her leather gauntlet, leaning on the pommel of her greatsword. "The weight of this blade feels natural now, my lord. When I strike the sand, the shock doesn't travel up my elbows. The basalt core absorbs the vibration."

"That is because the steel is alive," Riser said. "It shares your resonance. Treat it as an extension of your demonic core, not a piece of iron you bought at a shop."

He looked toward the rest of his peerage. In the corner of the arena, Mihae was already preparing herbal poultices and cooling salves, while Ravel made notes in her ledger. The twin Pawns, Ile and Nel, were mimicking Siris's footwork with wooden sticks, their playful banter replaced by earnest concentration.

"Ravel," Riser called out.

"Yes, Brother?" the small Bishop answered, looking up from her parchment.

"Schedule afternoon sparring for Xuelan and Isla. We need to test the defensive threshold of the Rook armor before we begin forging their gauntlets."

"Understood," Ravel said, her pen moving briskly. "I have already requisitioned forty pounds of dense slate from the northern quarries for the impact testing."

Riser nodded in approval. He turned back to Karlamine and Siris, raising both hands in a ready stance. "Rest is over. Show me the third cross-slash pattern, and this time, do not hesitate when you close the distance."

The two Knights raised their weapons, their eyes bright with determination, and charged once more into the swirling dust.""")

chapters[9] = ("The Queen's Confession", """# Chapter 9: The Queen's Confession

Night fell over the southern reaches of the Underworld, cloaking the Phenex palace in deep violet shadows.

In the high courtyard gardens, the sulfur-lilies opened their pale petals to the cool evening breeze, giving off a faint, sweet aroma that mingled with the dry mineral scent of the mountain stone. From the stone terrace, the distant lights of Lilith flickered like a scattered constellation of amber stars across the dark valley floor.

Riser leaned his forearms against the carved marble balustrade, watching the gentle drift of smoke from the estate's eastern flues. He wore a loose silk shirt open at the throat, the cool mountain air refreshing against his skin. Within his chest, the Nirvana Crucible hummed at a low, steady idle, digesting the ambient heat absorbed during the morning's intense sparring sessions.

A soft rustle of silk announced her arrival before her footstep touched the flagstones.

Yubelluna stepped out onto the terrace carrying a silver tray with a single crystal flagon of chilled pomegranate wine and two slender goblets. She had let her dark violet hair down from its usual formal pins, the long strands cascading over the dark blue fabric of her gown. Her expression was serene, yet behind her dark eyes lingered the quiet vigilance that made her an exceptional Queen.

"The courtyard is quiet tonight, my lord," she said softly, setting the tray upon a low stone table beside him. "The Knights have finally retired to their quarters. Master Vulcanus sent word that the basalt gauntlets for Xuelan will be ready for preliminary fitting before noon tomorrow."

"Good," Riser said, not turning his gaze from the valley. "Vulcanus works fast when his pride is challenged. Pour a glass, Yubelluna."

She filled both crystal goblets with practiced ease, offering one to him with two hands before taking her place half a step behind his right shoulder. She did not drink immediately, waiting for him to take the first sip.

Riser tasted the tart, cold wine, feeling the cool liquid contrast pleasantly with the internal warmth thrumming beneath his ribs. "You were quiet during the afternoon drills."

Yubelluna's fingers tightened slightly around the stem of her glass. "I was observing, my lord."

"And what did your observations tell you?"

She hesitated for a brief second—a rare display of uncertainty for a woman renowned for her ruthless bombarding spells in the Rating Game arena. She stepped up to the balustrade, leaning beside him as the violet night wind stirred her hair.

"It tells me that you are preparing for a war, not a game," she said quietly, her voice barely louder than the rustle of the lilies. "In all the years I have served as your Queen, you have never stepped into the foundry soot. You have never corrected Siris's footwork or tested Karlamine's blade with your bare hands. You treated our peerage as an extension of your noble prestige—a beautiful entourage to display at banquets in Lilith."

Riser turned his head, studying her composed profile in the moonlight. "Does that frighten you?"

"No," she answered immediately, meeting his eyes without flinching. "It terrifies me in a different way. When you were arrogant and careless, I knew my role. I was the shield that cleaned up your messes and the executioner who blasted your critics into ash before they could challenge your honor. I took pride in that burden because it kept our house whole."

She set her goblet down onto the stone balustrade, turning fully toward him. 

"Now, you stand before us like an ancient warlord from the Great War. You anticipate the Gremory peerage's tactics before they have even assembled in Kuoh. You forge weapons that defy modern magic, and you treat every single Pawn as if their survival matters more than your pride. The retainers look at you with awe, my lord. But I find myself wondering... who are you fighting against in your mind? Is Rias Gremory truly so dangerous that you must remake our entire clan from the marrow out?"

Riser listened in silence. He did not dismiss her question, nor did he hide behind mocking laughter. He respected Yubelluna too much to offer her cheap platitudes.

"Rias Gremory is not the danger," Riser said, his voice low and steady. "She is a spoiled princess clinging to romantic ideals because she has never known real loss. Her brother is the Lucifer; her peerage is protected by the entire reformist faction. She can afford to make mistakes. We cannot."

He stepped closer, placing a hand gently upon her shoulder. Through the silk of her dress, he could feel the slight tension in her muscles ease at his touch.

"The world is changing, Yubelluna. The peace between the Three Factions is brittle glass held together by treaties that will shatter the moment a single rogue element strikes. Fallen angels are already stirring near Kuoh. Ancient factions are moving in the dark. If we enter the coming era as arrogant nobles relying on cheap regeneration, we will be swept away like dry chaff."

He looked deep into her eyes. "I do not want an entourage of decorative trophies. I want retainers who can stand beside me against gods and dragons and emerge unbroken. And I need my Queen to be the sharpest mind on the field, not my cleanup crew."

Yubelluna stared at him, her lips parting slightly. For years, she had carried the silent weight of his past vanity, absorbing the whispers of the high nobility with a polite smile while burning with quiet frustration. To hear him speak with such clarity, acknowledging her worth not just as a piece on a board, but as his true second-in-command, struck something deep within her soul.

She lowered her head, dropping to one knee before him on the cold marble flagstones.

"My life belongs to House Phenex," Yubelluna whispered, her voice thick with fierce, unshakeable devotion. "And my heart belongs to my King. Whatever war you see coming, Lord Riser, I will burn the path clear before you."

Riser smiled faintly, reaching down to take her hand and lift her back to her feet. "Stand, Yubelluna. My Queen kneels to no one—not even to me. Tomorrow, I want to inspect your bombarding spell matrices. We have mana leaks to seal before we cross into the human world."

Yubelluna took up her wine goblet once more, her smile bright and dangerous in the pale moonlight. "As you command, my King.""")

chapters[10] = ("Ember-Sight Awoken", """# Chapter 10: Ember-Sight Awoken

Midnight wrapped the Phenex estate in heavy, unbroken silence.

High above the central palace, at the apex of the eastern observation spire, Riser sat cross-legged upon a round platform of bare black basalt. The platform was open to the sky on all sides, suspended four hundred feet above the jagged mountain slopes. Below him, the palace grounds spread out like an expansive fortress of dark stone, its courtyards illuminated by the faint glow of sulfur lamps.

The wind at this altitude was bitter and dry, carrying the scent of volcanic ash and cold mountain stone. Riser wore only loose training trousers, his bare chest exposed to the chill. Yet his pale skin was neither cold nor shivering. A faint golden vapor drifted from his shoulders, rising into the night sky before dispersing into the thin air.

Inside his spiritual core, the Nirvana Crucible stood at the center of his soul.

The stone hearth was glowing with a rich, molten amber. Two slots were already active and harmonized: the *Ancestral Phenex Flame*, anchoring his cellular regeneration and base pyromancy; and the *Heat-Absorption Core*, which had greedily stored the immense thermal energy absorbed from the foundry trenches and the afternoon sparring.

Now, Riser focused his willpower inward, initiating the arduous discipline of Flame Tempering.

Most modern devils cultivated demonic power by expanding the volume of their aura—stretching their reserves wider until they could summon larger fireballs or broader destructive fields. It was the brute-force philosophy of the contemporary Underworld, born from centuries of comfortable peace under the Evil Piece system. The Nirvana Crucible operated on the opposite principle: pure, relentless compression.

Riser drew a slow, measured breath through his nose. He seized the broad pool of demonic power resting within his meridians and forced it inward, driving the energy straight into the mouth of the stone hearth.

The Crucible flared. The internal pressure began grinding away the spiritual impurities within his demonic aura—the erratic fluctuations caused by emotional turbulence, vanity, and undisciplined habits inherited from the original Riser. It felt as if a heavy iron roller were pressing down upon his spiritual veins, squeezing the channels until his pulse throbbed with hot intensity behind his temples.

He did not fight the discomfort. He leaned into it, maintaining a calm, rhythmic breathing pattern, letting his heartbeat slow until each pulse felt deliberate and heavy.

*Burn away the excess. Temper the core.*

Minutes stretched into an hour. The golden vapor rising from his skin grew denser, shifting from a light mist into a shimmering aura of concentrated thermal energy. The Heat-Absorption Core began releasing its stored reserves, feeding the compressed flame with pure, refined heat. The ancient Phenex lords had understood this truth during the brutal clashes of the Great War: fire without discipline was merely light and smoke, easily scattered by an angel's spear or an elder dragon's claw. True power lay in density.

Within the hearth, a third aperture began to open.

It was not a destructive concept; it was a perceptual one. As the Ancestral Flame burned away the fog in his spiritual pathways, a hot, prickling sensation spread across the optic nerves behind his eyes. His retinas felt as though they were being washed in liquid gold.

Riser opened his eyes.

The world had completely transformed.

The darkness of the night was no longer black. Through the power of *Ember-Sight*, the physical realm unfolded before him as a vibrant, interconnected web of thermal gradients and energy vectors. 

He looked down at his own right hand. The flesh seemed translucent to his new perception. He could see the bright crimson currents of his blood moving through the radial artery, humming with golden sparks of demonic fire. When he willed a spark of flame into his index finger, he saw the energy gather at the base of his palm, route cleanly through the tendon, and ignite at the tip without a single stray ember bleeding into the surrounding tissue. The efficiency was absolute.

He turned his gaze downward toward the estate.

He could see the warm subterranean rivers of magma pulsing through the mountain rock beneath the castle foundations, glowing in deep, sluggish crimson like the circulatory system of a slumbering earth spirit. He could see the faint violet threads of the palace's defensive barrier, noting the exact joints where the ward stones were beginning to wear thin from decades of wind erosion.

More remarkably, he could see the life-flames of his household.

Down in the lower barracks, fourteen distinct hearths flickered in steady, rhythmic warmth. He recognized Karlamine's flame—sharp, narrow, and bright like the tip of a candle, humming with the clean resonance of her newly forged basalt rapier resting against the headboard of her bed. He saw Siris's aura—broad, dense, and slow, radiating the heavy warmth of an iron stove. In the west wing, Ravel's spiritual presence burned with a neat, orderly golden glow, small yet fiercely focused as she undoubtedly pored over more logistics scrolls in her sleep.

And in the guest pavilion across the northern garden, a solitary silver-white flame flickered with chilling, absolute perfection.

*Grayfia Lucifuge.*

Riser narrowed his eyes, observing the distant silver light. Even in repose, the Strongest Queen's aura was immaculate, devoid of the slightest thermal leak or ragged edge. To an ordinary devil, she appeared simply as a beautiful silver-haired maid serving the Lucifer house. Through Ember-Sight, her presence was an iceberg floating upon a calm sea, carrying enough concentrated destructive potential to freeze an entire mountain range in seconds.

Riser exhaled, a thin streamer of golden flame rolling over his lower lip before dissipating into the dark.

He closed his eyes halfway, learning to regulate the newly unlocked concept, damping down the sensory intake so the sheer volume of thermal information did not strain his mind. Ember-Sight was not merely a thermal sensor; it was a lethal tactical weapon. In close-quarters combat, it would allow him to read an opponent's muscular contractions a split second before they moved, tracing the sudden surge of demonic power into their limbs to anticipate their strikes with absolute certainty.

Against high-speed combatants like Kiba Yuuto, or deceptive illusionists like Stray devils hiding in shadows, Ember-Sight rendered feints completely useless. The heat of the body could not lie. The tension in a tendon, the rapid flow of blood to a sprinting heel, the sudden spike of temperature before a spell was cast—all of it would be laid bare before his eyes.

He swept his gaze across the perimeter battlements, spotting two guards leaning against an outer crenelation, their focus drifting toward the distant valley lights. Their thermal silhouettes showed sluggish circulation; they were half-asleep on watch.

*I will have Xuelan increase their perimeter drills at dawn,* he noted silently.

A faint smile touched the corner of Riser's mouth.

Three slots unlocked. The foundation of Arc 1 was nearly complete. All that remained in the Underworld was the formal submission of the diplomatic petition to the Lucifer council, securing the sixty-day delay and their legal transfer to Kuoh Academy.

He rose to his feet upon the windy summit, feeling the three active concepts rotating smoothly within his chest, balanced and lethal.

"The board is set," Riser murmured into the night wind. "Let us see how the Gremory elders react to a Phenex who knows how to play the game.""")

print("Writing chapters 6 to 10...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    words = len(content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

# Audit
print("\nAuditing chapters 6 to 10...")
audit_failed = False
for num in range(6, 11):
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    w = len(text.split())
    banned = [p for p in BANNED_PHRASES if re.search(rf"\b{re.escape(p)}\b", text, re.I)]
    status = "PASS" if w >= 1000 and not banned else "FAIL"
    if status == "FAIL":
        audit_failed = True
    print(f"  Chapter {num:03d}: {w} words | Banned: {banned} | Status: {status}")

if not audit_failed:
    print("\nSUCCESS: All chapters 6 to 10 meet strict word count and quality requirements!")
