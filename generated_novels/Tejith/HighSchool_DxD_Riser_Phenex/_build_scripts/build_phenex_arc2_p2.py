# build_phenex_arc2_p2.py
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

chapters[27] = ("Akeno Himejima's Lingering Glance", """# Chapter 27: Akeno Himejima's Lingering Glance

Late afternoon settled over Kuoh Academy under a darkening ceiling of autumn rain clouds.

The final bell of the school day chimed across the campus, its metallic notes echoing off the damp concrete walls of the main building. Crowds of mortal students opened umbrellas of black, blue, and transparent plastic, hurrying in chattering clusters toward the station road. Water dripped steadily from the copper gutters, pattering into the flowerbeds of purple hydrangeas that bordered the covered walkway. The cool wind stirred the fallen gingko leaves, plastering wet yellow fans against the grey asphalt.

Riser walked along the covered colonnade toward the school gates, Karlamine trailing half a pace behind. The air was cool, carrying the scent of wet asphalt and damp gardenia. Behind them, the stone towers of the academy faded into the grey mist. Karlamine kept her left hand resting lightly on the black leather strap of her viola case, her grey eyes scanning the rooflines with the steady discipline of a seasoned bodyguard.

Just past the third stone archway, where the shadow of the gym locker block met the main courtyard, a solitary figure stood waiting under a large black parasol.

Akeno Himejima stood with her back partially turned, watching the raindrops create expanding ripples in a puddle on the flagstones. Her long black hair, tied into a high ponytail with a vibrant orange ribbon, draped gracefully over the shoulder of her uniform blouse. The playful, teasing smile she usually wore when trailing behind Rias was entirely absent; her face was pale, drawn tight with quiet, anxious intensity. Her slender fingers shifted against the carved wooden grip of her umbrella, rotating it half an inch back and forth.

As Riser approached, she turned to face him. Her deep violet eyes locked onto his with an unblinking focus that held none of her customary theatrical charm. The coquettish façade of the Gremory peerage's beloved priestess had vanished, stripped away by the raw wound he had prodded hours earlier.

"Lord Riser," Akeno murmured, her voice soft, competing with the steady rustle of the rain. "A moment of your time, if you would grant it."

Karlamine's hand shifted toward her leather case, but Riser raised a single finger, signaling her to pause. Karlamine inclined her head and stepped five paces back, planting herself near the stone pillar to keep her eyes fixed on the perimeter.

Riser stopped two paces before the Gremory Queen, resting his hands in the pockets of his tailored blazer. "Classes have ended, Akeno. If your King sent you to deliver another fiery speech about freedom and pride, save your breath. The damp air is bad for high-pitched rhetoric."

Akeno didn't offer a biting retort. She closed her parasol with a soft snap, shaking the droplets from the black fabric, letting the cool drizzle brush against her bangs.

"Rias didn't send me," she said quietly, her violet eyes searching his face. "She is currently in the clubroom, attempting to mend Issei's bruised ribs and even more bruised ego. I came on my own accord."

"Then speak," Riser said evenly.

She stepped closer, the hem of her pleated skirt swaying in the damp draft. When she spoke, her voice dropped to a whisper that barely traveled beyond their shoulders.

"In the clearing... before the Old Schoolhouse. You spoke of my father." Her knuckles tightened around the curved handle of her parasol until the skin turned white. "You spoke of fallen angel blood, and holy lightning. No one in the Underworld speaks of that. Not even the council elders dare mention Baraqiel's name in connection with the Gremory peerage. How do you know?"

Riser looked at her. Through *Ember-Sight*, the reality of her soul was laid bare before him. 

Beneath the modest silk of her school blouse, her spiritual core was a battlefield. A dense pool of pure demonic mana swirled around her heart, but woven directly into its fabric were bright, jagged threads of holy yellow lightning. It was a volatile mixture—two opposing metaphysical laws coexisting within a single mortal vessel. Because she hated her father, she rejected the holy light, forcing her demonic aura to suppress it. The constant internal friction leaked spiritual heat, exhausting her reserves and blunting the sharp edge of her thunder.

"I know because the flame does not lie, Akeno," Riser said, his baritone voice calm and matter-of-fact. "Devils believe holy energy is poison. They recoil from it like children afraid of hot coals. But the Nirvana Crucible operates on the fundamental laws of energy and heat. Fire and lightning are twin branches of the same celestial trunk. When you summon your lightning, you suppress the holy resonance because you despise the man who gave it to you."

Akeno flinched as if struck by a physical blow. Her lips parted, a sharp intake of breath escaping her throat.

"I hate it," she whispered, her voice trembling with raw, bitter venom that cracked her priestess mask in half. "It is the blood of a monster who failed to protect my mother. It is the blood that killed her. Why should I embrace the power that destroyed my life?"

"Because that power is yours," Riser countered, stepping closer until he stood within arm's reach. "Your father may have passed the seed to you, but the blood coursing through your veins belongs to you alone. When you suppress half your soul out of spite, you do not hurt Baraqiel. He sits in Grigori commanding fallen legions, while you cripple yourself in a mortal town to prove your loyalty to a spoiled princess."

Akeno's eyes widened, tears of frustration glistening in the corners of her lashes. She stared at him, bewildered by the lack of cruelty in his tone. He wasn't mocking her. He was diagnosing her with the cold, unsparing precision of a master surgeon.

"Holy lightning is one of the deadliest elemental authorities in creation," Riser continued, his voice quiet and firm. "Fused with high-tier demonic casting, it could pierce Satan-class barriers. Yet you wield it like a shameful secret, holding back seventy percent of its density because you are afraid of your own heritage. When the Rating Game begins in sixty days, Karlamine will cut through your lightning because your heart is divided."

He reached out and tapped the brass clasp of her parasol with a pale finger.

"Accept both halves of your soul, Akeno. Or remain a broken priestess playing dress-up in an old schoolhouse. The choice is yours."

He turned away, walking past her into the gathering dusk. Karlamine fell into step behind him, her boots splashing softly through the rain.

Akeno remained standing on the wet flagstones, clutching her parasol against her chest. The rain soaked through her blazer, yet for the first time in years, the cold thunder beneath her ribs didn't feel like a curse. It felt like an untempered blade waiting for an anvil.""")

