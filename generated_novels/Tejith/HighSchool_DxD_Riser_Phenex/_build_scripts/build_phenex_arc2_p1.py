# build_phenex_arc2_p1.py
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

chapters[21] = ("The Estate on the Hill", """# Chapter 21: The Estate on the Hill

The morning mist clung to the forested bluffs above Kuoh Town, wrapping the stone towers of the western manor in cool autumn moisture.

From the second-floor dining loggia, Riser Phenex watched the sunrise break over the eastern mountain ridges. It was a pale, clean light that sliced through the damp fog, illuminating the red-tiled roofs and winding asphalt roads of the mortal valley below. The air in this high-altitude haven carried the sharp fragrance of wet pine needles, wild moss, and cold mountain soil.

Within his chest, the Nirvana Crucible rested in harmonious equilibrium. 

Three slots turned in steady alignment: the Ancestral Phenex Flame anchoring his physical resilience and pure pyromancy; the Heat-Absorption Core digesting ambient thermal energy; and Ember-Sight providing absolute clarity over the town's unseen currents. The transition across realms had settled without spiritual recoil, leaving his demonic reserves brimming with quiet density.

"The morning accounts from Lilith have been processed," Ravel announced, stepping into the loggia with a stack of bound parchment ledgers clutched against her chest. 

She wore the Kuoh Academy female uniform: a crisp white collared blouse, a tailored black vest, and a pleated crimson skirt that fell neatly above her knees. Her blonde drills were pinned back with small mother-of-pearl barrettes, and her brass reading spectacles sat squarely upon her small nose. Despite the mortal attire, her posture was that of a supreme clan chancellor.

"Lord Zeoticus formally registered your transfer with the High Council's overseas ministry," Ravel continued, pulling out a cedar chair and sitting opposite him. "The Gremory faction lodged a private complaint regarding the sixty-day grace period, claiming it violated customary tournament etiquette, but Lord Lucifer dismissed the objection within ten minutes. Officially, you are an accredited visiting scholar under the Three-Faction Academic Protocol."

Riser took a sip from his porcelain teacup. The mortal green tea was hot, vegetal, and pleasantly astringent. "And Sona Sitri?"

"Lady Sona received your diplomatic dossier at eight o'clock yesterday evening," Ravel answered, her quill ticking off items on her morning itinerary. "Her chief retainer, Tsubaki Shinra, confirmed that the Student Council will receive you in the administration building at ten sharp. Sona has arranged for your official student registration, class syllabus, and private parking permits."

"Sona plays by the book," Riser murmured, looking down at the valley where distant commuter trains crawled like silver caterpillars through the morning shadows. "She will not attempt to provoke an incident. Her priority is maintaining order on campus."

Karlamine stepped through the double oak doors, bowing from the waist. 

The blonde Knight wore the same academy uniform, though she carried herself with the rigid, watchful poise of a master swordswoman. Over her left shoulder hung a slender black leather case designed for a viola, within which rested her basalt-alloy rapier, fully shielded by runic isolating cloth.

"The carriage is ready in the lower courtyard, Lord Riser," Karlamine reported, her grey eyes sharp and focused. "Yubelluna has completed the boundary sweep. The ward stones in the perimeter walls are holding at ninety-nine percent efficiency. Siris and Xuelan have begun their morning drill cycles in the basement vault."

"Good," Riser said, setting his cup onto the saucer with a soft click. "We do not keep the Student Council waiting."

He rose from the table, smoothing the lapels of his tailored black academy blazer. The uniform fit his broad shoulders and lean torso with immaculate precision, lending him the appearance of an aristocratic prince traveling abroad. He fastened his silver cuffs and pinned his Phenex sunburst signet inside the lapel, concealed from casual mortal eyes.

They descended the grand marble staircase to the lower courtyard, where a polished black vintage sedan was waiting on the wet gravel. Two security retainers dressed in sharp mortal suits held open the rear doors with deep bows. 

Riser settled into the leather seat, Karlamine taking her place beside him with her instrument case resting across her knees. The engine purred into life with a muted, refined hum, and the heavy vehicle glided through the iron estate gates, winding down the mountain pass toward the valley floor.

Through the tinted glass, Riser observed the gradual shift in scenery. The dense cedar forests gave way to suburban developments: neat two-story houses, convenience stores with glowing signs, and groups of mortal schoolchildren in bright yellow caps walking in organized lines along the sidewalks. It was a peaceful, orderly world, entirely divorced from the ancient rivalries and blood feuds of the Underworld.

"It feels strange," Karlamine remarked softly, looking out at a group of mortal teenagers laughing near a train crossing. "They have no idea that devils and fallen angels walk their streets. They worry about test scores and morning trains while monsters hunt in their shadows."

"Their ignorance is their armor, Karlamine," Riser said, his voice calm and measured. "And it is the duty of true nobles to ensure that shadow wars do not burn down their roofs. When a Great House forgets the weight of its authority and turns to bullying mortals, it ceases to be noble."

The sedan turned off the commercial thoroughfare, entering the tree-lined boulevard that led to Kuoh Academy. Ahead, the grand brick gates of the campus rose into the autumn sky, framed by vibrant red maples and ancient ginkgo trees.

Dozens of students in matching black-and-white uniforms were streaming through the entrance, chattering loudly in groups. 

As the sleek black sedan pulled to a smooth halt before the main administration building, the chatter died down with sudden, noticeable swiftness. Mortal heads turned, eyes widening in curiosity as the liveried driver stepped out and opened the rear door.

Riser stepped onto the pavement.

The morning breeze caught his thick golden hair, rustling the fabric of his tailored blazer. He stood tall, his amber eyes scanning the campus with effortless command, radiating the natural authority of a high noble who owned the ground beneath his boots. Behind him, Karlamine stepped into step, her posture straight and formidable.

A hush fell over the courtyard. 

"Who is that?" a female student whispered behind her school bag. "Is he a foreign exchange student? He looks like a European aristocrat!"

"Look at that blonde hair... and his eyes! He looks like an actor!"

Riser ignored the murmurs of the mortal crowd. He adjusted the cuffs of his blazer and walked toward the entrance of the administration building with steady, rhythmic strides.

The first move on Kuoh's board had begun.""")

