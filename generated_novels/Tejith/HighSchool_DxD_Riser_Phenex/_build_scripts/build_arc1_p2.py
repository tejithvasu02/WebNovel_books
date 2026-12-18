# build_arc1_p2.py
import os, sys
sys.path.insert(0, r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex")
from engine_phenex import write_chapter

ch = {}

ch[11] = """
The grand morning sun broke through the clouds over Lilith as the courier raven took flight from the highest rookery of the Phenex estate.

In its brass talons, the black bird carried a cylinder of dark iron, sealed with the crest of House Phenex in molten amber wax. Inside lay the formal petition drafted by Ravel and signed with Riser's personal blood seal.

The wording was masterfully diplomatic. It opened with formal praises for Lord Zeoticus Gremory and the venerable Rating Game Commission, acknowledged the unfortunate friction surrounding the arranged marriage, and delivered its core terms with unyielding noble composure.

House Phenex officially refused the hasty fourteen-day Rating Game, declaring that to defeat an unseasoned peerage on two weeks' notice would be an act of hollow vanity unworthy of the Seventy-Two Pillars. In its place, House Phenex unilaterally granted Lady Rias Gremory a full sixty-day preparation period.

Furthermore, the document announced that Riser Phenex would personally relocate to Kuoh Town in the Human Realm as an official visiting student, observing the joint territory and allowing both houses to interact on neutral ground.

In the solar study, Ravel set down her blotting paper with a satisfied sigh. Her blonde drills bounced as she dusted her fingers.

"The raven will reach the Council Hall in Lilith within the hour," she told Riser, who was buckling his travel boots by the window. "Lord Zeoticus will have no choice but to accept. If he refuses a two-month delay offered out of noble charity, he admits his daughter cannot stand against you even with a handicap."

"That is the beauty of etiquette, Ravel," Riser replied, testing the leather laces. "When you wrap an insult in courtly courtesy, the other party has to smile while swallowing it."

Yubelluna stepped into the study, holding a dark leather travel cloak lined with crimson silk. "The baggage carriage has been loaded, Lord Riser. Karlamine and Siris have inspected the convoy guards. We are ready when you are."

"Good," Riser said, taking the cloak and slinging it over his shoulders. "Let us see how the capital reacts to our charity."
"""

ch[12] = """
The Council Hall of the Gremory Estate in Lilith was normally an oasis of dignified silence.

Today, that silence was shattered by the sharp clatter of Lord Zeoticus Gremory dropping his crystal monocle onto the mahogany council table.

"Sixty days?" the silver-bearded patriarch gasped, staring at the vellum scroll bearing the Phenex sunburst. "He gave us sixty days? And he called it noble charity?"

Around the table, eight elderly councilors dressed in crimson robes sputtered in unison. One balding elder slammed his cane against the floor. "This is an outrage! Riser Phenex mocks our bloodline! He treats the heiress of House Gremory like a child given extra time to finish her homework!"

"And what would you have us do, Elder Morax?" a smooth, composed voice asked from the doorway.

Lady Venelana Gremory stood on the threshold, her aristocratic beauty framed by flowing brown hair. She walked into the chamber with graceful, deliberate steps, her sharp eyes scanning the agitated elders with cool disdain.

"If we reject the sixty days," Venelana said, resting a pale hand on her husband's shoulder, "what does the Underworld say? They say House Gremory demanded a match on two weeks' notice because we were afraid to give our own daughter time to prepare. Riser Phenex has backed us into a corner using our own pride."

Zeoticus leaned back in his high-backed chair, rubbing his forehead. "He also announced he is transferring to Kuoh Academy. He will be walking the same hallways as Rias, observing her every move."

"Then she had better learn to hold her chin high," Venelana replied, a faint smile touching her lips. "I have not seen the House of Phenex play politics this sharply in two centuries. It seems our prospective son-in-law is far more than the loud playboy Rias described."

Zeoticus sighed, picking up his quill. "Stamp the council's seal on the receipt. Forward a copy to the Lucifer Palace. We have no legal grounds to refuse."
"""

ch[13] = """
In the grand private solar of the Lucifer Palace, Sirzechs Lucifer leaned back in an ornate leather armchair, holding a glass of chilled dragon-wine.

Across from him, Grayfia stood at attention, her silver braids resting neatly over her white apron.

Sirzechs read the Phenex petition for the third time, then burst into a rich, melodic laugh that echoed through the vaulted arches of the study. His crimson hair, so like his sister's, caught the golden light of the chandelier.

"A sixty-day delay and a student transfer to Kuoh," Sirzechs chuckled, shaking his head with genuine admiration. "Grayfia, you were right. He completely dismantled the elders' scheme without throwing a single punch."

"Lord Riser was remarkably composed during our meeting, Sirzechs," Grayfia replied, her tone respectful. "He showed none of the vanity described in previous reports. His tactical awareness regarding the peerage and public opinion was surgical."

"He understands something my sister has yet to learn," Sirzechs said, his laughter fading into a thoughtful smile. "True nobility isn't about rebelling against duty; it's about mastering the board so completely that duty serves your own ambition. Rias thought running to the Human Realm would make her independent. Instead, Riser is walking straight into her backyard and setting the rules."

He reached for the official seal of the Great Satan Lucifer, stamping the bottom of the vellum with dark crimson ink.

"Approve the transfer visa immediately," Sirzechs ordered. "Grant Riser Phenex full diplomatic standing as a visiting noble in Kuoh. And tell Sona Sitri to ensure the student council accords him every courtesy due his station."

"Understood, Lord Lucifer," Grayfia said, curtsying before taking the signed parchment.

"This is going to be an entertaining two months," Sirzechs murmured, raising his wine glass toward the window.
"""

ch[14] = """
Back at the Phenex Manor, Ravel had turned the solar terrace into a field command center.

Maps of Kuoh Town, structural blueprints of Kuoh Academy, and property deeds for western-style residences were laid out across the stone tables, weighed down by polished brass paperweights.

"The Sitri family shares jurisdiction over Kuoh Town," Ravel explained, pointing a slender finger at the central district map. "Sona Sitri operates from the Student Council office. She maintains strict neutrality between the Three Factions, but her relationship with Rias is close. If we cause civil unrest in town, Sona has the authority to petition the Underworld for sanctions."

"We aren't going to Kuoh to cause unrest, Ravel," Riser said, adjusting the silver cuffs of his travel doublet. "We are going as model guests. Let Rias be the one who looks stressed and paranoid. Who is staying behind?"

"Siris, Xuelan, and Isla will lead the defensive garrison here," Ravel answered crisply. "They will oversee the Pawns' drill cycles in the caldera. Yubelluna, Karlamine, and Mihae will accompany you on the primary transport, while I manage the external communications and supply shipments from the Lilith terminal."

"Keep the supply lines tight," Riser instructed. "I want weekly shipments of basalt-alloy ore sent to Kuoh for weapon maintenance. And make sure our residence in Kuoh has an underground training vault reinforced with heat-containment runes."

"Already commissioned through the clan's human subsidiary," Ravel said with a proud toss of her twin drills. "A secluded estate in the western hills, ten minutes from the academy grounds. It has high stone walls, private courtyards, and a cellar reinforced with dragon-warding enchantments."

Riser smiled, reaching out to pat his sister's head once. She stiffened, her cheeks coloring pink, but she didn't swat his hand away.

"You're a credit to our house, Ravel," he said.

"Of course I am," she muttered, adjusting her collar with sudden busyness. "Someone has to keep your head attached to your shoulders."
"""

ch[15] = """
The grand armory of the Phenex Manor smelled of weapon oil, polished wood, and cold steel.

On the central wooden trestle rested the fruits of three days of frantic forge work. Karlamine's basalt-alloy rapier rested in a scabbard of black calfskin trimmed with silver wire. Beside it lay Siris's newly reinforced greatsword, its broad blade etched with volcanic runes that glowed with a faint, dormant amber pulse.

Xuelan stood before a pair of heavy iron-knuckled gauntlets, her dark eyes running over the reinforced wrist guards.

"These are balanced for impact dispersion," Riser said, stepping between the weapon racks. "Master Vulcanus folded basalt slag into the striking plates. When you land a bare-knuckle punch, the gauntlets absorb forty percent of the recoil shock and feed it back into your forearm muscles as kinetic leverage."

Xuelan slid her hands into the leather linings, tightening the brass buckles with sharp snaps. She threw two lightning-fast straight punches into the air, the heavy metal cutting through the room with a clean, whistling snap.

"They feel like an extension of my bones, Lord Riser," Xuelan said, her posture snapping straight as she bowed from the waist.

Karlamine buckled her new rapier to her hip, her hand resting naturally on the pommel. The crimson grain along the dark steel seemed to hum in rhythm with her own demonic aura.

"The peerage has never been armed like this," Siris rumbled, testing the balance of her broad blade with one hand. "The other Great Houses will think we are preparing for a border war."

"Let them think what they wish," Riser said, his amber eyes sweeping across his retainers. "A sword on a mantle is a toy. A sword at your hip is a promise. Pack your gear. The carriage leaves for the Lilith gate in one hour."

"Yes, my King!" they answered in unison.
"""

ch[16] = """
The final dinner in the Great Hall was a roaring affair.

Great iron platters of roast boar glazed with volcanic honey, platters of seasoned lake fish, and flagons of spiced red wine filled the petrified wood tables. Lord Phenex sat at the head of the banquet, his golden beard bristling with sparks as he roared with laughter at stories of his youthful skirmishes during the peace transitions.

Lady Phenex sat gracefully beside him, watching Riser with quiet, aristocratic satisfaction as their son conversed with the household commanders with effortless authority.

At the end of the meal, Lord Phenex stood up, holding a heavy crystal flagon filled with vintage volcanic spirits.

"To House Phenex!" the patriarch bellowed, raising the flagon high so the amber liquor caught the candlelight. "To the sixty-day grace! Let the Gremory clan sweat in their mortal dirt while our boy shows them how a true noble walks the world!"

"To House Phenex!" the knights, retainers, and retainers roared back, slamming their cups onto the tables.

Riser stood, raising his silver goblet in return. His voice was calm, cutting through the hall's clamor with steady resonance.

"We go to Kuoh not to bully, but to conquer," Riser declared. "When the arena opens in Lilith two months from now, the Seventy-Two Pillars will see that the fire of House Phenex does not merely survive—it rules."

The hall erupted into thunderous cheers, the sound shaking the banners hanging from the high stone arches.

Beside him, Yubelluna drank deeply from her cup, her eyes never leaving his face.
"""

ch[17] = """
The central transport terminal of Lilith was a monument of white marble and dark brass arches.

Dozens of high-class nobles, merchants, and military couriers moved across the concourse, surrounded by their entourages. In the center of the grand rotunda stood the Primary Dimensional Gate—a seventy-foot archway of carved obsidian humming with swirling violet mist.

When Riser Phenex arrived, flanked by Yubelluna and Karlamine, a hush swept through the crowd.

Riser wore a tailored longcoat of dark charcoal wool lined with crimson silk, his family signet ring gleaming on his right hand. He walked with a smooth, unhurried stride, his chin held high, projecting an aura of effortless authority that caused minor devil aristocrats to part before him like water around the prow of a ship.

Behind him, Yubelluna carried herself with the lethal poise of a High-class Queen, her staff resting in a leather sling across her back. Karlamine walked in full silver-trimmed armor, her hand resting lightly on the hilt of her basalt rapier.

"Look, that's Riser Phenex," an elder noble from House Bael whispered near the ticket pavilion. "I heard he granted the Gremory girl two months of grace."

"A confident devil," another aristocrat murmured. "He doesn't look like a man troubled by a runaway bride."

Riser ignored the whispers. He reached the gate platform where a detachment of Lucifer border guards stood at attention.

The guard captain bowed deeply, presenting a stamped vellum ledger. "Lord Riser. Your transfer visa has been signed by Lord Lucifer himself. The dimensional coordinates for Kuoh Town are locked."

"Open the gate," Riser commanded smoothly.

The obsidian archway flared, the violet mist spinning into a roaring vortex of dimensional light. Without hesitation, Riser stepped across the threshold.
"""

ch[18] = """
The crossing between worlds was a tunnel of silent, shifting light.

To an ordinary devil, the dimensional rift was merely a blur of purple and gold mist that lasted a few heartbeats. But with Ember-Sight active, Riser saw the reality behind the illusion.

He saw the thick, fibrous bands of space-time anchored by ancient runes laid down by the Biblical God and the original Satans after the Great War. He saw the cold dimensional vacuum pressing against the tunnel walls, and the subtle friction where the spiritual laws of the Underworld intersected with the physical physics of the human realm.

His Heat-Absorption Core hummed, drinking the faint thermal radiation generated by the rift's friction. Not a single spark was wasted; his reserves stayed completely topped off.

Beside him, Yubelluna kept her hand near her casting focus, her senses alert for spatial turbulence, while Karlamine's knuckles remained loose on her sword grip.

"The dimensional density is thinning," Yubelluna noted, her hair floating slightly in the zero-gravity current.

"We are approaching the mortal atmospheric plane," Riser said, his golden eyes tracking the convergence of energy lines ahead. "Prepare yourselves. The air will feel heavy and wet."

A blinding flare of white light engulfed the tunnel.

The hum of dimensional magic snapped shut like an iron latch.
"""

ch[19] = """
The smell of damp pine needles and fresh rain hit Riser's senses before the glare faded from his eyes.

He stood on a stone dais in the middle of a private cedar forest. Overhead, the sky was not the artificial violet of the Underworld; it was a soft, pale grey, heavy with late-autumn rainclouds that drizzled cool mist over the evergreen canopy.

Riser drew a deep, long breath.

The air tasted of rich soil, wet bark, and the distant, chemical tang of automobile exhaust drifting from the valley below. It was cool, damp, and alive with the chaotic pulse of millions of mortal lives going about their daily routines.

"The Human Realm," Karlamine murmured, stepping off the dais and looking up at the rain through her visor. "It feels... remarkably fragile."

"Fragile on the surface," Riser said, stepping onto the gravel path that led through the trees. "Underneath, it is where the Three Factions fight their shadow wars."

Ahead through the cedar trunks stood the Phenex estate in Kuoh—a sprawling three-story mansion built in European stone and dark slate tile, enclosed by ten-foot perimeter walls topped with wrought iron. Two private security guards, reincarnated low-tier devils employed by the Phenex mortal branch, opened the iron gates with deep bows.

Riser walked into the gravel courtyard as the drizzle pattered against his crimson-lined coat.

The base of operations was secured. Kuoh Town lay just beyond the ridge.
"""

ch[20] = """
Dawn broke over Kuoh Town with pale golden light slicing through the morning mist.

Riser stood on the second-floor stone balcony of the mansion, looking down into the sprawling valley below. From this elevation, he could see the entire town: the suburban neighborhoods of red-tiled roofs, the winding commuter railway, the distant commercial district near the bay, and in the center of the valley, the sprawling grounds of Kuoh Academy.

Ember-Sight engaged with a quiet pulse of gold around his pupils.

The town was a network of hidden signatures.

To the east, near the old Shinto shrine, a subtle, cold aura of fallen angel light flickered beneath the trees—Raynare's scouts establishing their territory. In the heart of Kuoh Academy, near the ancient wooden clubhouse, four distinct demonic auras hummed: Rias Gremory's crimson pool, Akeno's hidden holy lightning, Kiba's speed signature, and the small, dense earth-core of Koneko. And beside them, erratic and clumsy, pulsed the unawakened green flame of the Boosted Gear.

Behind him, the balcony door opened softly.

Ravel stepped out, wearing a sharply tailored dark blazer and pleated skirt suitable for an academy observer, carrying a polished leather briefcase.

"Your enrollment credentials are finalized, Brother," Ravel said, handing him an ivory envelope bearing the seal of Kuoh Academy. "You are registered as a third-year transfer student from Europe, officially sponsored by the Sitri foundation. Sona Sitri has already been notified and expects your courtesy call at the Student Council office this morning."

Riser took the envelope, sliding it into the breast pocket of his tailored academy blazer. The black and white uniform fit his broad shoulders and narrow waist with aristocratic perfection.

He looked down at the town one last time, a cool, dangerous confidence settling in his chest.

"The board is set," Riser said, turning toward the stairs. "Let's go meet the student council."
"""

for i in range(11, 21):
    write_chapter(i, ch[i])
