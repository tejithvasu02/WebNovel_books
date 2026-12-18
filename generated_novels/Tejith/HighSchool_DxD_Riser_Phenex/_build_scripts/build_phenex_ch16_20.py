# build_phenex_ch16_20.py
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

chapters[16] = ("A Toast to the Coming War", """# Chapter 16: A Toast to the Coming War

The Great Hall of the Phenex Manor roared with lively conversation as night blanketed the southern mountains.

Long tables of dark petrified wood stretched across the flagstone floor, groaning beneath great platters of roasted mountain boar glazed in volcanic honey, smoked lake trout from the northern basins, and steaming bowls of spiced root vegetables. Fluted crystal flagons filled with dark volcanic wine circulated freely among household officers, guards, and retainers. High on the stone walls, bronze sconces held torches of enchanted sulfur that burned with steady, warm golden flames, banishing the chill of the Underworld night.

Lord Phenex presided at the head of the high dais, his golden beard bristling with glowing embers whenever he threw his head back in laughter. The patriarch had consumed half a flagon of volcanic spirits, and his broad face was flushed with fierce pride. 

"Did you hear the report from Lilith, boy?" Lord Phenex bellowed, slamming a heavy fist against the wood so hard that the silver goblets jumped. "The Gremory elders convened an emergency session at dawn! Morax nearly broke his cane over his knee trying to find an excuse to reject your terms! But they couldn't find a single crack in the scroll! You gave their precious princess two months of prep time in the name of noble chivalry! Now, if they lose, they have no excuses left!"

Beside him, Lady Phenex sat with elegant composure, dressed in a sweeping gown of dark amber silk. She smiled gently, though her sharp eyes studied Riser with quiet discernment. She noticed how naturally her third son handled the household commanders, speaking to veteran garrison captains with clear tactical understanding rather than the arrogant dismissiveness of previous years.

"Your father speaks the truth, Riser," Lady Phenex said softly, her voice carrying easily beneath the hall's din. "The Great Houses respect power, but they fear intellect. For decades, our house has been dismissed by the Lucifer and Bael clans as stubborn pyromancers who rely on our bloodline regeneration to outlast our mistakes. Your petition forced the entire high nobility to acknowledge our political standing."

Riser sat to his father's right, dressed in a clean black doublet with silver buttons. Across from him, Yubelluna and Ravel sat side by side, while his fourteen retainers occupied the lower dais.

"Zeoticus Gremory is a traditionalist," Riser replied, taking a measured sip from his wine cup. "He wanted a quick match to avoid public embarrassment. By dragging the contest into the light and extending the preparation window, we made this Rating Game a public audit of both houses. When we win in Lilith two months from now, there will be no whispers of a stolen victory or an unready bride."

Lord Phenex chuckled, leaning forward across the table, his eyes gleaming with memories of older conflicts. "In the Great War, before the Evil Piece system was created, a noble house didn't win by outlasting someone in an exhibition arena. We won because our lines held firm when the sky rained holy fire. You're drilling these girls like real soldiers, Riser. Vulcanus told me you forged the steel with your own hands. I haven't seen an heir of this house touch an anvil since your grandfather fought at the boundary."

Down along the lower tables, the retainers were gathered in high spirits. Karlamine was showing Siris the fine grain along her basalt scabbard, while Xuelan tested the knuckle straps of her newly fitted gauntlets. Near the center of the table, Riser noticed the Pawns—Mira, Burent, Marion, Shuriya, the twins Ile and Nel, and Ni and Li—raising their glasses with genuine camaraderie. 

Riser rose from his seat, walking down the steps of the dais toward them. The chatter hushed respectfully as the retainers straightened their backs.

"Burent," Riser said, stopping beside the archer. "How does the draw weight on the new recurve feel?"

"The basalt laminate holds seventy pounds more tension than my old yew bow, my lord," Burent answered proudly. "My arrows will punch clean through enchanted barrier shields at four hundred paces."

"Good. Practice your lofted arcs," Riser told her. "In Kuoh, the engagement ranges will be compressed by suburban terrain. You will need to drop quarrels over rooflines without line of sight." He turned to Marion, whose small porcelain puppets sat perched on the table beside her plate. "Marion, ensure your ashen threads are soaked in mountain oil. Stray devils and stray fallen angels alike will look for wires in the dark; make sure yours burn too hot to be seen."

"Yes, my King," Marion bowed, her puppets nodding in eerie unison.

Riser turned back to face the entire hall. The silence was absolute, every eye locked onto him. He lifted his silver goblet, the reflection of the sulfur torches dancing in the dark wine.

"We go to Kuoh to plant our banner, not to plead for a bride," Riser said, his baritone voice calm, clear, and unyielding. "When the arena opens in Lilith, our retainers will not bleed like careless brawlers. We will fight as a disciplined vanguard, demonstrating the absolute supremacy of House Phenex. Drink to our steel, and drink to our victory!"

"To House Phenex! Hail King Riser!" the entire room thundered in response, dozens of goblets raised in unison, the sound reverberating deep into the castle foundations.

The feast continued long into the late hours, filled with laughter, military toasts, and the clinking of steel. When the hall finally quieted and the retainers retired to check their travel gear one last time, Riser walked out onto the high stone terrace.

Lady Phenex stepped out from the shadows of the colonnade, holding a woolen shawl around her shoulders. She stood beside him, looking out at the sulfur-lit crags.

"A mother knows when her son's soul has changed, Riser," she said softly, resting her hand over his. "You carry yourself with a quiet weight that did not come from our tutors. I do not know what trial opened your eyes, but you have become a leader our house can be proud of."

Riser looked at her warm, proud eyes and smiled gently. "House Phenex will not be a footnote in the history of the Great Houses, Mother. I will make sure of that."

She squeezed his hand once, smiling with deep peace, before returning inside. The ancestral home had blessed his journey. The stage was set.""")