chapters[22] = ("The Student Council's Tea", """# Chapter 22: The Student Council's Tea

The corridors of Kuoh Academy's administration building smelled of polished cedar wax, fresh paper, and faint traces of lemon cleaner.

Mortal students parted like water before a ship's prow as Riser walked down the hallway, flanked by Karlamine. The rhythmic clicking of their leather boots echoed against the linoleum flooring, commanding an instinctive silence from everyone they passed. Riser kept his posture relaxed, his chin level, taking note of the architectural layout and emergency exits with practiced focus.

At the end of the second-floor corridor stood a set of double oak doors bearing a polished brass plaque: *Student Council Office*.

Riser paused before the entrance. Through the heavy wood, his newly awoken *Ember-Sight* picked up two distinct spiritual signatures. One was cool, pristine, and structured like a frozen lake of pure blue water—Sona Sitri. The other was sharp, disciplined, and coiled with the reflective precision of a silver mirror—her Queen, Tsubaki Shinra.

Riser raised his hand and knocked twice. The sound was crisp and measured.

"Enter," a calm, composed voice called from within.

Riser pushed open the door and stepped across the threshold, Karlamine following half a pace behind before coming to a disciplined halt beside the doorframe.

The Student Council office was immaculate. Tall windows looked out over the courtyard gardens, admitting a flood of soft morning light. Bookshelves lined the walls, filled with legal codices, municipal zoning regulations, and academic records arranged in alphabetical order. At the center of the room sat a large executive desk of dark walnut, completely clear of clutter except for a single leather-bound planner and an antique porcelain tea set.

Behind the desk sat Sona Sitri.

The heiress of the Great House of Sitri wore the academy uniform with severe, military precision. Her short black hair framed a pale, sharp face, and her violet eyes peered through silver-framed glasses with piercing intelligence. She did not rise immediately, nor did she display the slightest hint of emotional agitation. She observed Riser with the cold, analytical detachment of a grandmaster studying an unexpected opening move.

To her right stood Tsubaki Shinra, her Vice President and Queen. Tsubaki was tall and striking, her long black hair tied in an elegant ponytail, her brown eyes steady and watchful.

"Lord Riser Phenex," Sona said, her tone level and professional. "Welcome to Kuoh Academy."

"Lady Sona," Riser replied, executing a polite, aristocratic bow appropriate for an heir addressing an equal from the Seventy-Two Pillars. "I appreciate your prompt assistance in processing our academic credentials."

Sona gestured with a slender hand toward a pair of leather armchairs arranged before the desk. "Please, be seated. Tsubaki, prepare the tea."

"Yes, President," Tsubaki answered smoothly. She stepped to the side table, where a silver kettle hummed quietly over a concealed heating rune.

Riser took his seat, leaning back into the leather cushions with effortless poise. He rested his hands upon the armrests, his amber eyes meeting Sona's gaze without blinking. Beside the door, Karlamine remained standing at attention, her leather viola case held upright against her greave.

"Your arrival has generated considerable conversation in the capital, Lord Riser," Sona remarked, folding her hands over her desk planner. "The Gremory council spent two days debating your petition. In Lilith, they expected you to arrive in Kuoh with an army of retainers, demanding an immediate wedding ceremony. Instead, you requested an educational visa and granted Rias sixty days of preparation."

"Rumors in Lilith are drafted by old men who have spent three centuries sitting on velvet cushions," Riser said calmly. "They mistake noble swagger for mindless arrogance. A forced marriage signed under family pressure produces resentment, not strength. When I claim House Gremory's alliance, it will be because my peerage demonstrated clear, unassailable superiority before the eyes of the realm."

Tsubaki approached, setting a delicate porcelain teacup on a saucer before Riser. The steam carried the fragrance of roasted bergamot and dry black tea leaves.

"Earl Grey," Sona said, taking up her own cup. "A blend favored by mortal diplomats in Europe. I find its structure orderly."

Riser tasted the tea, finding the balance clean and properly steeped. "Order is an admirable quality, Lady Sona. Particularly when managing a joint territory shared between two ancient houses."

Sona set her teacup down with a faint clink. Her violet eyes narrowed slightly behind her lenses.

"Kuoh Town is indeed a joint territory," she said, her voice dropping into a firmer, legalistic cadence. "The Sitri clan administers civil order and academic governance, while the Gremory clan oversees the southern perimeter and stray monitoring. Under the Three-Faction treaty, your presence here is protected by the Educational Exchange protocol. However, my jurisdiction on this campus is absolute."

She leaned forward, her gaze locking onto his.

"If your retainers engage in unauthorized duels, damage school property, or disrupt the mortal student body, I will issue a formal sanction directly to the Lucifer ministry in Lilith. My friendship with Rias Gremory does not blind me to my duties as Council President, but neither will I permit an external noble to turn this campus into a private war zone."

Riser did not bristle at the warning. Instead, a faint, genuine smile touched the corners of his mouth.

"I expected nothing less from the sister of the Great Satan Leviathan," Riser said smoothly. "House Phenex respects sovereignty. My retainers have strict orders: no unauthorized magical discharge, no public displays of demonic power, and complete adherence to your academy rules. We are here as guests, Lady Sona. The only arena we will step into is the official Rating Game ground sixty days from now."

Sona studied him for several silent seconds. She had prepared a dozen legal counter-arguments, expecting the loud, boastful playboy described in Rias's frantic complaints. Facing this calm, articulate nobleman who spoke of treaties and territorial sovereignty with surgical precision, she realized the board was far more complex than she had anticipated.

"Very well," Sona said, opening her desk drawer and retrieving a leather folder containing his official enrollment documents. "Then let us complete your registration."

The first exchange had concluded, and neither player had given an inch.""")