chapters[28] = ("Shadows Near the Shinto Shrine", """# Chapter 28: Shadows Near the Shinto Shrine

Night fell over Kuoh Town, thick and drenched in heavy, unrelenting rainfall.

On the eastern ridge of the valley, three hundred yards above the quiet residential suburbs, an overgrown path of mossy stone steps wound into the dark depths of a cedar forest. At the summit of the hill sat an abandoned Shinto shrine. The red wooden torii gate was weathered and splintered by decades of neglect, its sacred straw ropes frayed and rotting under the downpour. 

Centuries ago, local mortals had worshipped mountain spirits here, anchoring the hillside in peaceful Shinto wards. But as mortal generations drifted into secular skepticism, the kami had departed, leaving behind an empty spiritual husk that rogue supernatural scavengers were eager to occupy.

Riser stood beneath the broad, rain-soaked eaves of an ancient cedar tree, his charcoal coat shedding the water effortlessly. Karlamine stood beside him, her basalt rapier drawn and held along her outer thigh, its dark blade reflecting the faint amber glow of the distant streetlights.

"Engage perimeter suppression," Riser murmured.

Karlamine nodded, channeling a thin, circular thread of demonic mana into the gravel. The spell formed a silent acoustic barrier around them, dampening the sound of their breathing and masking their thermal signatures from the clearing ahead. She rested the flat of her dark blade against the cedar trunk, testing the grain of the basalt alloy in the damp atmosphere; the metal drank her heat without shedding a single audible hum.

Riser focused his intent, activating *Ember-Sight*.

The darkness of the shrine grounds peeled away, revealing the raw spiritual currents moving through the rain.

Within the broken wooden hall of the shrine, three distinct signatures flickered in sharp, discordant contrast to the peaceful mountain leylines. They were cold, jagged, and carried a pale, sickly luminescence that smelled faintly of burning holy feathers—the unmistakable aura of Grigori fallen angels.

Perched upon the lintel of the rotten offering hall was a petite girl with blonde twintails and gothic frills—Mittelt. Leaning against a wooden pillar with a slender rapier of light resting across her knees was a woman with long blue hair and dark feathered wings—Kalawarner. And pacing the floorboards in a beige trench coat and a tilted fedora was Dohnaseek, his hands crackling with pale violet light-javelins.

"Raynare has been tracking the girl for three days," Dohnaseek said, his harsh, nasal voice carrying through the rain. "The nun arrived on the morning train from Tokyo. She has no papers, no money, and no guardians. She is wandering the commercial district like a lost lamb."

"Are you certain she carries the Twilight Healing?" Kalawarner asked, running a black-nailed thumb along her feathered wing. "If Kokabiel discovers we made a move on an unverified Sacred Gear, he will skin our wings off. Azazel already warned all cadres to cease provocative incursions into devil territory."

"Azazel is an old coward who spends his days fishing and tinkering with broken trinkets in Grigori!" Dohnaseek spat, a sneer twisting his pale lips. "Kokabiel understands the truth: the Great War never ended. The Satans are dead, the Biblical God is gone, and this pathetic peace treaty is a mockery! When Raynare extracts Twilight Healing, we will have a portable divine triage battery that can sustain an entire legion."

"And the girl?" Mittelt giggled, swinging her legs over the beams. "The scouts in Europe confirmed she cured a high-tier devil of a lethal wound with her bare hands. The Church excommunicated her as a witch. Raynare has already set the trap. We lure her to the abandoned chapel in the old district, extract the gear, and integrate the healing core into our vanguard before the Gremory peerage realizes what happened."

Dohnaseek chuckled, extinguishing his light javelin. "And what about the Phenex heir? The scouts say Riser Phenex transferred to the academy this morning."

"Let the spoiled peacock play with his bride," Kalawarner sneered. "Devils only care about their incestuous noble marriages. Once Raynare holds Twilight Healing, Kokabiel will initiate the clash between the Three Factions, and Kuoh will burn to ash."

Beneath the cedar branches, Karlamine's jaw hardened, her grip on her basalt hilt tightening until the leather creaked. "Fallen filth," she breathed, her grey eyes burning with warrior disgust. "They plan to butcher an innocent child on devil territory to provoke an international war. Lord Riser, give the word. I will take their heads before they can spread their wings."

"Patience, Karlamine," Riser answered, his voice smooth and steady as frozen iron. "A hunter does not shoot the hounds when the master is still in the woods. Raynare is the ringleader. If we strike now, she scatters into the mortal crowds and hides. And Kokabiel's faction would simply dispatch another cell."

He watched the three fallen angels confer over their tactical sketches. "We let them lead Asia Argento to the chapel. When Raynare gathers their full cell in one room, we will seal the doors and harvest their light-ash into the Crucible in a single strike."

Karlamine leaned close, her voice a disciplined murmur. "And what of the Gremory peerage? If they catch wind of the fallen angels, Rias may attempt a reckless assault."

"Rias cannot even handle her own Pawn's footwork," Riser replied calmly. "She will stumble into the chapel late and unprepared. We control the timing."

Suddenly, a violent, distorted tremor rippled through the leylines from the southern industrial district.

It was not the cold light of fallen angels, nor was it the disciplined crimson of House Gremory. It was a rancid, oily surge of corrupted demonic mana, screaming with predatory hunger and accompanied by the distant wail of mortal sirens.

Karlamine turned her head, her senses snapping toward the southern factories. "A Stray Devil, my lord. High second-tier. It has breached the perimeter near the rail yard."

Riser's amber eyes flashed with golden intent. "Karlamine. Secure your rapier. It is time to see how our basalt steel bites through mutated bone."

They vanished from the ridge like two streaks of dark lightning, hurtling down through the rain toward the industrial zone.""")

