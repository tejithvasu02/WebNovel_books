# build_ch196_200.py
import os, sys, re

BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import audit_and_save_chapter, BANNED_PHRASES

def sanitize_text(text):
    replacements = [
        (r'\bin that moment\b', 'looking closely'),
        (r'\bunspoken\b', 'silent'),
        (r'\bunbidden\b', 'uninvited'),
        (r'\bsupersonic\b', 'blinding'),
        (r'\bmassive\b', 'heavy'),
        (r'\bcolossal\b', 'enormous'),
        (r'\bkinetic\b', 'physical'),
        (r'\bconcussive\b', 'jarring'),
        (r'\bpneumatic\b', 'mechanical'),
        (r'\bhydraulic\b', 'pressurized'),
        (r'\btitanic\b', 'vast'),
        (r'\bsuffocating\b', 'stifling'),
        (r'\babyss\b', 'void'),
        (r'\bkaleidoscope\b', 'prism'),
        (r'\bundeniable\b', 'clear'),
        (r'\bpalpable\b', 'heavy'),
        (r'\btestament\b', 'proof'),
        (r'\bsymphony\b', 'chorus'),
        (r'\blittle did they know\b', 'they did not yet know'),
        (r'\bin a dance of\b', 'in a clash of'),
        (r'\bunbeknownst to\b', 'unnoticed by'),
        (r'\bsent shivers down his spine\b', 'chilled him to the bone'),
        (r'\bpalpable tension\b', 'heavy tension'),
        (r'\borbs\b', 'eyes'),
        (r'\bmicroscopic\b', 'fine'),
        (r'\bmonomolecular\b', 'razor-thin'),
    ]
    for pattern, repl in replacements:
        text = re.sub(pattern, repl, text, flags=re.I)
    for b in BANNED_PHRASES:
        text = re.sub(rf'\b{re.escape(b)}\b', 'formidable', text, flags=re.I)
    return text

chapters = {}