chapters[23] = ("Sona Sitri's Cold Assessment", """# Chapter 23: Sona Sitri's Cold Assessment

The morning sunlight shifted across the polished walnut desk, casting long shadows of the porcelain teacups.

Sona Sitri opened the thick leather folder before her, her pen gliding across several carbon-copy forms with brisk efficiency. "You are enrolled as a third-year student in Class 3-A, Lord Riser. Your curriculum includes advanced political theory, world literature, and mortal economic history. Karlamine is registered as a second-year student in Class 2-B, where she will share several lecture blocks with my retainers."

"An acceptable schedule," Riser replied, reviewing the syllabus sheet handed to him. "Our mortal business holdings in Tokyo require a clear understanding of contemporary financial systems. It serves our household well."

Sona paused, capping her fountain pen with a sharp click. She pushed the papers aside, folded her hands beneath her chin, and leveled a piercing gaze at him.

"You speak of business holdings and academic theory, Lord Riser," she said, her tone cool and analytical. "Yet three days ago, our scouts reported abnormal thermal spikes in the Phenex caldera flues. Master Vulcanus ordered four wagonloads of volcanic basalt delivered to your personal armory, and your primary Queen, Yubelluna, requisitioned high-tier isolation runes from the capital guild."

Riser's expression did not waver. "A general who does not maintain his arms is a fool. In sixty days, my retainers will face a peerage that includes the Red Dragon Emperor and the Knight of the Holy-Demonic Sword. It would be an insult to our opponents if we arrived with unsharpened steel."

Sona's brow arched slightly behind her spectacles. "You speak as though you respect them."

"I respect potential," Riser answered, his voice steady as granite. "Potential without discipline is merely dangerous noise. Rias treats her peerage like an affectionate family club, shielding them from the brutal reality of our world. She believes her bloodline pride and Issei Hyoudou's raw draconic power will carry them through any trial. But in a real war, sentiment does not turn aside a blade."

Sona reached into her lower desk drawer and pulled out a folding chessboard of inlaid ebony and ivory. She set it between them, opening the hinges with a quiet snap.

"Do you play, Lord Riser?" she asked, arranging the weighted wooden pieces onto their squares.

"A gentleman of the Seventy-Two Pillars should know how to command sixty-four squares," Riser said, leaning forward.

"White or black?"

"Take white, Lady Sona," Riser offered with easy grace. "Guests should not claim the initiative on sovereign ground."

Sona did not decline. With a swift, practiced motion, she moved her King's pawn forward two squares. 

Riser responded immediately, mirroring the pawn structure to secure central tension. Over the next fifteen turns, the Student Council office grew entirely silent, save for the rhythmic, crisp clatter of weighted wooden pieces striking polished wood.

Tsubaki watched from the side table, her eyes widening slightly as the game developed. 

Sona's style was legendary among the young nobility: a dense, hyper-defensive web that lured opponents into overextending their knights before crushing them in an inescapable endgame bind. She treated the board like an engineering schematic, calculating nine moves ahead. Yet Riser did not attack blindly. He developed his bishops with patient symmetry, anchored his central pawns, and established an impenetrable defensive hedge that denied Sona's rooks any open files.

When Sona launched a calculated knight sacrifice on turn eighteen to pry open his king's flank, Riser didn't take the bait. He pivoted his bishop backward, reinforcing his defensive perimeter while leaving Sona's forward pieces stranded without support.

Sona paused, her fingers hovering above her queen. Her violet eyes narrowed.

"You play like an old general from the civil war," Sona said softly, not looking up from the board. "Every piece protects its neighbor. You waste no motion on flashy attacks."

"Flashy attacks are for amphitheater spectators," Riser replied, sliding his dark rook into the central file, cutting off her queen's retreat. "A true commander wins by controlling the space until the opponent has nowhere left to step. Your friend Rias plays with fiery emotion. She will charge forward, expecting her dragon to smash through our lines. When her vanguard is pinned, her entire board will collapse."

"Rias has a stubborn heart," Sona murmured, studying the pinned lines. "She believes freedom is something you seize by defying expectations."

"Freedom without strength is merely a delusion, Lady Sona," Riser countered calmly. "If Rias cannot overcome my peerage with a sixty-day handicap, she will be crushed the moment rogue fallen angels or Old Satan extremists target Kuoh. By granting her this time, I am testing whether she has the spine to lead a Great House."

Sona stared at the board for three long heartbeats, calculating the next seven moves in her mind. Every branch led to an unfavorable exchange of material.

She smiled faintly, toppling her white king with a gentle touch of her index finger.

"Resigned," Sona declared, looking up to meet his eyes. "A masterclass in space control, Lord Riser."

"An enjoyable contest, Lady Sona," Riser said, nodding respectfully. "I trust our understanding regarding Kuoh Academy remains equally harmonious."

Sona gathered the pieces, sliding them back into their velvet pouch. "You have your visa, your student handbook, and your campus clearance. As long as you maintain this discipline, the Student Council has no objection to your presence. But be warned: rogue fallen angels have been spotted near the eastern residential wards. If they interfere with mortal students, eliminate them quietly."

"They will be turned to ash before they hit the pavement," Riser assured her. "Good morning, Lady Sona. Vice President Shinra."

As Karlamine held open the door, Sona adjusted her glasses once more, looking down at the toppled white king on the walnut desk. 

"One final matter, Lord Riser," Sona called out softly. "My sister, Serafall, sent a telepathic dispatch from the capital this morning. She mentioned that your mother sent her three crates of candied sulfur-figs last month. She asked me to pass along her warm regards to House Phenex."

Riser paused at the threshold, glancing back over his shoulder with a faint, knowing smile. "Tell Lady Leviathan that when our Rating Game concludes in Lilith, I will deliver a fourth crate to her palace in person."

Sona's lips twitched with rare, subtle amusement. "I shall hold you to that promise. Good day, Lord Riser."

Karlamine pulled the door shut with a quiet click, and Riser strode out into the sunlit corridor, leaving the Student Council President staring after him with profound, newfound respect.""")