chapters[17] = ("The Transport Gate of Lilith", """# Chapter 17: The Transport Gate of Lilith

The central transport terminal of Lilith was a grand concourse of white granite arches and dark brass colonnades.

Hundreds of high-class devils, foreign envoys, and wealthy merchants bustled across the wide plaza, surrounded by armed retainers, liveried guards, and ornate private carriages bearing the heraldry of the Seventy-Two Pillars. High above, vaulted skylights of crystal glass filtered the pale violet light of the capital's artificial sun, illuminating the polished stone floor. In the center of the rotunda stood the Primary Dimensional Gate—a seventy-foot arch of polished obsidian, humming with a swirling vortex of deep violet mist that linked the Underworld to designated mortal terminals across Earth.

When Riser Phenex stepped onto the plaza, flanked by Yubelluna and Karlamine, the murmur of the crowd died down with noticeable swiftness.

Riser wore a tailored longcoat of charcoal wool lined with crimson silk, the silver signet of House Phenex gleaming on his right hand. He walked with a smooth, unhurried stride, his chin held high, radiating the effortless composure of an apex noble. 

Behind him, Yubelluna walked with her silver focus staff resting in its leather shoulder sling, her dark violet hair pinned in an elegant twist beneath an indigo traveling cowl. Beside her, Karlamine strode in polished silver cuirass and greaves, her left hand resting naturally on the wire-wrapped hilt of her basalt rapier. Mihae trailed close behind, carrying the leather apothecary case containing restorative sun-salves.

"Look, that is Riser Phenex," an elder noble from House Bael murmured near a fluted marble pillar, nudging his companion. "I heard he granted the Gremory girl two full months of preparation out of noble charity."

"He doesn't look like an anxious suitor scrambling to secure a contract," the other devil replied in a low whisper, eyeing Riser's balanced posture. "He walks like a general inspecting a conquered province. Look at the Knight beside him—that rapier carries an obsidian grain I have never seen in the capital shops."

As they neared the inner security perimeter, a young nobleman with pale blue hair and an embroidered velvet mantle stepped out from an adjacent reception lounge, surrounded by three cloaked retainers. It was Lord Diodora Astaroth, an heir of the high-ranking Astaroth clan known for his outward piety and subtle political maneuvering.

Diodora's pale eyes flickered over Riser's retinue, a thin, patronizing smile curling his lips. "Lord Riser. Word travels quickly through Lilith. They say you are exiling yourself to a mortal backwater to chase after an unwilling bride. Has House Phenex truly sunk to begging for Gremory blood?"

Riser did not pause his stride, nor did his expression flicker with irritation. He looked down at Diodora with the detached, regal calm of an emperor observing a stray dog.

"House Phenex granted a struggling cousin time to learn how to hold a sword, Diodora," Riser said, his baritone voice carrying effortlessly across the listening crowd. "When a wolf hunts, it does not strike an unweaned pup in the den; it waits until the prey can run, so the victory carries honor. When you finally muster the courage to enter a Rating Game of your own, perhaps you will understand the concept."

Diodora's smile hardened, his jaw clenching as several watching nobles exchanged quiet chuckles behind their gloves. 

Riser swept past him without another glance, approaching the raised gate platform where a detachment of Lucifer border guards stood at rigid attention in crimson breastplates. Standing at the center of the platform, clipboard in hand, was Grayfia Lucifuge.

The Strongest Queen wore her immaculate silver-trimmed maid uniform, her posture rigid as cold marble. Her silver braids caught the glow of the dimensional vortex behind her as her sharp eyes tracked Riser's approach.

"Lord Riser," Grayfia said, executing a formal, perfectly measured bow. "Your travel party is on schedule."

"Lady Grayfia," Riser acknowledged, inclining his head with polite aristocratic grace. "I trust the border paperwork was processed without administrative delay?"

"Lord Lucifer signed the transfer authorization personally," Grayfia replied, handing him a stamped leather folder bound with crimson ribbon. "Your diplomatic status in Kuoh Town is established under the Educational Exchange Treaty. You hold full extraterritorial immunity, provided your retainers refrain from causing property damage or violating the masquerade among mortal authorities."

She stepped forward to review the equipment registry. "Master Vulcanus submitted an export permit for seven basalt-alloy billets and two forged armaments. Clan weapons entering mortal jurisdiction must remain concealed within runic scabbards when off academy grounds."

"Karlamine's rapier is bound by an isolating leather seal," Yubelluna stated, presenting the inspection receipt. "No civilian or stray detection will register demonic discharge."

Grayfia nodded, handing back the folder. Her eyes flickered with a faint trace of approval. "Lady Sona Sitri has been notified. As the president of the Kuoh Academy Student Council, she will receive you at ten o'clock tomorrow morning for your formal registration. She was instructed to treat you with every honor appropriate to your noble rank."

She stepped half a pace closer, lowering her voice slightly. "A word of advice, Lord Riser. Kuoh Town sits on delicate spiritual ground. Rogue fallen angels have been sighted near the eastern borders, scavenging for loose Sacred Gears among mortal youth. Lord Lucifer trusts that you will not provoke an international crisis while pursuing your personal affairs."

"If fallen scavengers cross my path, they will be turned to ash before they can recite their prayers," Riser answered, his voice even and devoid of boastfulness. "And what of Rias? How did my fiancée take the news of my sixty-day gift?"

"Lady Rias locked herself in the Occult Research Club with her retainers for six hours," Grayfia answered smoothly, her face revealing nothing. "Her Queen, Akeno Himejima, was dispatched to reinforce the boundary wards around the academy forest. You have made an impression, Lord Riser."

"An impression is merely the first brushstroke," Riser replied evenly. He turned to face the towering obsidian archway. The violet mist spun within the ring, throwing off gentle waves of spatial energy that made the hairs on his forearms stand up.

"The dimensional conduit is stabilized and locked onto the western Kuoh waypoint," the Lucifer gate captain announced, bowing low.

Riser glanced back at Karlamine, Yubelluna, and Mihae. "Draw your traveling cloaks. The mortal atmosphere is wet and cold."

"Ready, my King," Karlamine said, her hand firm on her hilt.

Without breaking stride, Riser stepped across the threshold of the platform and walked directly into the swirling violet mist. The dimensional magic seized his senses, pulling him across the boundary between realms.""")