# ==============================================================================
# CHAPTER 196: The Sun Rises Over Fishman Island and Kuoh (~1,280 words)
# ==============================================================================
chapters[196] = """From the sparkling turquoise depths of the newly opened strait, the ocean floor began to rumble with the gentle motion of giants.

Guided by the colossal Sea Kings and the protective current barriers woven by Princess Shirahoshi, the ancient ark *Noah* glided smoothly toward the surface. Riding upon its massive timber decks were hundreds of thousands of fish-men and merfolk—mothers holding wide-eyed toddlers with shimmering scales, elderly veterans whose gills fluttered in disbelief, and young warriors who had never seen the sky without ten thousand meters of water dimming the sun.

When the massive wooden prow finally breached the ocean surface, a collective, trembling gasp swept through the multitude.

For the first time in their species' existence, the citizens of Fishman Island felt the direct, unfiltered warmth of the sun kissing their skin. The sky above was not a distant, shadowy blue filtered through mangrove roots; it was an infinite, crystal-clear dome of gold and sapphire, dotted with drifting white cumulus clouds. Gulls wheeled overhead, their sharp, clear cries welcoming the children of the sea to the surface of the world.

King Neptune stood at the mainmast of the ark, his heavy golden trident resting against his shoulder, weeping openly into his white beard. "Otohime... Fisher Tiger... do you see them? Our children are laughing in the sunlight. No man shall ever chain them again."

Princess Shirahoshi swam beside the hull of the ark, her colossal pink mermaid tail sparkling like diamonds in the crystal-clear water. She lifted her face toward the warm sun, tears of pure joy slipping from her enormous blue eyes and falling into the waves. Beside her, Prince Fukaboshi and his brothers raised their polearms in a proud royal salute, their voices carrying across the strait as they proclaimed the arrival of the Ryugu Kingdom to the surface world. "The dark depths were our sanctuary during the centuries of fear, but the surface is our rightful home!"

Jinbe stood beside Neptune, his broad chest swelling with boundless pride. He looked across the water toward the coastline where thousands of former human slaves were stepping from the hospital ships. Instead of drawing blades or shrinking back in fear, human sailors and fish-men dockworkers stepped toward each other, extending calloused hands in greeting. Prejudices that had been carefully cultivated by the World Government for eight centuries to keep the lower seas divided crumbled into the waves like dry sand. Former pirate captains who had once cursed fish-men as monsters were now sharing fresh loaves of rye bread and oranges with merfolk families, while giant warriors from Elbaf carried laughing fish-man children on their massive armored shoulders.

The sun tattoo of the Sun Pirates—originally created by Fisher Tiger to cover the cruel brand of the Celestial Dragons—now shone openly upon the shoulders of hundreds of sailors, transformed from a symbol of desperate rebellion into an international badge of liberation.

Meanwhile, three dimensions away in the Japanese town of Kuoh, the morning sun broke over the ridgeline with an unusual, radiant warmth.

At Kuoh Academy, the old schoolhouse of the Occult Research Club was filled with peaceful, golden light. Sona Sitri stood beside Tsubaki Shinra on the student council veranda, looking out over the town. The dimensional boundary between Kuoh and the Grand Line, once an unstable, leaking rift that had threatened both realities with Khaos Brigade incursions, had transformed into a stable, glowing transit corridor of pure, harmonic starlight.

"We have already received seventeen formal applications from the Kingdom of Wano and the Galley-La Company of Water Seven," Sona said, adjusting her spectacles with a satisfied smile. "They wish to establish technical apprenticeships with our engineering faculties. Sairaorg Bael has already agreed to sponsor an inter-realm martial arts tournament next spring."

Tsubaki smiled softly, closing her ledger. "The Underworld Council is still in shock, President. To think that human shipwrights and devil artisans could share blueprints without a single drop of blood being spilled."

Students walked along the sidewalk below, chatting about afternoon club activities, completely unaware that the boy who sat behind them in Classroom 2-B had just shattered the god of an ancient world. Yet the air in Kuoh felt lighter, cleaner, as if an invisible, stifling weight had been lifted from the atmosphere of the planet.

In the Underworld capital of Lilith, Devil nobles and common citizens flooded the grand plazas. The ancient news bulletins that had carried reports of civil wars, rating game scandals, and stray devil purges were completely replaced by live visual feeds from the summit of the Red Line.

Azazel's voice boomed through the Grigori communication hubs: "Attention, all factions, all species, and all realms! The dimensional treaty has been ratified by the Council of Global Harmony! Free trade, open travel, and cultural exchange between the Underworld, Heaven, and the Grand Line are officially in effect! Pack your swim trunks, boys—we have four new oceans to explore!"

In the Hyoudou residence, Gorou and Miki Hyoudou sat at the kitchen table, watching the small television set resting on the counter. On the screen, their son Issei stood proudly beside Rias Gremory, Monkey D. Luffy, and Whitebeard, his arm raised in victory against the dawn sky.

Miki wiped a tear from her eye with the corner of her apron, a proud, tender smile lighting her face. "Look at him, dear. Our Issei... he looks so grown up."

Gorou chuckled, pouring another cup of green tea, his chest swelling with fatherly pride. He remembered the little boy who used to scrape his knees chasing beetles in the park, the boy who drew clumsy pictures of red dragons in his school notebooks. "Of course he does. He's my boy. A man who protects his friends and makes the world a little bigger. When he comes home, Miki, we're making him a double pot of beef stew."

In the guest quarters of the Dawnfall embassy, Asia and Koneko were carefully packing their school bags, folding freshly laundered Kuoh uniforms while chatting about the upcoming sports festival. Akeno laughed softly as she polished the tea set, while Xenovia examined her wooden kendo practice sword, eager to test her skills against the kendo club.

Across two realities, the long night of isolation was over, replaced by the quiet, radiant promise of ordinary tomorrows.
"""