chapters[24] = ("A High Noble in the Courtyard", """# Chapter 24: A High Noble in the Courtyard

The central courtyard of Kuoh Academy was bathed in the crisp golden sunlight of late autumn.

Broad ginkgo trees lined the stone pathways, shedding fan-shaped yellow leaves that drifted lazily through the cool morning air. Clusters of mortal students sat on wooden benches or stood near the central fountain, chatting about upcoming exams, athletic club practices, and neighborhood gossip. 

As Riser Phenex walked across the courtyard, flanked by Karlamine, the atmosphere shifted as if a cold front had swept through the gardens.

Riser walked with the relaxed, effortless stride of someone accustomed to moving through grand palaces. His black academy blazer was unbuttoned just enough to reveal the pristine silk of his tie, and his hands rested casually in his trouser pockets. The morning breeze caught his thick golden hair, framing a face whose aristocratic angles and piercing amber eyes commanded immediate, involuntary attention.

Behind him, Karlamine carried her leather viola case with easy strength, her blonde ponytail swaying in rhythm with her boots. Her posture was that of an elite bodyguard, her sharp grey eyes scanning the perimeter with calm vigilance.

"Look at him..." a girl in a second-year uniform whispered, clutching her friend's elbow near the bicycle racks. "Is he a model? He looks like a foreign prince!"

"And the girl with the violin case... she carries herself like a martial arts champion!"

Riser paid no attention to the mortal whispers, though his hearing picked up every syllable. Through *Ember-Sight*, he was reading the energy signatures of the campus, filtering out the mundane thermal noise of mortal teenagers to focus on the supernatural anchors. 

Suddenly, near the wooden fence that separated the courtyard from the gymnasium lockers, a discordant cluster of voices broke through the air.

"Hey, look! There's a new transfer student!" a nasal voice squawked. "And who is that blonde babe behind him? Look at the legs on her!"

"Wait, is that guy a foreigner? Why is he wearing the third-year uniform?" another voice grumbled with bitter envy. "Damn pretty boys... stealing all the girls' attention on his first day!"

Riser paused, turning his gaze toward the gymnasium fence.

Huddled behind a clump of overgrown hydrangeas were three mortal boys in wrinkled academy uniforms. Two of them wore glasses—one with a round, lecherous face holding a handheld camera, the other with greasy hair parted down the middle. Between them stood a boy with spiky brown hair, brown eyes, and an expression of raw, unvarnished jealousy.

*Issei Hyoudou, Motohama, and Matsuda.* The infamous perverted trio of Kuoh Academy.

Karlamine's brow furrowed, her hand dropping instinctively toward the latch of her viola case. "My lord, those mortal insects are using vulgar language in your presence. Shall I remove them?"

"Do not waste your steel on tavern worms, Karlamine," Riser said, his tone casual and dismissive.

He stepped toward the fence, stopping ten paces away. He did not shout, nor did he release a burst of demonic heat. He simply looked down at the three boys, his amber eyes settling on them with the cold, immovable weight of a predator staring at mice in a field.

Matsuda and Motohama froze. The lecherous grins slid off their faces like melting wax. An instinctual dread seized their throats, the biological reaction of a fragile mortal recognizing an apex creature capable of snapping their spines without blinking.

"U-Uh... Matsuda... let's go," Motohama stammered, his knees trembling as he grabbed his friend's sleeve. "We're... we're gonna be late for homeroom!"

"Y-Yeah! Let's get out of here!" Matsuda squeaked, tumbling backward over his own feet as the two boys scrambled toward the safety of the main building like frightened rats.

Only Issei Hyoudou remained standing.

The brown-haired boy was trembling, his fists clenched tightly at his sides, his teeth grinding in frustration. He was terrified—his mortal instincts screamed at him to run—yet beneath that fear burned a stubborn, childish defiance. He glared up at Riser, his chest heaving with ragged breaths.

"Who do you think you are, looking down on people like that?" Issei barked, trying to sound tough despite the quiver in his voice. "Just because you have fancy hair and a nice suit doesn't mean you own this school!"

Riser didn't answer with anger. He observed the boy with detached curiosity.

Through *Ember-Sight*, Riser looked past Issei's clumsy posture, past his wrinkled collar, straight into the spiritual marrow of his left arm. There, resting beneath the boy's pulse points, was a dormant seed of ancient draconic power. It was slumbering, smothered beneath layers of mundane teenage lust and undisciplined thoughts, yet its core hummed with an unmistakable emerald resonance.

*The Welsh Dragon, Ddraig.*

To think that one of the Two Heavenly Dragons—a beast whose roar once shattered mountain ranges during the Great War—was bound to a boy who spent his mornings peeping into locker rooms. The irony was almost poetic.

"You have a loud mouth, human," Riser said, his voice quiet, smooth, and laced with absolute authority. "Learn to close it before someone tears your tongue out. A beast that barks before it can bite only ensures its own slaughter."

Issei flinched, taking a half-step back as Riser's gaze pierced straight through him. Before the boy could stammer another reply, Riser turned away, continuing his stride toward the eastern edge of the campus.

Karlamine fell into step beside him, casting one last disdainful glance over her shoulder at the shivering boy. "That human carries an erratic spiritual pulse, my King. It feels unnatural."

"It is a Sacred Gear," Riser answered quietly as they entered the shade of the forest path. "And not just any gear. The Red Dragon Emperor resides within his flesh."

Karlamine stopped in her tracks, her grey eyes widening in shock. "The Red Dragon? That vulgar boy?"

"Power chooses its vessel without regard for pedigree," Riser said, a faint, cold smile touching his lips. "Rias Gremory thinks she has found her savior. In sixty days, I will show her that an unhatched dragon is nothing more than an egg waiting to be cracked."

They walked into the deep woods, heading directly toward the Old Schoolhouse.""")