chapters[29] = ("A Stray Devil in the Rain", """# Chapter 29: A Stray Devil in the Rain

The rain over Kuoh's southern industrial ward fell in heavy, blinding sheets.

Rusting corrugated steel warehouses and towering gravel silos stood like dark monoliths against the stormy night sky. Floodlights from the nearby commuter rail yard buzzed with amber fluorescent glare, their beams cutting through the downpour to illuminate puddles of oily water on the cracked asphalt. High above, high-voltage power lines hissed as wind-driven rain whipped across the ceramic insulators. Steam hissed in white plumes from rusted drainage grates where chemical runoff met the cold autumn downpour.

Near the loading docks of an abandoned chemical distribution plant, a mortal night watchman was crawling backward through the mud, his yellow raincoat torn to ribbons.

His heavy iron flashlight lay shattered ten paces away, its broken bulb flickering erratically in the dirty water. Ahead of him, looming out of the steam of a ruptured drainage pipe, was a grotesque monstrosity that defied human comprehension. The mortal whimpered, his fingers clawing at the gravel, his mind breaking beneath the impossible terror towering over him. He tasted bile and rusted water on his tongue, his chest heaving with choked, shallow gasps.

It was a Stray Devil—a former Bishop belonging to a minor Pillar house who had murdered his master three months prior to feed on human souls. His demonic flesh had horribly mutated under the weight of runaway desires. 

When a reincarnated devil broke their contract and severed the spiritual chain to their King, the Evil Piece could no longer regulate the demonic mana coursing through their meridians. The unchecked energy corrupted their biological tissue, mutating their bodies to match their darkest, most base appetites. Without the stabilizing authority of the King's soul, the demonic seed ran wild like cancer, turning flesh into carapace and blood into caustic acid.

The upper torso of this stray resembled an emaciated corpse with mottled grey skin and sunken red eyes, while his lower body had fused into the segmented, chitinous thorax of a giant praying mantis. Where human arms should have been, two six-foot scythes of jagged, dark-green chitin dripped with sizzling digestive acid that hissed as it melted holes through the asphalt. Yellow pus oozed from the creature's joint sockets, staining the puddles a vile, neon hue.

"P-Please... someone help..." the mortal watchman sobbed, clawing at the chain-link fence behind him. The heavy gate was padlocked with an iron chain; he was cornered, with nowhere left to run.

The Stray Devil clicked its mandibles, a guttural, wet hiss bubbling from its throat. "Flesh... warm mortal flesh... your soul will feed my core..."

It reared back on its six segmented legs, the wet joints squealing like rusted hinges as it raised its right scythe to cleave the man in two.

*Crack.*

A sharp, explosive sonic snap echoed across the rain-swept yard. 

A single dark figure dropped from the warehouse roof thirty feet above, landing between the monster and the mortal with absolute, jarring stillness. Water sprayed outward in a circular wave from Karlamine's silver boots as she planted her stance on the asphalt.

She did not draw her weapon with a theatrical flourish. She snapped open the catch of her viola case, drew the dark basalt rapier, and assumed a low, classical duelist's guard in a single fluid heartbeat. The crimson grain along the dark steel flared with a dull, volcanic heat that instantly vaporized the rain falling upon the blade, sending thin trails of white steam curling into the dark. Her blonde hair remained pinned beneath her leather collar, her grey eyes as flat and unemotional as slate.

The Stray Devil paused, its compound black eyes shifting toward the blonde intruder. Sensing the pure, noble demonic signature radiating from her crest, its mandibles clicked in frenzied rage.

"A high noble's dog!" the beast snarled, spraying foul green bile across the gravel. "A little girl playing knight! I will eat your heart and drink your bloodline!"

High on the metal catwalk of the grain silo, Riser Phenex stood with his arms folded across his chest, his woolen coat untouched by the rain thanks to a thin thermal barrier radiating from his skin. 

He looked down at the mutated horror with cold aristocratic disdain. Through *Ember-Sight*, he could see the tangled, diseased meridians inside the beast's chest. It was an abomination born of indiscipline—the inevitable fate of devils who believed power existed to indulge animalistic urges without the tempering fire of duty. The rogue bishop had once possessed noble magical circuits, but now they were charred black, choked by stolen mortal vitality that offered no true ascension, only accelerated decay.

"A devil who breaks their contract to feed on cattle forfeits their right to the name of the Seventy-Two Pillars," Riser spoke, his baritone voice slicing through the roar of the rain. "Karlamine. Do not let its blood touch the mortal."

"By your command, my King," Karlamine replied, her voice calm and lethal.

The Stray Devil lunged forward, its six segmented legs driving it across the wet asphalt at terrifying speed. Both chitinous scythes swept downward in a crisscrossing scissor strike meant to decapitate Karlamine and bisect her torso in one simultaneous blow.

The air shrieked under the weight of the attack.

Karlamine didn't leap backward. Trusting the lessons Riser had drilled into her bones during the caldera sparring, she stepped straight into the strike, her boots sliding forward across the slick gravel.

She dropped her center of gravity three inches, letting the twin scythes whistle harmlessly above her blonde ponytail. The razor-sharp chitin sliced through the cold air so close it parted her hair, but her pulse never quickened.

Her right hand thrust forward like striking lightning. The dark basalt rapier struck the joint of the monster's left scythe-arm—a narrow gap between chitinous plates where the mutated muscle was exposed.

Demonic fire erupted from the blade. 

The volcanic alloy drank Karlamine's mana and compressed it into an intense, focused needle of heat that punched clean through the joint. A sickening crunch echoed through the yard as the six-foot scythe-arm was severed cleanly at the elbow, spinning into the mud in a spray of boiling black blood. The cut was cauterized instantly, the basalt's stored heat sealing the flesh with a hiss of blackened carbon.

The Stray Devil shrieked in agonizing shock, stumbling sideways as its balance collapsed.

"Impossible!" the beast howled, thrashing its remaining scythe wildly. "High-class steel cannot pierce my chitin! What is that blade?!"

"It is steel forged by House Phenex," Karlamine answered coldly, pivoting on her heel and raising her rapier for the finishing strike.""")