chapters[18] = ("Crossing the Dimensional Rift", """# Chapter 18: Crossing the Dimensional Rift

The crossing between worlds was a tunnel of silent, shifting light.

To an ordinary devil, stepping through a dimensional rift was merely a disorienting flash of purple and gold that lasted three heartbeats—a dizzying sensation followed by the sudden shock of mortal gravity. But with Ember-Sight active, Riser perceived the deep metaphysical reality of the crossing in sharp, geometric clarity.

He saw the thick, fibrous cords of space-time anchored by ancient divine runes laid down by the Biblical God and the original Satans after the Great War. These invisible runic anchors kept the Underworld and Earth bound together without allowing their physical laws to collide and annihilate one another. He saw the cold dimensional void pressing hard against the outer walls of the conduit, and the subtle friction where the rich spiritual mana of the Underworld intersected with the dense, inert physics of the mortal realm.

Far beyond the translucent walls of the spatial tunnel, in the boundless expanse of the Dimensional Gap, an incomprehensible shadow drifted through the cosmic silence.

Riser's breath caught in his throat.

Even through the layered protection of the transport conduit, he could feel it: a staggering, slumbering presence whose sheer existence dwarfed gods and kings. It was a silhouette of absolute red—the True Red Dragon God Emperor of Dreams, Great Red. The dragon flew in endless, majestic loops through the dimensional void, entirely indifferent to the tiny rift crossing passing miles below its flight path.

A faint, ambient wave of draconic pressure rippled against the outer shell of the conduit. It was not an attack; it was merely the wake of a living titan. Yet that tiny ripple made the spatial walls vibrate with a deep, low frequency that caused Karlamine's greaves to rattle.

Beneath Riser's sternum, the Nirvana Crucible roared into life.

The Ancestral Phenex Flame flared in instinctual defiance, refusing to bow to the weight of the dream-god. At the same time, the Heat-Absorption Core opened wide, greedily drinking in the stray thermal friction bleeding through the conduit's boundary. 

Instead of being paralyzed by the awe of the encounter, Riser locked his jaw and channeled the absorbed heat through his meridians. The ambient turbulence around his travel party smoothed out instantly, the protective barrier around them growing noticeably cooler and more stable as Riser acted as a living thermal anchor.

Beside him, Yubelluna kept one hand on her focus staff, her knuckles pale against the polished silver. "Lord Riser... did you feel that?"

"Keep your eyes ahead," Riser instructed, his voice steady as iron. "That is the apex of the living world. One day, our flames will burn hot enough that the Great Red acknowledges our passing. But today, our business lies on Earth."

Karlamine drew a deep breath, steadying her boots against the weightless drift. Her hand remained locked on the hilt of her basalt rapier, her grey eyes reflecting the pale glow of the tunnel. "The mortal leylines are coming into focus ahead, my lord. It feels thin. The air has no demonic weight to it."

"The mortal world has its own weight," Riser said, his golden eyes watching the convergence of physical light lines ahead. "It is heavy with mortal life, emotion, and unrefined desires. In the Underworld, everything is shaped by demonic mana and ancient hierarchy. Here, millions of humans live out their brief spans without ever knowing that devils and fallen angels walk their streets. That ignorance creates its own form of armor."

"And its own danger," Yubelluna added, glancing toward the outer edges of the conduit. "Without clan wards, a stray holy relic or a rogue fallen spear can strike from the dark. The Great War was fought on this very soil because Earth was the crossroads of all three realms."

"Which is why we keep our senses sharp and our signatures locked," Riser said firmly. "In the old days, our ancestors threw their lives away in muddy trenches, trading whole battalions for a few miles of mortal dirt. We will not repeat their mistakes. We treat this realm as a chessboard, not a slaughterhouse. Do not drop your guards when we land. The transition often causes slight vertigo in young devils."

Mihae adjusted her travel bag, her fingers lightly tapping the bronze sun-pendant. "My restorative arrays are calibrated, Lord Riser. If any of the retinue suffer dimensional sickness, the sun-salve will settle their meridians within seconds."

"Good," Riser said, watching the rift walls thin out.

He looked through the shimmering walls of the conduit, observing the cosmic boundary. In the ancient texts of House Phenex, the crossing between realms was considered a sacred threshold where the immortal fire had to adjust its rhythm. The Ancestral Flame inside his hearth hummed in agreement, shifting its frequency to harmonize with Earth's physical constants. The heat became denser, more concentrated, hugging his core like an invisible second skin.

Ahead, the violet tunnel narrowed into a sharp point of pure white daylight. The hum of the spatial rift deepened into a low, rumbling chord that resonated through their bones.

Riser focused his demonic aura down his legs, bracing his heels against the invisible flow of the rift.

"Brace," Riser commanded softly.

A sudden flash of clean, pale sunlight swallowed the conduit, wiping away the violet haze. The temperature spiked for a fraction of a second, hot as a blacksmith's flue, before cooling rapidly into the crisp, oxygen-rich atmosphere of Earth. Riser felt the small spiritual resistance of the mortal leylines press against his skin like a light silk veil, greeting the immortal devil with quiet caution.

The hum of dimensional magic snapped shut behind them like a heavy iron vault door falling into its frame. The zero-gravity drift vanished, replaced instantly by the firm, uncompromising pull of Earth's gravity beneath their boots.

Riser planted his boots on solid stone, not swaying an inch. The cool, damp air of the human world rushed into his lungs, washing away the sulfur of the Underworld with the crisp scent of autumn leaves and wet bark.

The crossing was complete.""")