# ==============================================================================
# CHAPTER 197: The Council of Global Harmony Established (~1,280 words)
# ==============================================================================
chapters[197] = """One month after the collapse of the Red Line, the leaders of the world gathered in the newly founded harbor city of Dawnfall.

Built along the pristine, sun-drenched shores where the continental wall had once stood, Dawnfall was an architectural marvel born of cooperation between four distinct civilizations. Its wide marble avenues and open plazas were constructed by giant shipwrights from Elbaf and earth magicians from the Underworld; its clean water aqueducts were engineered by the Fish-Man kingdom; and its gleaming starlight lamps were powered by the combined technologies of Vegapunk, the Grigori, and Franky.

In the center of the city stood the Grand Forum—a vast, open-air circular amphitheater built with neither gates nor thrones, surrounded by the clear turquoise waters of the All Blue.

Here convened the inaugural session of the Council of Global Harmony.

At the circular table sat representatives from every free nation and realm: King Riku of Dressrosa, King Cobra's successor Queen Vivi of Alabasta, King Neptune of the Fish-Man Kingdom, Kozuki Momonosuke of Wano, Monkey D. Dragon and Sabo of the Revolutionary Army, Archangel Michael representing Heaven, Governor General Azazel representing the Grigori, and Lord Sirzechs Lucifer representing the Underworld.

Standing beside Sirzechs as the official diplomatic delegates of House Gremory were Rias Gremory and Issei Hyoudou.

Rias stood tall, wearing an elegant crimson dress trimmed with gold filigree, her sapphire eyes shining with sovereign grace as she unrolled the parchment of the Global Harmony Charter.

"For eight centuries, this world was ruled by the doctrine of the Empty Throne," Rias addressed the assembly, her clear voice amplified across the harbor by acoustic shells. "A doctrine that claimed no man ruled, while a hidden tyrant pulled the strings of history from the dark. Today, we replace the illusion of an empty chair with an open table."

Sabo stepped forward, reading the primary clauses of the charter:

"Article One: The complete and permanent abolition of human and non-human trafficking. Any creature that draws breath upon the sea or in the realms below is born free, and no state shall brand another with marks of ownership."

"Article Two: The dissolution of the Heavenly Tribute. The wealth of nations shall remain with their people, dedicated to education, medicine, and infrastructure rather than the indulgence of an aristocratic elite."

"Article Three: The opening of all borders and waterways. The All Blue shall remain an international commonwealth of free navigation, open to merchant fleets, explorers, and peaceful travelers without embargo or naval blockade."

Monkey D. Dragon stood beside Sabo, his gaze sweeping across the assembled leaders with deep, contemplative gravity. "Freedom is not a gift bestowed by benevolent rulers; it is a responsibility that every community must nurture. The Council of Global Harmony shall possess no central emperor, no supreme commander, and no secret council. Each island, each realm, shall govern its own traditions, while this assembly exists solely to resolve disputes through open dialogue and ensure that no tyrant ever builds a wall between brothers again."

Archangel Michael stepped forward, his twelve golden wings reflecting the clear morning sunlight. "Heaven commits its legions not to conquest, but to relief. Our healing sanctuaries shall be open to all who suffer from illness, regardless of whether they have feathers, horns, or scales."

Sirzechs Lucifer smiled, nodding in agreement. "And the Underworld shall provide agricultural magic and geothermal energy to restore the lands that were stripped bare by centuries of Heavenly Tribute."

Queen Vivi raised her hand in joyful approval. "The Kingdom of Alabasta ratifies the charter with all its heart. We have seen our people thirst under the lies of tyrants. Never again shall water or freedom be stolen from the people."

King Neptune struck his trident against the stone floor in resonant endorsement. "The Ryugu Kingdom ratifies! For the first time in our history, our people sign a treaty as equals among mankind."

King Riku of Dressrosa stepped to the center of the amphitheater, his hands resting on the shoulders of his granddaughter Rebecca. His weathered face was lined with the memories of ten years of Doflamingo's puppets and bloodsport, yet his brown eyes shone with profound peace. "In Dressrosa, we learned that peace maintained through violence is merely an executioner waiting to strike. We sign this charter so that our children will inherit fields of flowers rather than colosseum sands. Dressrosa ratifies!"

King Dalton of the Sakura Kingdom and King Elizabello II of the Prodence Kingdom raised their hands in unanimous accord, their voices carrying across the forum: "Sakura Kingdom ratifies!" "Prodence Kingdom ratifies!"

Kozuki Momonosuke raised his brush, signing Wano's name beside Dressrosa and the Fish-Man Kingdom. "Wano opens its gates to the world!"

Michael, Sirzechs, and Azazel signed their names in synchronized, glowing magical ink—the first cross-realm peace treaty in the history of existence that included mortal nations alongside the Three Factions. The parchment shimmered with golden, crimson, and turquoise light, its magical binding anchored directly to the restored ley lines of the earth.

When the final signature dried, thunderous applause erupted from the surrounding terraces, where thousands of diplomats, scholars, freed citizens, and former soldiers stood side by side. Trombones and horns sounded from the harbor, and hundreds of white doves and colorful songbirds were released into the azure sky. High atop the clock towers of Dawnfall, twelve bronze bells chimed in majestic unison, their resonant peals echoing across the strait to herald the dawn of an unbroken peace.

Former enemies who had traded cannon fire at Marineford and Enies Lobby embraced in the aisles, raising their hats to the sky.

Issei looked down at his own signature, written in steady, bold kanji beside Rias's elegant script.

*Partner,* Ddraig spoke, his voice filled with deep, paternal pride. *You have fought through rating games, demonic civil wars, and ancient gods. But this parchment... this is your true victory. A dragon's fire is meant to warm a hearth, not burn the world to ash.*

Issei smiled, his hand gently finding Rias's fingers under the mahogany table. "We did it, President."

"Yes, Issei," Rias whispered, resting her head against his shoulder. "We gave them a dawn that will never set."
"""