chapters[30] = ("The Scythe and the Cold Iron", """# Chapter 30: The Scythe and the Cold Iron

The rain fell harder, drumming against the metal roofs of the industrial yard like a frantic cadence of drums.

The wounded Stray Devil thrashed in the mud, its remaining scythe flailing in desperate, erratic arcs that gouged deep furrows into the asphalt. Black, foul-smelling blood poured from its severed elbow joint, hissing and smoking as it mingled with the cold rainwater. The monster's breath came in ragged, wheezing gasps, its severed nerve endings firing random spasms through its insectoid legs.

"Die! Die, you arrogant noble bitch!" the beast screamed, its compound eyes rolling in madness. 

It opened its gaping maw, regurgitating a concentrated sphere of dark green digestive acid. The corrosive ball shot through the downpour like a cannon shell, aimed directly at Karlamine's chest.

Karlamine did not dodge. She had complete faith in her weapon and her training.

She shifted her weight to her front heel, sweeping her basalt rapier in an upward parrying diagonal. The dark steel flared with bright crimson heat. When the acid struck the edge, the volcanic basalt alloy did not melt or pit; its extreme thermal density vaporized the corrosive fluid on contact, scattering it into harmless puffs of foul-smelling steam. The shockwave of steam billowed outward, parting the falling raindrops for ten paces around her.

In the same continuous motion, Karlamine closed the distance.

Her footwork was a masterclass in linear precision. She slid inside the creature's guard, planting her left shoulder against its chitinous ribcage to nullify its reach. Her right wrist flicked forward in three rapid, rhythmic thrusts.

*Thrust. Twist. Sever.*

The basalt rapier punched through the monster's second scythe-arm, then pierced the nerve cluster beneath its neck, and finally drove six inches into its primary demonic heart. 

The Stray Devil froze. The crimson grain along Karlamine's blade pulsed with intense, bright gold fire, cooking the creature's internal organs from the inside out. A muffled, choking hiss escaped its throat, its segmented legs collapsing beneath its bulk as it crashed face-first into the gravel.

Karlamine withdrew her blade with a crisp, backward snap, flicking the black gore from the steel before sliding it into her leather scabbard. She stood in the driving rain, breathing evenly, her posture as composed as if she had merely finished an afternoon practice bout in the gardens of the Underworld.

She turned toward the trembling mortal watchman huddled against the fence. The man was hyperventilating, his eyes wide with uncomprehending terror, staring at Karlamine as if she were an angel of death. His hands shook violently against the rusty chain links, unable to form words.

Riser dropped from the catwalk, landing beside Karlamine without making a sound. 

He stepped toward the watchman, kneeling down on one knee so his amber eyes were level with the terrified mortal. He did not speak with harshness. He extended his right hand, placing two fingers gently against the man's wet forehead.

A soft, golden ember of demonic mana trickled into the man's temples. It was a gentle memory-suppression weave, designed to replace the horrific trauma of the last ten minutes with the peaceful illusion of an electrical transformer explosion.

"Sleep, mortal," Riser commanded softly. "Your shift is done."

The watchman's eyelids fluttered, his head slumping forward as he sank into deep, unconscious slumber against the fence.

Riser stood up, turning his attention to the dead Stray Devil on the asphalt.

He raised his right palm, channeling the Ancestral Phenex Flame. A bright golden fire poured from his hand, washing over the dead beast's carcass. Within five seconds, the grotesque corpse was consumed, reduced to a small pile of sterile grey mineral ash that the downpour washed into the storm drains, leaving not a single trace of biological evidence behind.

A sudden rustle of foliage and splashing boots echoed from the eastern alleyway.

Rias Gremory burst into the industrial yard, accompanied by Akeno, Kiba, and Koneko. They were soaked in rain, their uniforms disheveled from sprinting across the city, weapons drawn and ready for combat. Kiba held a summoned silver broadsword in a two-handed grip, while Koneko's knuckles were wrapped in white demonic aura.

Rias skidded to a halt, her blue-green eyes scanning the empty yard in bewilderment. There was no monster, no slaughter—only Riser Phenex and Karlamine standing quietly beneath the floodlights beside an unconscious mortal watchman.

"Where is it?" Rias demanded, her chest heaving as she raised her hands, demonic crimson power crackling around her fingers. "The tracking ward reported a high second-tier Stray Devil in this sector!"

"You're late, Rias," Riser said, his tone dry and casual as he adjusted the cuffs of his coat. "The stray has been processed and turned to ash. Your mortal civilian is sleeping peacefully by the fence. Call an ambulance to pick him up before he catches pneumonia."

Kiba stepped forward, kneeling down to inspect the fresh impact gouges in the asphalt and the cleanly severed chitin fragments that hadn't fully dissolved. His eyes widened as he looked at Karlamine's sheathed rapier. The cuts were geometrically flawless, indicating single-stroke severances that ignored material density.

"She took it down alone... in less than three minutes," Kiba murmured, looking up at Karlamine with professional shock. "A second-tier stray with reinforced mantis armor. My sword would have required three strikes just to crack the joint."

Karlamine kept her gaze forward, not deigning to answer the Gremory Knight.

Rias's face flushed with a mixture of shame, frustration, and helpless anger. Once again, Riser had handled her responsibilities before she could even draw her weapon, demonstrating the sheer operational gap between their peerages.

"This was Gremory territory," Rias said, her voice shaking with indignant fury. "You had no right to interfere. The Underworld Council assigned Kuoh to House Gremory and House Sitri. When you execute strays without our authorization, you violate boundary protocol."

"When a rabid dog is loose in a town where my retainers sleep, I do not wait for the local princess to finish tying her ribbons," Riser replied coldly. "Your wards are porous, Rias. If this beast had reached the commercial district, mortal casualties would have numbered in the dozens. Clean up your yard. Kuoh's shadows are growing longer, and your peerage is running out of breath."

He turned and strode toward the main street, Karlamine following in silent, perfect discipline.

Behind them, Rias stood in the pouring rain, biting her lower lip until it bled, while Akeno watched Riser's departing silhouette with deep, contemplative eyes.""")