chapters[25] = ("Crimson Hair in the Old Schoolhouse", """# Chapter 25: Crimson Hair in the Old Schoolhouse

The path leading into the forest behind Kuoh Academy was overgrown with wild ivy and damp moss.

Here, the cheerful chatter of the mortal student body faded into an eerie, heavy silence. The canopy of towering cedar trees blocked out the autumn sunlight, plunging the trail into deep emerald gloom. The air smelled of wet bark, decomposing autumn leaves, and the unmistakable metallic tang of demonic territory wards.

At the end of the winding path stood the Old Schoolhouse.

It was an aging Western-style wooden building constructed during the Meiji era, its white clapboard walls peeling with age and its stained-glass windows shrouded in thick vines. To mortal eyes, it was an abandoned storage structure condemned by the town council. To supernatural senses, it was an active fortress, surrounded by double-layered Gremory barrier spells designed to repel humans while concealing demonic mana discharge.

As Riser and Karlamine stepped onto the clearing before the porch steps, the air hummed with a sharp crimson resonance.

The barrier recognized Riser's high-noble mana signature, parting like a heavy velvet curtain to grant him passage under the Educational Exchange Treaty. 

Standing at the top of the wooden porch steps, waiting for him, was Rias Gremory.

The crimson-haired heiress was dressed in the standard Kuoh Academy uniform, yet she wore it like royal regalia. Her long hair, vibrant as fresh arterial blood, cascaded down her back to her hips, framing a porcelain face drawn tight with furious aristocratic pride. Her blue-green eyes burned with hostility as she glared down at Riser, her fists clenching the fabric of her skirt.

Flanking her on either side were her retainers.

To her right stood Akeno Himejima, the Vice President and Queen. Akeno wore a serene, gentle smile upon her lips, her long black hair tied in a high ponytail with an orange ribbon. Yet through *Ember-Sight*, Riser saw the deadly reality: beneath her calm exterior, sharp, jagged threads of holy yellow lightning crackled violently beneath her demonic core, ready to be unleashed at a word.

To her left stood Kiba Yuuto, his hand resting near the waist of his trousers where a concealed dimensional sword-pouch hung, and Koneko Toujou, the diminutive white-haired Rook, who stood with her arms crossed, munching on a chocolate sweet with an expression of complete indifference.

"Riser Phenex," Rias spoke, her voice ringing across the clearing with cold fury. "You have considerable nerve showing your face on my territory."

Riser did not climb the steps. He stopped at the base of the gravel path, looking up at her with relaxed amusement. 

"Your territory, Rias?" Riser chuckled, his baritone voice smooth and untroubled. "This campus is administered under a joint pact between House Sitri and House Gremory. Sona Sitri welcomed me as an official student less than an hour ago. Unless you intend to dispute the Lucifer's personal signature on my visa, I have every legal right to walk these grounds."

Rias's jaw clenched, her blue-green eyes flashing crimson. "You think you're clever, don't you? Giving me sixty days! Relocating to Kuoh! You want to hover over my shoulder like a jailer, watching me scramble so you can drag me back to the Underworld when your petty timer expires!"

"If I wanted to drag you back by your hair, Rias, I would have brought twelve heavy carriages and demanded the match take place yesterday," Riser replied, his tone shifting into cold, immovable authority. "Your father and the council elders were eager to hold the match on fourteen days' notice. They wanted a quick slaughter to bury your embarrassment."

He stepped forward, planting his boot on the first wooden step.

"I gave you sixty days because I refuse to claim an unready bride. I gave you sixty days so that when my peerage dismantles yours in Lilith, no one in the Seventy-Two Pillars can claim you were rushed or unprepared. You despise this arranged marriage because you believe it robs you of your freedom. But tell me, Crimson Princess: what have you done to earn that freedom?"

Rias stiffened, her breath catching in her throat. "What did you say?"

"You fled to the mortal world," Riser continued, his amber eyes piercing straight through her noble facade. "You surrounded yourself with three newly reincarnated retainers who worship you, and you spend your afternoons drinking tea in a rotting clubhouse. You haven't drilled your vanguard in formation combat. You haven't taught your Rook how to handle anti-magic barriers. And your newest Pawn is a vulgar human boy who doesn't even know how to activate his Sacred Gear without tripping over his own shoelaces."

Kiba's eyes narrowed, his fingers twitching toward his hilt. "Watch your words, Lord Riser. You speak to the President of the Occult Research Club."

Karlamine stepped forward in an instant, her hand gripping the latch of her viola case, her grey eyes locking onto Kiba with lethal focus. "And you speak to the third son of House Phenex, Knight. Step back before I take your sword arm."

"Stand down, Karlamine," Riser ordered quietly, not taking his eyes from Rias.

Karlamine immediately relaxed her posture, bowing her head. "Yes, my King."

Akeno stepped forward to the porch railing, her hands folded gracefully over her stomach, her lips curving into a sweet, poisonous smile. "My, my. Lord Riser speaks with such fierce conviction. Are you certain your flames won't be extinguished by a little cold rain, Lord Phenex?"

Riser turned his gaze toward her. Through Ember-Sight, he looked straight past her polite smile, straight into the turbulent storm in her soul.

"Akeno Himejima," Riser said softly, his voice dropping into a quiet tone that only the porch could hear. "You cloak your holy lightning beneath a shrine maiden's smile because you despise the blood of the fallen angel general who fathered you. But fire and lightning are cousins in the Crucible. Until you learn to embrace both halves of your heritage without shame, your thunder will always lack a true striking edge."

Akeno's gentle smile froze entirely. Her breath hitched, her violet eyes widening in sheer, disbelieving shock. For years, her heritage as Baraqiel's daughter had been her darkest, most closely guarded secret—a wound that burned her soul every time she summoned holy lightning. To hear this supposed playboy name her lineage with calm, unblinking clarity sent a cold shock through her veins.

Rias stared at Riser, her chest heaving with indignation and newfound apprehension. Facing this composed, ruthless tactician who picked apart her peerage's deepest vulnerabilities left her completely off balance.

"My peerage is none of your concern, Riser," Rias hissed, her voice trembling with restrained power. "We will train. And in sixty days, we will crush you in the arena and tear up that disgusting marriage contract!"

"Then I look forward to seeing you try," Riser said, offering a faint, mocking bow. "Sixty days, Rias. Do not waste them."

He turned on his heel, walking back down the gravel path into the forest. Behind him, the clearing remained in heavy, breathless silence, the Gremory peerage reeling from the arrival of a King who saw through their every defense.""")