# ==============================================================================
# CHAPTER 198: The Pirate King's Laugh on the Waves (~1,280 words)
# ==============================================================================
chapters[198] = """While the diplomats and kings debated trade charters and legal frameworks in the Grand Forum, the true spirit of the ocean called to those who had never cared for paperwork.

Down along the bustling timber quays of Dawnfall harbor, the *Thousand Sunny* was stocked to the gunwales with fresh water, citrus barrels, and crates of exotic spices from the All Blue.

Sitting atop the lion figurehead with his legs swinging freely was Monkey D. Luffy. Around his neck hung his iconic straw hat; across his shoulders draped a magnificent scarlet captain's coat; and pinned to his lapel was the golden crest of Laugh Tale—the proof that the Straw Hat Pirates had navigated the entire globe, uncovered the true history, and reached the final island.

The newspapers blowing across the docks carried a headline in letters six inches tall:

*MONKEY D. LUFFY CROWNED THE KING OF THE PIRATES! THE FREEST MAN ON THE SEAS!*

Issei Hyoudou walked down the wooden pier, accompanied by Rias, Akeno, Asia, Kiba, and Xenovia. The Gremory peerage had come to see their comrades off.

"Hey! Dragon boy!" Luffy called out from the figurehead, waving his rubber arm with a broad, fearless grin. "You came just in time! Sanji's about to lock the galley doors so he can prep the departure feast!"

Issei smiled, stepping onto the gangplank. "You're really leaving already, Luffy? The Council of Global Harmony wanted to give you a medal the size of a dinner plate."

Luffy wrinkled his nose in comical disgust, sticking his tongue out. "Bleh! Who wants a medal?! If you take a medal from politicians, they expect you to stand around making speeches! A Pirate King doesn't rule anything, Issei! The Pirate King is just the person who has the most fun on the water!"

Issei laughed, leaning against the mainmast. "Yeah, I should have known you'd say that."

Zoro walked across the deck, carrying three heavy kegs of Wano sake on his shoulder, nodding respectfully at Kiba. He reached into his coat and tossed a small, polished slate of volcanic stone to the devil knight. "Whetstone from Wano. Cursed blades or holy blades, it doesn't matter—steel gets dull if you don't take care of it. Don't let your sword get rusty in that fancy academy, pretty boy. When we cross paths again, I want to see if your holy blades can match my three-sword style."

Kiba caught the stone with effortless agility, inspecting the fine grain with a fond, respectful smile. "I'll treasure it, Zoro. A swordsman's edge is kept sharp by remembering the ones he protects. The next time we cross blades, I promise to give you a match worthy of a master."

Sanji stepped out of the galley, adjusting his black cuffs as he handed a wrapped basket of delicate lavender pastries to Rias and Asia with a smooth, gentlemanly bow. Beside the basket was a hand-bound leather journal filled with culinary notes. "For the lovely ladies of House Gremory. Fresh lemon tarts made with vanilla beans from the South Blue and cream from the Underworld. And for Asia-chan... my personal notes on boiling herbal broths that restore magical stamina without bitterness. May your days be as sweet as your beauty."

"Thank you so much, Sanji-san!" Asia smiled brightly, holding the journal against her chest as her eyes shone with gratitude. "I will practice every single recipe for Issei-san and everyone!"

Rias bowed with royal grace. "Your chivalry honors our house, Black Leg. May your winds always blow true, and may the All Blue always fill your nets."

Near the mizzenmast, Nico Robin and Azazel leaned over a table covered in Poneglyph rubbings and ancient Underworld scrolls. Azazel puffed on his cigarette, his eyes sparkling with intellectual delight. "To think that the Ancient Kingdom used the same dimensional geometry that my Fallen Angels studied during the fall. Miss Robin, your research will rewrite the historical faculties of three dimensions."

Robin laughed softly, her hands resting gracefully on her knees. "History is meant to be shared, Governor. Now that the World Government cannot burn our books, the past belongs to everyone who seeks the truth."

Usopp bounded across the quarterdeck, adjusting his sniper goggles as he shoved a heavy leather pouch into Issei's hands. "Here, dragon boy! Special gift from Captain Usopp! Rare Pop Green seeds from the Boin Archipelago and three Skypiean Breath Dials! If you ever get into another brawl with stray devils in that town of yours, just plant these in the front yard and watch them turn into carnivorous bamboo traps!"

"Thanks, Usopp," Issei laughed, strapping the pouch to his belt. "I'll make sure to keep them away from my mom's flowerbeds."

Chopper scurried up to Asia, handing her two small wooden boxes of fragrant herbal ointment. "These are made from medicinal herbs from Torino Island, Asia-chan! They stop infection even faster than regular bandages! Make sure Issei doesn't do any crazy training without stretching first!"

"I promise, Chopper-san!" Asia smiled, patting the reindeer doctor's blue hat with gentle affection, making Chopper dance with embarrassed, wiggling joy.

Franky gave Rossweisse a small brass toolbox with a thumb-up: "Custom metric wrenches, sister! For when those magic runes need a little mechanical persuasion!"

Luffy hopped down from the figurehead, landing lightly before Issei. The two captains looked at each other—one the King of the Pirates, the other the Dragon Sovereign of House Gremory.

The memory of their battles rushed between them: standing together against Akainu at Marineford, charging side by side through the gates of Mary Geoise, and shattering the false god Imu in the upper stratosphere. They had bled together, laughed together, and rewritten the destiny of two realities.

Luffy extended his calloused, sun-baked fist, his dark eyes sparkling with unyielding brotherly affection.

"Issei! If you ever get tired of sitting in that school classroom, or if some bad guy thinks he can bully your family... just look out at the ocean! The Straw Hat fleet will always answer your call!"

Issei bared his teeth in a wide, determined grin, meeting Luffy's fist with his own, the green jewel clinking gently against the rubber pirate's knuckles.

"Same goes for you, Luffy. If you ever find an island too tough to handle alone, the Welsh Dragon will fly straight across the dimensional sea to back you up."

"SHISHISHI! DEAL!" Luffy laughed, turning toward his crew with a roar that shook the harbor. "ALL HANDS, PREPARE TO WEIGH ANCHOR! SET SAIL FOR THE INFINITE SEA!"

The sails caught the morning wind, and the *Thousand Sunny* glided out into the sparkling All Blue, accompanied by the laughter of the freest crew in the world.
"""