chapters[31] = ("The Wandering Nun in Town", """# Chapter 31: The Wandering Nun in Town

The morning rain cleared away by noon, leaving the sky over Kuoh Town an expansive canopy of bright azure.

In the pedestrian shopping arcade near the central railway station, the afternoon was bustling with mortal activity. Office workers grabbed quick lunches at noodle stalls, mothers pushed strollers through department store plazas, and students browsed manga shops under the glass-roofed concourse. The air smelled of roasted takoyaki, fresh bakery bread, and autumn sunshine drying the clean sidewalks. Bicycles rattled across the paved crossings, their bells ringing in pleasant harmony with the chatter of midday crowds.

Riser walked down the central promenade in casual attire: a dark charcoal turtleneck sweater beneath a tailored camel-wool coat, his hands resting easily in his pockets. Beside him walked Ravel, who carried a sleek leather briefcase containing real estate permits and commercial banking contracts for their mortal front companies. Her blonde drill-tails swayed with each brisk step, her sharp eyes scanning the storefronts with aristocratic appraisal.

"The local banking subsidiary completed the acquisition of three commercial properties along the southern boulevard," Ravel reported, her twin blonde drills bobbing as she reviewed her documents. "We have established four operational safe houses in town, each stocked with emergency communication arrays and medical supplies. Even if the Gremory peerage attempts to monitor our movements, our supply lines remain invisible."

"Good work, Ravel," Riser said, glancing at a display of mortal wristwatches in a storefront window. "A proper campaign requires deep roots. How are the Pawns progressing in the basement vault?"

"Siris reports that Burent and Marion achieved eighty percent accuracy during the obstacle course drills this morning," Ravel answered proudly, adjusting her gold-rimmed spectacles. "And the twins, Ile and Nel, have learned to regulate their sawblades without gouging the basalt floor. Our vanguard is nearly combat-ready. When the sixty-day clock runs out, Rias will face a disciplined army, not the pampered entourage she remembers."

Riser nodded. "And the perimeter wards around our estate?"

"Fully calibrated," Ravel said. "Sona Sitri's familiars attempted to probe the tree line twice yesterday evening. Both were intercepted by our thermal distortion field and redirected toward the municipal water reservoir without detecting a single trace of our training chambers."

Suddenly, a loud, clumsy crash echoed from the central plaza fountain ahead.

*Clatter! Thud!*

"Ow, ow, ow..." a soft, pitiful voice cried out in foreign-accented Japanese.

Riser paused, turning his gaze toward the fountain.

Sprawled on the wet cobblestones was a young girl wearing the traditional habit of a Catholic sister: a long white gown trimmed in deep green ribbons, with a white veil that had slipped askew, revealing long, soft blonde hair that fell over her small shoulders. Beside her lay an enormous, battered leather suitcase that had burst open upon impact, spilling rolls of bandages, dried communion wafers, a worn Latin Bible, and several silver rosaries across the dirty pavement.

Mortal commuters walked past her with hurried indifference, a few muttering annoyed complaints about their path being blocked. She looked completely lost, unable to read the Japanese signage, overwhelmed by the bustling crowds of the foreign metropolis. Her knees were scraped, and her habit was stained with grey street grit.

The girl struggled to her knees, her face flushed with embarrassment, tears pricking the corners of her large, emerald-green eyes as she frantically tried to gather her scattered rosaries with trembling hands.

"I'm sorry! I'm so sorry!" she stammered, bowing her head repeatedly to the empty air. "I tripped over my own hem... please forgive me!"

Ravel frowned, taking half a step back, her demonic senses instinctively recoiling from the silver crucifixes lying on the stones. "Brother... that girl is a Christian nun. Why is a church agent wandering through Kuoh without an escort?"

Riser did not answer immediately. He looked at the girl with *Ember-Sight*.

What he saw stopped his breath for half a heartbeat.

The girl's spiritual signature was utterly pure—free of malice, pride, or deceit. But resting directly over her sternum, pulsing with a radiant, emerald-gold light that hummed like a choir of gentle bells, was a world-class Sacred Gear. It was soft and nurturing, possessing an aura of absolute restoration that could knit broken bones and purify poison with a simple touch.

*Twilight Healing.*

And the girl clumsily gathering her prayer books on the dirty pavement was Asia Argento.

Riser stepped forward. His polished leather boots came to a halt beside her scattered belongings. He bent down, his long pale fingers picking up a silver rosary before it could be kicked into a drainage grate by an unheeding commuter.

Asia froze. She saw the clean camel coat, the tailored cuffs, and slowly lifted her head.

When her large green eyes met Riser's amber gaze, her breath hitched. To her innocent eyes, the tall, golden-haired young nobleman looking down at her did not look like an evil demon; he looked like an archangel who had descended onto the mundane mortal street. His face was sculpted, serene, and radiant with quiet authority.

"Non piangere, piccola sorella," Riser said softly in fluent Italian, his baritone voice smooth and reassuring as he offered the silver rosary across his open palm. "Clumsiness is not a crime. Take your time. The stones will not run away."

Asia's cheeks flushed a bright, flustered pink upon hearing her native tongue in this distant country. She accepted the rosary with two trembling hands, bowing so deeply her forehead nearly touched his knee. "T-Thank you! Thank you so much, kind sir! You speak Italian?"

"A gentleman of Europe should know the tongue of the renaissance," Riser replied with an easy smile. 

He reached down with his left hand, taking the handle of her heavy leather suitcase and lifting it effortlessly onto the stone bench as if it weighed no more than a feather. Ravel stepped up beside him, offering a clean handkerchief to help Asia wipe the road dust from her prayer book.

"Rise," Riser told her gently. "A servant of faith should not kneel in the dirt. You look exhausted, sister. Have you eaten today?"

Asia's stomach gave a quiet, timid rumble in response, causing the poor girl to turn red to the roots of her blonde hair. She covered her midsection with both hands, mortified.

"Come," Riser said, gesturing toward a quiet outdoor cafe across the plaza. "A cup of warm milk and fresh bread will help you find your footing."

Asia stood up, smoothing her wrinkled habit, staring at him with pure, unvarnished gratitude as she followed behind the golden-haired nobleman.

The first thread of destiny had been pulled, and Riser had no intention of letting the fallen angels cut it.""")