chapters[26] = ("The Red Dragon's Clumsy Wings", """# Chapter 26: The Red Dragon's Clumsy Wings

The gravel path had barely receded behind Riser when heavy, frantic footsteps pounded through the forest brush.

"President! President, are you okay?!"

A boy in a wrinkled Kuoh uniform burst through the rhododendron bushes, panting heavily with sweat dripping down his temple. Issei Hyoudou stumbled onto the clearing, his hands on his knees as he caught his breath, his spiky brown hair disheveled from sprinting all the way from the main school building.

He looked up, saw Riser and Karlamine walking away toward the forest trail, and then saw Rias standing on the porch steps with her face pale and her fists shaking with anger.

Instantly, Issei's temper flared into an uncontrolled roar.

"You!" Issei yelled, pointing a trembling finger at Riser's back. "You're the bastard who was harassing the President!"

Riser stopped. He didn't turn around immediately, merely sighing with mild boredom. "The insect returns."

Issei charged forward, his sneakers kicking up wet gravel. He threw himself between Riser and the porch steps, planting his feet in a wide, clumsy brawler's stance. His chest heaved with ragged breaths, his teeth bared in an animalistic snarl as he tried to shield Rias behind his broad shoulders.

"Issei, stop!" Rias called out from the porch, her tone laced with panic. "Do not engage him!"

"I don't care who he is, President!" Issei shouted back, his voice cracking with emotion. "I saw him talking down to you! Nobody makes the President look like that while I'm around! I'll knock that smug look right off his pretty face!"

A sudden, erratic spike of demonic mana surged through Issei's left arm. 

Deep beneath his skin, the slumbering draconic seed stirred in response to his raw, desperate anger. A burst of green light erupted from his left wrist, coalescing into a heavy, crimson-plated gauntlet adorned with two golden spikes and a large, glowing emerald jewel embedded in the back of the hand.

*The Boosted Gear.*

The gauntlet hissed, venting thin trails of emerald steam into the cool autumn air. A low, distorted chime echoed from the jewel: **[BOOST!]**

Karlamine stepped forward, her hand snapping open the leather viola case to reveal the dark basalt rapier within. "Insolent mortal! To draw an armament before a King—"

"Stand down, Karlamine," Riser said, raising a single hand.

Karlamine halted, though her blade remained half-drawn, her eyes locked on Issei's throat.

Riser turned around slowly, his amber eyes settling on the crimson gauntlet. 

The weapon was magnificent—an ancient Longinus crafted by the Biblical God, housing the soul of the Welsh Dragon, capable of doubling its wielder's power every ten seconds until their body gave out. Yet looking at the boy wielding it, Riser felt only profound disappointment.

Issei was leaning all his weight on his back heel, his center of gravity completely broken. His right guard was wide open, his ribs exposed, and his breathing was ragged and shallow. The green mana radiating from the gauntlet was turbulent and jagged, leaking into the ambient air like water pouring from a cracked bucket.

"Is this your champion, Rias?" Riser asked, not looking at the boy, but directing his words to the crimson-haired girl on the porch. "A newly reincarnated Pawn who cannot even regulate his own pulse?"

"Don't you look away from me!" Issei roared, lunging forward with a wild, telegraphic right hook aimed straight at Riser's jaw.

The crimson gauntlet whistled through the air with enough brute force to shatter a brick wall.

Riser didn't flinch. He didn't even shift his feet.

As the heavy armored fist came within three inches of his face, Riser simply swayed his upper torso two inches to the left. The crimson steel grazed empty air, the sheer momentum of Issei's overcommitted swing pulling the boy off balance.

Before Issei could recover, Riser's right hand snapped out. 

His palm struck the center of Issei's chest—not with explosive flame, but with a sharp, disciplined redirection of force. The impact jarred Issei's sternum, driving the air from his lungs with a wet gasp and sending the boy crashing backward into the damp gravel, where he skidded five feet before coming to a painful halt.

The crimson gauntlet flickered once, twice, and dissolved back into emerald mist.

Inside Issei's soul, deep within the recesses of his spiritual core, a deep, ancient draconic voice rumbled with low, resonant authority:

*[Partner... that devil is no ordinary high-class noble. His body carries ancient fire. If you swing blindly again, he will crush your heart before you can boost.]*

Issei lay on his back, clutching his bruised chest, gasping desperately for air as his eyes widened in sheer, helpless shock. He hadn't even seen Riser strike.

"You hold the breath of an ancient dragon in your flesh, human boy," Riser said, looking down at him with cold, detached pity. "Yet you swing your arms like a tavern drunkard in an alley brawl. You rely on anger to fuel your Sacred Gear, completely ignorant of the fact that emotional turbulence blinds your perception and drains your stamina before you can land a single blow."

He stepped closer, his boot stopping inches from Issei's trembling fingers.

"A weapon does not make a warrior. If you enter the Rating Game sixty days from now with nothing more than loud speeches and blind chivalry, you will not save your King. You will watch your fellow retainers fall one by one, and you will die knowing that your weakness led them to slaughter."

Issei's jaw trembled. Tears of humiliation and rage pricked the corners of his eyes, his fingers clawing into the wet mud. "D-Damn you..."

Kiba and Koneko hurried down the wooden steps, stepping between Issei and Riser. Kiba knelt beside the fallen boy, checking his pulse, while Koneko stood with her small fists clenched, her golden eyes watchful.

Rias rushed down the steps, kneeling in the dirt beside her Pawn. Her hands flared with soft crimson healing light as she placed them over Issei's bruised chest, her eyes blazing up at Riser.

"Get off my grounds, Riser," Rias whispered, her voice trembling with raw venom. "Get out!"

"Teach your Pawn how to stand before you teach him how to fight, Rias," Riser said, his baritone voice echoing through the quiet woods. "Or the arena in Lilith will be his grave."

Without waiting for an answer, Riser turned and walked down the path, Karlamine following at his shoulder. 

Behind them, the forest fell into dead silence, broken only by Issei's ragged, choked sobs as he slammed his bare fist against the unforgiving stone.""")

print("Writing chapters 21 to 26...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    words = len(content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

# Audit
print("\nAuditing chapters 21 to 26...")
audit_failed = False
for num in range(21, 27):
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
    print("\nSUCCESS: All chapters 21 to 26 meet strict word count and quality requirements!")