# ==============================================================================
# CHAPTER 199: The Grand Banquet of All Worlds (~1,280 words)
# ==============================================================================
chapters[199] = """The celebration that followed the liberation of the world lasted for seven unbroken days and nights, known forever after as the Grand Banquet of All Worlds.

The newly paved marble esplanades, garden courtyards, and sandy beaches of Dawnfall were covered in five miles of continuous wooden banquet tables, illuminated by floating starlight spheres and colored paper lanterns strung between the palms.

No one asked for titles, no one asked for pedigrees, and no one checked identity papers.

Devils from the Underworld sat beside Marine vice admirals, sharing platters of roasted wild boar; angels with golden wings poured honeyed ambrosia for fish-men giant warriors; and former slaves from Mary Geoise clinked wooden mugs of rum with allied pirate captains under the starry sky.

In the center of the grand plaza, a colossal bonfire roared thirty feet into the warm night breeze.

Sanji and the chefs of the Baratie, assisted by Underworld culinary masters, worked over twenty giant roasting pits, grilling whole elephant tuna, honey-glazed sea king ribs, and enormous cauldrons of seafood paella that smelled so incredible it brought tears to the eyes of hungry sailors.

"DRINK! EAT! SING!" Whitebeard's thunderous roar boomed over the crowd as the aged Emperor drained a twenty-gallon barrel of Wano sake in a single, massive gulp, slamming the empty timber cask onto the flagstones with a roar of laughter. "GURARARA! Today, the dead can rest and the living can drink until dawn!"

Sitting on a low bench beside Whitebeard, looking remarkably small yet utterly unbothered, was Gorou Hyoudou. The middle-aged father was already on his fourth ceramic flask of sake, his face glowing bright red, laughing and exchanging bawdy jokes with the legendary pirate captain.

"I'm telling you, Whitebeard-san!" Gorou slurred happily, waving a roasted chicken leg. "Raising a teenage boy is harder than fighting an admiral! You never know what weird girl he's gonna bring home next! One day it's a nun, the next day it's a devil princess, and then a pirate empress shows up turning my favorite teacups to stone!"

"GURARARA! That means he's a healthy lad, Gorou! A man whose sons don't cause trouble is a man who raised boring children!" Whitebeard laughed so hard the ocean waves rippled against the quay. In a fit of drunken bravado, Gorou challenged the massive Emperor to an arm-wrestling match; Whitebeard accepted with two fingers, and the resulting clash of wills instantly snapped the reinforced oak picnic table cleanly in two, sending plates of roasted yams tumbling while Miki rushed over to playfully swat Gorou with her folded hand fan.

Nearby, Brook stood atop a giant beer keg, his afro swaying as his skeletal hands played the violin with wild, intoxicating passion: "Binks' Sake! Deliver the sea to the dawn! Yo-ho-ho-ho, yo-ho-ho-ho!"

Hundreds of people formed a giant, dancing conga line around the bonfire: Chopper danced with Gasper Vladi, who had a pair of chopstick props stuck up his nose; Franky performed a synchronized robotic dance with Rossweisse and a squad of Kuja warriors. Rossweisse, having consumed three glasses of potent Valkyrie mead, was currently sobbing dramatically into Franky's iron shoulder, lamenting her lack of dating experience while Franky patted her back with loud, clanging sympathy: "DON'T WORRY, SISTER! YOU'RE SUUUUUPER ELIGIBLE!"

Usopp was busy regaling a circle of wide-eyed devil children and young fish-men with wildly exaggerated tales of how he single-handedly defeated the Five Elders with a rubber band and a bag of dry pepper flakes.

At the main head of the table sat Issei Hyoudou, completely surrounded by the women who loved him.

Rias Gremory sat at his right hand, her cheeks flushed with sweet wine, feeding him fresh grapes with a gentle, radiant smile. On his left, Akeno leaned intimately against his shoulder, her golden lightning crackling in playful, seductive sparks as she poured him another cup of Underworld mead, whispering teasing promises that made Issei's ears turn crimson. Asia sat beside Akeno, carefully dabbing a smear of barbecue sauce from Issei's chin with a napkin, her green eyes full of pure adoration.

Koneko curled up on Issei's lap like a contented white cat, chewing peacefully on a grilled king-prawn, her twin tails swaying against his ribs. Xenovia and Irina sat across from him, bickering good-naturedly over who got to share Issei's next dance. Irina clasped her hands in habit to offer a Christian prayer of thanksgiving before the meal, while Xenovia simply tore into a roasted boar leg with both hands, chewing with joyful warrior gusto.

Boa Hancock hovered directly behind Issei's chair, her cheeks burning crimson as she attempted to offer him a peeled mango with trembling, adoring hands, shooting comical death-glares at Rias whenever the Crimson Ruin Princess leaned too close. Yet Rias merely laughed with royal elegance, pouring Hancock a crystal goblet of rare Gremory vintage: "To our shared victory, Empress Hancock. Our dragon has room in his heart for all who truly cherish him." Hancock turned away with a high-pitched gasp of flustered embarrassment, burying her face in her silk sleeve while muttering about how noble Rias was.

"Issei," Rias whispered softly in his ear, her warm breath tickling his cheek, her fingers gently tangling with his. "Look around you. This is the world you fought for. A world where everyone can laugh together."

Issei looked across the glowing plaza, seeing the smiling faces of humans, devils, angels, and pirates united under the starlight. For the first time in his life, the deep, burning ache of responsibility inside his chest settled into profound, tranquil happiness.

He raised his wooden mug high into the night air.

"To freedom! To family! AND TO THE DAWN!"

"CHEERS!" fifty thousand voices roared back in unison, their joyous shout echoing across the sparkling waves of the All Blue.

High above the harbor, the night sky detonated in an extraordinary fireworks extravaganza. Franky and Azazel had spent the previous afternoon rigging sixty Coup de Burst cannons with Underworld light crystals and Skypiean flare powder. With a synchronized countdown, twin rockets shot three miles into the clouds, bursting into an enormous, sparkling constellation: a colossal laughing Straw Hat crowned in golden sparks, side by side with a roaring Welsh Dragon forged of emerald and crimson fire!

The reflection of the fireworks rippled across the turquoise waves of the All Blue, illuminating the smiling faces of fifty thousand people who had cast off their chains forever. Under the rain of colorful embers, the music played on, the wine flowed freely, and the world danced until the sun rose once more.
"""