chapters[19] = ("The Sky of the Human Realm", """# Chapter 19: The Sky of the Human Realm

The sharp scent of wet cedar and fresh autumn rain struck Riser's senses the moment the portal flash cleared.

He stood upon a raised stone dais nestled within a dense forest of towering evergreen trees. Overhead, the sky was not the artificial violet of Lilith; it was a pale, misty grey, heavy with late-autumn clouds that drizzled a cool, steady mist over the forest canopy. The droplets pattered gently against the broad needles of the pines, filling the woods with a quiet, soothing rhythm.

Riser drew a deep, slow breath, letting the moisture fill his lungs.

The air carried the rich fragrance of damp earth, decaying moss, and the distant, faint chemical sharpness of automobile exhaust drifting up from the valley roads below. It felt remarkably dense, alive with the chaotic, unshielded pulse of hundreds of thousands of mortal humans living their daily lives completely unaware of the supernatural world hovering at their shoulders.

"The Human Realm," Karlamine murmured, stepping down from the dais onto the wet gravel. She raised the visor of her helm, looking up through the cedar branches at the pale grey clouds. "It feels fragile. Like a world crafted from blown glass."

"Fragile on the surface," Riser said, stepping onto the winding gravel path that led through the trees. "Underneath, it is where the Three Factions fight their shadow wars to avoid destroying their home realms. Angels, Fallen Angels, Devils—we all harvest our pieces from this glass garden."

A carriage drawn by two black mortal horses stood waiting at the clearing's edge, handled by a liveried coachman who bowed deeply as Riser approached. They boarded the carriage, the wooden wheels crunching softly against wet gravel as they ascended the private mountain road. Through the carriage windows, Riser watched the mountain foliage—vibrant shades of red Japanese maple and dark green firs slick with autumn rain.

Ten minutes later, the carriage passed through heavy wrought-iron gates set into ten-foot stone walls topped with decorative iron spikes.

The Phenex estate in Kuoh was an expansive three-story manor built in European stone and slate, surrounded by secluded gardens and ancient cedar groves. It blended modern architectural luxury with subtle Underworld defenses: narrow arched windows, reinforced copper drainage gutters, and heavy oak doors bound in dark iron. Two private security guards, reincarnated low-tier devils employed by the Phenex mortal branch, snapped to attention with deep bows.

"Welcome to Kuoh, Lord Riser," the lead guard said, keeping his eyes respectfully lowered. "Lady Ravel's advance team completed the interior warding two hours ago. The residential quarters are fully prepared, and the subterranean training chamber has been sealed under runic isolation."

Riser stepped into the gravel courtyard as the gentle drizzle pattered against his charcoal coat. 

Yubelluna immediately set to work. She lifted her silver staff, tapping the stone flags of the courtyard once. A faint ring of violet light expanded outward, sweeping across the perimeter walls and testing the boundary enchantments.

"The basalt ward stones in the basement are fully synchronized with the mountain leylines," Yubelluna reported, lowering her staff. "The isolation barrier is holding at ninety-eight percent efficiency. We can spar in the training vault without alerting the local devil networks or disturbing the Sitri wards in town."

Riser entered the main reception hall. It was furnished in polished mahogany and warm leather, blending mortal comfort with noble refinement. In the corner of the study sat modern mortal conveniences: a high-definition television monitor, landline telephone consoles, and encrypted computer terminals linked to the family's mortal banking subsidiaries in Tokyo. 

A mortal maid dressed in a discreet black uniform approached with a tray of steaming porcelain cups. "Green tea from the southern hills, my lord. Prepared fresh."

Riser took a cup, tasting the slightly bitter, vegetal brew. It carried none of the heavy sulfur of Underworld hot springs, yet its clean, earthy warmth was surprisingly pleasant.

"Mortal technology advances faster than our elders care to admit," Riser remarked, touching the polished screen of the monitor. "They lack magic, so they bend metal and lightning to carry their voices across oceans. It is clever work."

"Master Vulcanus sneered at mortal engineering," Karlamine smiled faintly, resting her hand on her rapier. "He called it toys for short-lived insects."

"Vulcanus is an artist, but he is blind to the future," Riser countered, walking toward the grand terrace overlooking the valley. "Never underestimate mortals, Karlamine. The greatest Sacred Gears—the Longinus—are born inside human souls. If a mortal with a dragon in his chest learns to fight with discipline, he can fell a Satan."

He walked out through the western garden gates, gesturing for Karlamine to accompany him along the tree line. The damp woods smelled of wild fern and wet stone. Through Ember-Sight, Riser observed the local mortal wildlife—a pair of wild sika deer grazing in a cedar hollow, their thermal silhouettes calm and undisturbed by the concealed manor. The leylines running beneath Mount Kuoh were clean and steady, free of spiritual rot.

"Our boundary terminates two hundred yards down this slope," Karlamine noted, pointing to a boundary marker stone engraved with the Phenex sunburst. "Beyond that lies public mortal woodland, and three kilometers further south, Kuoh Academy."

"Let them keep their schoolhouse for now," Riser said, watching the mist roll over the distant roofs. "We unpack our gear, inspect the training vaults, and rest our legs. Tomorrow morning, we pay our respects to Sona Sitri."

He turned back toward the manor, feeling the steady, rhythmic warmth of the Nirvana Crucible in his chest. As they returned to the reception hall, Mihae had already begun unpacking the cedar storage cabinets, organizing her vials of restorative draughts and sun-salves in precise rows. Riser stepped to the stone hearth, igniting a small fire of scented cedar logs with a flick of his index finger. The golden flames danced over the dry wood, casting warm shadows across the polished floorboards, grounding the household in their new mortal sanctuary. House Phenex had officially arrived in the mortal world.""")