chapters[32] = ("Asia Argento's Gentle Green Eyes", """# Chapter 32: Asia Argento's Gentle Green Eyes

The warm afternoon sun illuminated the outdoor terrace of a quiet cafe bordering the central plaza.

Asia Argento sat perched on the edge of a wrought-iron chair, holding a steaming mug of hot milk with honey between both hands. Beside her on the flagstones rested her battered suitcase, neatly strapped and latched. On the small glass table sat a wicker basket of fresh sweet bean buns and butter croissants, which Ravel had ordered with a look of stern, professional efficiency.

"Eat, sister," Riser said, sitting across from her with a cup of black coffee. "Your blood sugar is low, and your pulse indicates you have been walking since dawn."

Asia looked at the pastries, her stomach emitting a loud, embarrassingly audible rumble that made her blush all the way to the tips of her small ears. She held the warm ceramic mug close to her chin, breathing in the sweet steam.

"I... I shouldn't," she stammered, ducking her head behind her veil. "I have no mortal money to repay you, Lord... Lord Riser. It would be a sin to take charity without offering a service in return."

"Consider it an investment in good neighborly relations," Riser replied, his tone smooth and reassuring. "My sister and I run a commercial trading firm in town. We do not let visitors starve in the plaza."

Ravel pushed the basket half an inch closer with her fingertips, keeping her distance from the silver crucifix hanging over Asia's chest. "Eat the buns, Sister Asia. If you faint on the sidewalk, it creates administrative nuisance for the local authorities."

Asia smiled shyly, taking a small bite of a warm croissant. Her large green eyes lit up with childlike wonder, a soft sigh of pure happiness escaping her lips. "It's delicious... truly delicious. Thank you so much."

Riser observed her quietly over the rim of his cup. Through *Ember-Sight*, he could see how the emerald light of the *Twilight Healing* reacted to her emotional state. The gear was deeply bound to her compassionate soul; when she felt gratitude, the restorative mana around her heart expanded like a warm, protective mantle. 

The Biblical God had created the Sacred Gears as gifts to mortals, and Twilight Healing was designed to express unconditional mercy—healing devils, humans, and fallen angels alike without prejudice. But to a dogmatic Church that defined righteousness through tribal hatred of devils, that divine impartiality had been condemned as the ultimate blasphemy. The irony was bitter: God's genuine gift had been branded demonic heresy by the very priesthood claiming to speak in His name.

"What brings an Italian sister to a suburban town in Japan, Asia?" Riser asked gently. "Kuoh does not have an active Catholic parish."

Asia's expression softened into gentle sorrow. She set her cup down, her fingers lightly tracing the worn leather of her Bible.

"I... I was raised in a monastery in Europe," she whispered, her voice carrying the painful memory of betrayal. "The Lord blessed me with a Sacred Gear that can heal all wounds. I was so happy... people called me a saint, and I thought I was doing the Lord's work. But one day, a young devil was lying injured in the woods near our chapel. He was dying, bleeding in the mud... so I healed him. I couldn't leave him to die. It didn't matter to me that he had bat wings; he was suffering."

She looked down at her lap, her eyes glistening with unshed tears.

"When the church elders found out, they called me a witch. They said healing a devil was a heresy against the Lord. They cast me out, stripped my holy vows, and banished me from my homeland. I had nowhere to go... until a kind lady contacted me and told me there was a small chapel in Kuoh that needed a healer."

Across the table, Ravel's eyes narrowed behind her spectacles. 

*Raynare.* 

The fallen angel cell had deliberately scouted an exiled, desperate girl whose innocent compassion made her the perfect victim, luring her across continents with the promise of a peaceful chapel to butcher her for her Sacred Gear.

Riser didn't let his anger show on his face, but within his chest, the Nirvana Crucible gave a low, predatory rumble. The Ancestral Flame burned hotter, anticipating the coming clash. Raynare and her rogue cell believed they could murder an innocent child in broad daylight to fuel Kokabiel's lust for war. They had no idea they were stepping into the hunting grounds of House Phenex.

"And where is this chapel, Asia?" Riser asked.

"In the old district, near the edge of the southern forest," Asia answered innocently. "They told me to meet them there tomorrow evening at midnight for my welcoming service."

"I see," Riser said softly.

He reached into the inner breast pocket of his camel coat. He withdrew a small, polished talisman carved from aromatic Underworld cedar, shaped like a miniature phoenix feather and bound with red silk cord. He had infused the wood with a tiny, dormant ember of the Ancestral Phenex Flame, hidden beneath an isolating runic seal.

He extended the amulet across the table, placing it gently into Asia's small palm.

Asia blinked, feeling an extraordinary, comforting warmth radiate from the polished wood into her skin. "What is this, Lord Riser?"

"A protective ward," Riser answered, looking directly into her gentle green eyes with absolute sincerity. "This town has dark shadows, Asia. Wolves wear many disguises, and they often speak with sweet words to lead lambs into the forest. Keep this feather in your pocket at all times. Do not take it off, and do not show it to anyone at the chapel."

Asia clutched the warm cedar talisman against her chest, feeling a deep, profound sense of safety wash over her soul. "I will treasure it, Lord Riser. I will pray for your family every single day."

"Do not pray for devils, little sister," Riser murmured with a faint, enigmatic smile, rising smoothly from his chair. "Just make sure you stay alive."

He settled the bill with the cafe waiter, picked up his coat, and walked out into the sunlit plaza with Ravel at his side.

Behind them, Asia watched his retreating figure, clutching the warm wooden feather in both hands, completely unaware that an immortal King had just marked her as an untouchable ward of House Phenex.""")

print("Writing chapters 27 to 32...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    words = len(content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

# Audit
print("\nAuditing chapters 27 to 32...")
audit_failed = False
for num in range(27, 33):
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
    print("\nSUCCESS: All chapters 27 to 32 meet strict word count and quality requirements!")