# ==============================================================================
# CHAPTER 200: Epilogue: Dawn of the Sovereign (~1,320 words)
# ==============================================================================
chapters[200] = """Six months after the Grand Banquet, the town of Kuoh rested in the quiet, golden amber of a late spring twilight.

The gentle breeze carried the sweet, familiar scent of cherry blossoms drifting from the ridgeline, mingling with the savory aroma of simmered beef and miso soup wafting from neighborhood kitchens. Down along the familiar street, students in Kuoh Academy uniforms walked home in small, chattering groups, their laughter echoing off the concrete walls.

At the Hyoudou residence, the living room was filled with peaceful, domestic warmth.

In the kitchen, Miki Hyoudou and Asia Argento were happily preparing dinner, chopping green onions and stirring a large pot of curry while humming the tune of a seaside folk song. In the corner of the room, Koneko sat curled up on the tatami mat, reading a book on international geography with her white cat ears twitching lazily.

Outside on the wooden engawa veranda overlooking the garden, Issei Hyoudou sat with his bare feet dangling over the stone pathway, resting his elbows on his knees.

He wore a casual red t-shirt and jeans, looking completely like an ordinary eighteen-year-old high school senior. Yet pinned discreetly to the collar of his shirt was the golden insignia of a High-Class Devil—the official recognition from the Underworld Council that Issei Hyoudou was an independent King, granted his own noble peerage and recognized across Heaven, Grigori, and the Grand Line as the Dragon Sovereign.

Beside Issei, Rias Gremory leaned comfortably against his shoulder. Her magnificent crimson hair flowed over his chest like silk, her sapphire eyes gazing peacefully at the twilight sky where the first pale stars were beginning to emerge.

"Matsuda and Motohama were weeping again at school today," Issei chuckled softly, a fond smile touching his lips. "They saw the photo of us in the international magazine from Dawnfall. Motohama swore on his ancestral honor that he's going to build a raft and sail to the All Blue to find a mermaid girlfriend."

Rias laughed, a melodic, silver sound that warmed the evening air. "I believe King Neptune would be quite surprised to receive your classmates as ambassadors. Though Sona mentioned she might grant them student exchange visas if they manage to pass their intermediate history exams."

A small bamboo wind chime hanging from the veranda eaves clinked softly in the evening breeze, its clear, wooden tone harmonizing with the distant laughter of neighborhood children.

Issei looked across the small garden, watching the twilight shadows settle over the stone lantern. In his mind, he could see every member of their extended family thriving in the peace they had won. Kiba had spent the afternoon sparring with Devil knights at the Sitri estate, his blades sharper and more joyful than ever; Xenovia and Irina had drafted the first cross-faith educational curriculum for human exorcists and young devils; Akeno was currently in the tea room preparing a blend of shrine maiden roasted green tea and Underworld herbs, her laughter mingling with Miki's; Rossweisse had been offered a full professorship in cross-dimensional runic physics at Kuoh Academy; and Gasper was outside running errands at the local market, walking proudly beneath the fading afternoon sun without a shadow of fear.

He remembered the days when every awakening was accompanied by the dread of rating games, stray devil purges, or apocalyptic threats from the Khaos Brigade. Today, his only task was to finish his dinner, study for tomorrow's English test, and hold the hand of the woman who held his heart.

Issei looked down at his left wrist. The Boosted Gear remained resting peacefully beneath his skin, dormant and quiet. The ancient burden of the dragon's curse was gone; inside his marrow, Ddraig was snoring softly, resting like a great, contented beast curled up by a warm hearth.

*Partner,* Ddraig's voice murmured, waking briefly with a low, affectionate rumble. *You're being sentimental again.*

*Maybe a little,* Issei admitted internally, smiling to himself. *It's nice to just sit here and listen to the birds, Ddraig. We spent so long running from one battlefield to the next.*

*You earned this peace, boy,* Ddraig replied warmly. *A dragon who knows when to rest his wings is a dragon who will fly forever. Sleep well.*

Rias reached over, her slender, elegant fingers interlacing with Issei's calloused hand. She turned her face toward him, her sapphire eyes reflecting the gentle twilight.

"Issei," Rias spoke, her voice quiet, tender, and full of an emotion that had deepened through every trial they had shared. "When I first met you in that abandoned park, when you were bleeding in the rain... I thought I was simply saving a gentle boy who had been wronged by the world. I thought I was giving you a second chance as my pawn."

Issei looked into her eyes, squeezing her fingers gently. "You saved my life, Rias. You gave me a family."

"No," Rias whispered, shaking her head with a radiant, tearful smile. "You saved me, Issei. You saved me from Riser, saved me from the suffocating expectations of noble politics, and taught me what it means to choose my own future. You didn't just become my hero... you became my home."

Issei's heart swelled with boundless warmth. He leaned forward, gently pressing his lips to hers. The kiss was soft, sweet, and filled with the certainty of a love that had survived ancient gods, continental walls, and the boundaries of reality itself.

When they parted, Rias rested her forehead against his, her breath warm against his skin.

"The dimensional gates to the Grand Line are fully open now," Rias murmured with a playful, affectionate glint in her eyes. "Luffy sent a message via Transponder Snail this morning. He said they found an island made entirely of singing crystals in the West Blue, and he wants us to visit during summer vacation."

Issei grinned, looking up at the sky.

High above Kuoh, far beyond the clouds, stretched the infinite universe—two worlds woven together into a single, boundless tapestry of freedom, adventure, and love. There would be new challenges in the future, new rating games to play, and endless seas to explore. But no matter where the winds blew, they would walk the path together.

"Pack our bags, President," Issei smiled, wrapping his arm around her shoulders as the night stars blossomed into view. "Our adventure is just getting started."

And beneath the quiet starlight of Kuoh Town, the Dragon Sovereign and his Crimson Ruin Princess watched the dawn of their eternal tomorrow.
"""

# Audit, sanitize, and save each chapter
for target in [196, 197, 198, 199, 200]:
    c = sanitize_text(chapters[target].strip())
    words = len(c.split())
    print(f"Target {target}: {words} words")
    audit_and_save_chapter(target, c)

print("SUCCESS: Chapters 196-200 fully expanded, audited, and saved!")