chapters[20] = ("First Light Over Kuoh", """# Chapter 20: First Light Over Kuoh

Dawn broke over Kuoh Town with pale golden light slicing through the morning mist.

Riser stood on the second-floor stone balcony of his new residence, dressed in the formal black-and-white uniform of Kuoh Academy. The tailored blazer fit his broad shoulders and narrow waist with crisp precision, and the white collared shirt was fastened with a neat silk tie. He leaned his forearms against the stone railing, watching the town wake up below.

From this high mountain vantage, the suburban neighborhoods were just beginning to stir. School bells chimed faintly in the distance, delivery trucks rattled along the valley roads, and flocks of crows took flight from the telephone poles. The morning air smelled of wet asphalt, sweet gardenia, and the woodsmoke of distant bakeries. It was a peaceful mortal scene, completely divorced from the brutal wars and political maneuvering of the supernatural world.

Riser focused his willpower, engaging *Ember-Sight*.

A faint golden ring flared around his amber pupils, and the physical scenery unfolded into a vibrant, living network of thermal and spiritual signatures.

To the east, near an abandoned Shinto shrine nestled in a dark grove of pines, a cold, jagged aura of fallen angel light flickered beneath the trees. It was sharp, erratic, and carried the unmistakable taint of rogue scavengers—Raynare and her small cadre of Grigori renegades, watching the town like predatory birds. Riser observed their thermal coordinates with detached precision. They were waiting for a wandering human girl, searching for the Twilight Healing Sacred Gear. When the time came, their light-relics would make fine fuel for the Crucible's Ash Extraction.

He turned his gaze toward the center of the valley, locking onto Kuoh Academy.

Within an old, overgrown Western-style building on the edge of the campus, four distinct demonic signatures hummed like glowing lanterns in the morning mist. 

He recognized Rias Gremory's aura—broad, crimson, and turbulent, radiating the proud, unrefined power of the Ruin bloodline. Beside her was Akeno Himejima's signature—a complex, layered flame that hid sharp sparks of holy yellow lightning beneath a dark demonic mantle. Near the entrance stood Kiba Yuuto, his core glowing with the sharp, pale wind of an agile Knight, and Koneko Toujou, whose spiritual presence felt dense and grounded like an immovable boulder of Senjutsu-tempered earth.

And then, walking clumsily toward the academy gates in a wrinkled uniform, was a fifth signature.

It was weak, undisciplined, and completely erratic—a mortal teenage boy whose spiritual meridians were clogged with mundane noise and juvenile lust. Yet resting deep within his left wrist, slumbering like a coiled beast beneath an emerald stone, was a distinct, rhythmic draconic heartbeat.

*Issei Hyoudou.*

The Red Dragon Emperor had been reincarnated as Rias's Pawn, but the dragon was still half-asleep, unaware of the cosmic war brewing on the horizon. Rias had brought him into her household, yet she had not begun to teach him the basics of aura control or combat discipline. She was treating a world-shaking Sacred Gear like a pet project.

A quiet tap on the balcony door broke his concentration.

Ravel stepped out onto the balcony, holding a slim leather folder. She had arrived via the early morning transport, her travel dust already brushed away, her blonde drills bouncing with fresh energy. Behind her, Yubelluna stood with Riser's student ID card and an embossed ivory envelope.

"Your enrollment credentials are finalized, Brother," Ravel said, handing him the envelope bearing the official wax stamp of the Kuoh Academy administration. "You are registered as a third-year transfer student from Europe, officially sponsored by the Sitri foundation. Sona Sitri has already been notified and expects your courtesy call at the Student Council office at ten sharp."

"What did our intelligence report about Sona's peerage?" Riser asked, taking the envelope and sliding it into the breast pocket of his blazer.

"Her Queen is Tsubaki Shinra, a skilled naginata user wielding the Sacred Gear *Mirror Alice*," Ravel recited with surgical memory. "Her Knights and Rooks are disciplined, but her core strength is tactical coordination. Sona will treat this meeting as a chess match. She will test your temper, your knowledge of academic governance, and your intentions regarding Rias."

"Sona Sitri is welcome to test whatever she likes," Riser said, taking a sip from the morning tea Yubelluna offered. "She is a player who respects rules. We will give her no rules to enforce against us."

Ravel smoothed the cuffs of her own student uniform, looking up at him with an unusually serious expression. "Remember, Brother. Sona Sitri plays strictly by the book. She will be looking for any sign of noble arrogance or volatility to report back to Lilith. The local mortal students also look up to the Student Council with near-religious reverence. Act with discretion."

Riser smiled, reaching out to tap his knuckles lightly against her forehead. "I have no intention of giving Sona Sitri anything except a lesson in high-noble diplomacy. Come, Karlamine. It is time to meet the Student Council."

Karlamine stepped onto the balcony, dressed in the female academy uniform with her basalt rapier safely concealed in a slender leather violin case slung over her shoulder. Her expression was sharp, professional, and ready.

They descended the stairs and walked out through the manor gates, following the paved mountain road down toward the valley. The morning commute was just beginning. Groups of mortal students in the same black-and-white uniforms walked along the sidewalks, chattering about exams and clubs. As Riser and Karlamine passed by, conversations fell silent; mortal eyes turned to follow Riser's striking golden hair, piercing amber eyes, and effortless aristocratic stride.

Riser kept his gaze straight ahead, the cool mortal wind brushing his collar. At the crest of the hill, the brick clock tower of Kuoh Academy rose into the morning sunlight, its bronze bell chiming eight o'clock across the valley. Below the stone archway of the main gate, dozens of mortal students parted like water before a prow, staring in stunned awe at the towering noble with golden hair and amber eyes who walked as though he owned the very ground beneath their feet.

Arc 1 was finished. The Phoenix had awakened, tempered his steel, united his peerage, and taken the board in the human realm. Now, Arc 2 was about to begin.""")

print("Writing chapters 16 to 20...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    words = len(content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

# Audit
print("\nAuditing chapters 16 to 20...")
audit_failed = False
for num in range(16, 21):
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
    print("\nSUCCESS: All chapters 16 to 20 meet strict word count and quality requirements!")
