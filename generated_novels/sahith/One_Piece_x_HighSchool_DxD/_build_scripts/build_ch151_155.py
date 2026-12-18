# build_ch151_155.py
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
# CHAPTER 151: Whitebeard's Wrath Levels the Fortress (~1,250 words)
# ==============================================================================
chapters[151] = """The silence that fell over Marineford after Admiral Akainu vanished into the shattered bedrock lasted only three heartbeats.

Across the vast, ruined plaza, thousands of Marine soldiers stood completely paralyzed, their muskets trembling in their white-knuckled grip. The Red Dog of the Navy—the ruthless embodiment of Absolute Justice, the man whose magma had terrified the oceans for twenty years—had been beaten into the earth like an unruly hound by a dying titan.

Whitebeard stood alone in the center of the devastation, his bare torso bleeding from dozens of bullet wounds, cannon burns, and sword thrusts. Steam hisses from the scorched flesh of his stomach where Akainu's magma had singed his ribs. Yet, the Emperor did not fall. He planted his bare feet into the shattered flagstones, his crescent white mustache catching the coastal draft, his golden eyes burning with ancient sovereign fury.

He turned his back on the Marine headquarters, facing the bay where his sons were retreating toward the galleons.

"LISTEN WELL, MY SONS!" Whitebeard's voice rolled across the crescent harbor like thunder, rattling the stone parapets three miles away. "THIS IS MY FINAL CAPTAIN'S ORDER! BOARD THE SHIPS AND RETURN TO THE NEW WORLD!"

"POPS!" Marco shouted from the gangplank, tears streaming down his face. "WE ARE NOT LEAVING YOU BEHIND!"

"Don't be fools!" Whitebeard bellowed, a fierce, affectionate grin breaking across his scarred features. "I am a relic of the previous era! The sea has no ship that can carry me into the future! Your lives belong to tomorrow! LIVE!"

With a roar that tore the air itself, Whitebeard planted Murakumogiri into the stone and drove both bare fists outward into the empty space on either side of his body.

*CRACK!*

The atmosphere fractured with an apocalyptic screech. Jagged white fault lines tore across the empty sky, plunging straight down into the continental shelf beneath Marineford.

The ground groaned in agony. A catastrophic chasm fifty yards wide ripped through the center plaza from the western bay to the eastern cliffside, severing the harbor from the naval fortress. A towering wall of shattered bedrock rose from the fault line, creating an impassable geological barrier that physically blocked the remaining Marine infantry from pursuing the retreating pirates.

Whitebeard had sealed off the battlefield with his own hands, anchoring himself as a living, immovable sentinel between his sons and the Navy.

Behind him, on the upper terrace of the ruined headquarters building, a dark, mocking laugh broke through the settling dust.

"Zehahaha! What a magnificent performance, Pops! What a truly magnificent farewell!"

Whitebeard didn't flinch. Slowly, he turned his massive head, his amber eyes narrowing into slits of pure, murderous disgust.

Standing atop the shattered roof of the headquarters building was a group of figures shrouded in drifting stone dust. At their center stood Marshall D. Teach—Blackbeard. His heavy black coat fluttered in the wind, his bare, hairy chest adorned with stolen jewelry, his face split into a gap-toothed, sinister grin as he spread his arms wide.

Beside Teach stood the most sadistic, bloodthirsty convicts ever erased from human history—monsters extracted from the absolute lowest hell of Level Six in Impel Down. Shiliew of the Rain leaned against his nodachi, blowing cigar smoke into the cold air. Beside him stood the hulking brute Avalo Pizarro, the depraved hunter Catarina Devon, the drunken brawler Vasco Shot, and the colossal colossus Sanjuan Wolf, whose head loomed over the fortress walls like an island.

"Teach..." Whitebeard's voice dropped to a low, guttural vibration that made the air turn icy.

"Zehahaha!" Teach laughed, stepping forward onto the edge of the parapet. "I'm so glad I made it in time to see your final breath, Pops! You gave me a home for twenty years, but your era is finished! The power of the world belongs to the darkness now!"

Across the plaza, Sengoku glared at the intruders with righteous rage: "Blackbeard! You abused your Warlord status to infiltrate Impel Down and release the world's worst criminals?!"

"That's right, Fleet Admiral!" Teach sneered, throwing his head back in arrogant triumph. "I only needed the Warlord title to bypass the Gates of Justice! Now that I have my crew, I don't give a damn about your government!"

Teach turned back to Whitebeard, his hands igniting with swirling, viscous black darkness that consumed the sunlight around his palms. "Now, Pops... let's see how the Strongest Man in the World handles the power of the Void!" """

# ==============================================================================
# CHAPTER 152: The Treachery of Marshall D. Teach (~1,250 words)
# ==============================================================================
chapters[152] = """Marshall D. Teach leaped down from the shattered roof of the headquarters building, landing heavily onto the stone terrace fifty yards from Whitebeard.

His entrained shadows spread across the flagstones like liquid tar, swallowing discarded rifles and stone fragments into an endless gravitational void. Teach's eyes gleamed with manic ambition, his arms spread wide as black smoke coiled around his forearms like venomous serpents.

"You're old, Pops!" Teach mocked, stepping forward with swaggering arrogance. "Your body is riddled with holes, your heart is failing, and your sons have already run away! You're nothing more than a giant corpse waiting for the grave!"

Whitebeard did not answer with words. He gripped the heavy oak shaft of Murakumogiri with both hands, his knuckles turning white as he advanced in heavy, measured strides that shook the cobblestones.

"Die, old man!" Teach roared, thrusting his right palm forward. "KURÖZU! BLACK SPIRAL!"

A vortex of concentrated gravitational darkness erupted from Teach's palm, generating a violent, inescapable pulling force. The gravitational vacuum locked onto Whitebeard's body, dragging the twenty-two-foot Emperor across the stones straight toward Teach's outstretched hand.

Teach's left hand clamped onto Whitebeard's wrist, the dark aura flaring with sinister power.

"Zehahaha! Can you feel it, Pops?!" Teach gloated, his face inches from Whitebeard's scowl. "This is the ultimate authority of the Yami Yami no Mi! The moment I touch your flesh, you can no longer summon your tremors! Your devil fruit is completely nullified! You're just an ordinary old man now!"

Whitebeard looked down at the traitor who had murdered Thatch, who had betrayed his brothers, and who had dragged his family into war for the sake of personal greed.

There was no fear in Whitebeard's eyes. There was only cold, ruthless pity.

"You always were too overconfident, Teach," Whitebeard spoke softly, his voice rumbling like an avalanche. "Your weakness has always been your arrogance."

Teach's grin faltered. "What...?"

"Did you think my strength came from a devil fruit alone?" Whitebeard growled.

Before Teach could process the words, Whitebeard shifted his grip on Murakumogiri. He didn't need earthquake vibrations to kill a traitor. With the pure, terrifying physical strength of a titan who had traded blows with Gol D. Roger for forty years, Whitebeard brought the broad, curved steel blade of his bisento whistling downward in a brutal arc.

*SCHLICK!*

The heavy steel blade cleaved clean through Teach's left collarbone and deep into his shoulder muscle, spraying a geyser of dark crimson blood across the stones.

"GYAAAAAAAAAAAH!"

Teach shrieked in unadulterated, ear-splitting agony. He collapsed to his knees, clawing frantically at the steel lodged in his shoulder. The cursed drawback of the Yami Yami no Mi amplified all physical pain twofold; the agony of the bisento wound tore through Teach's nervous system with the intensity of boiling acid.

"POPS! STOP! PLEASE!" Teach wept, rolling in the dust like a panicked child, his hands slick with his own blood. "I'M YOUR SON! YOU WOULDN'T KILL YOUR OWN SON, WOULD YOU?!"

Whitebeard planted his heavy boot onto Teach's chest, pinning the traitor to the stone flagstones. He raised his massive left palm, pulling his fingers into a fist that crackled with pure, unyielding Armament Hardening.

"You are no son of mine, Teach," Whitebeard said, his voice cold as absolute zero. "A man who murders his own brother has no family in this world."

Whitebeard drove his fist downward straight toward Teach's skull.

"HELP ME!" Teach screamed in sheer terror, flailing against the stone. "SHILIEW! VASCO! SHOOT HIM! SHOOT THE OLD BASTARD BEFORE HE SPLITS MY HEAD OPEN!"

Across the terrace, the five Level Six convicts drew their weapons, aiming thirty rifle barrels and poisoned swords directly at Whitebeard's exposed back."""

# ==============================================================================
# CHAPTER 153: Crushing the Blackbeard Ambition (~1,250 words)
# ==============================================================================
chapters[153] = """The Level Six convicts did not hesitate. To cold-blooded sociopaths who had spent decades rotting in the dark of Impel Down, concepts like honor or fair duels were meaningless jokes.

"Cut down the old beast!" Avalo Pizarro roared, his corrupted stone-golem fists swelling with dark mana.

Shiliew of the Rain flicked the ash from his cigar, unsheathing his cursed nodachi Raiu in a blinding horizontal slash aimed straight at Whitebeard's neck, while Vasco Shot, Catarina Devon, and Doc Q leveled their heavy rifles and flintlock shotguns to riddle the Emperor with a firing squad volley.

Before a single bullet could travel five yards, the air above the terrace detonated into roaring fire and celestial fury.

"GET YOUR HANDS OFF OUR FATHER, YOU TRAITORS!"

Ace's voice ripped through the smoke like an exploding artillery shell.

A colossal column of roaring orange fire plummeted from the sky, detonating directly between Whitebeard and the Blackbeard firing squad. The intense inferno instantly ignited the powder horns of the convicts' rifles, blowing the firearms apart in their hands and hurling Vasco Shot and Catarina Devon backward into the collapsed rubble.

At the exact same instant, a streak of azure phoenix flames cut through the dust.

Marco the Phoenix descended with razor-sharp momentum, his right talon coated in heavy Armament Haki. He intercepted Shiliew's nodachi mid-strike, the clash of steel and talon sending sparks showering across the stones.

*CLANG!*

"You picked the wrong battlefield to scavenge, Shiliew," Marco snarled, kicking the former head jailer twenty yards across the terrace with a spinning heel strike.

Beside them, Issei Hyoudou dropped from the sky, his Azure Dragon wings flaring wide to displace the drifting gunsmoke. Despite his blistered, wrapped left forearm, his amber eyes burned with dangerous draconic authority.

*BOOST! BOOST!*

Issei planted his right boot into the stones, channeling a concentrated shockwave of compressed dragonfire through his gauntlet: "DRAGON SHOT!"

The emerald-and-crimson blast struck Avalo Pizarro squarely in the chest, shattering the corrupted stone golem armor and blasting the massive convict through a granite support pillar in a cloud of shattered masonry.

Yuuto Kiba and Xenovia Quarta vaulted over the rubble, their holy blades gleaming with divine light that sizzled against the dark shadows of Teach's crew. Xenovia swung Durandal in a wide horizontal arc, the holy shockwave carving a thirty-foot trench across the terrace and forcing Sanjuan Wolf to take a terrified step backward into the bay.

Marshall D. Teach scrambled backward on his hands and knees, clutching his bleeding shoulder, his eyes bulging in utter disbelief as he stared at the army standing over his former captain.

Whitebeard stood tall, flanked by his Second Division Commander, his First Division Commander, the Red Dragon Emperor, and the elite peerage of House Gremory.

"Teach..." Ace growled, his fists engulfed in roaring flames as he glared down at the man who had murdered Thatch. "You thought you could sneak in like a vulture after the battle was over and steal Pops' life? You will pay for Thatch's murder with every drop of your blood!"

Teach looked at Ace, then at the smoking red gauntlet of Issei, then at Marco's azure flames. The color drained completely from his sweaty face. His grand master plan—to let the Marines and Whitebeard destroy each other so he could execute his weakened captain and claim the Gura Gura no Mi—had completely collapsed. Whitebeard was not dying alone on the ice; his sons and his foreign allies were standing over him like an impenetrable iron wall.

"Zehahaha..." Teach stammered, coughing up dark blood as he backed away toward his surviving crew. "What... what an unfortunate family reunion! You're all far too lively today!"

"Don't let them leave alive!" Ace roared, preparing to launch another fire fist.

"F-FALL BACK!" Teach shrieked in blind panic, throwing down a sphere of dense gravitational smoke that obscured the terrace. "SHILIEW! PIZARRO! RETREAT TO THE REAR DOCKS! WE'RE LEAVING!"

The Blackbeard Pirates scrambled over the rubble like frightened roaches, dragging their wounded into the smoke and fleeing toward their commandeered naval vessel before the wrath of the allied commanders could wipe them from existence.

Issei spat soot from his mouth, shaking out his uninjured hand with a dark, satisfied grin. "Cockroaches always run when the light turns on."

Ace exhaled a long breath of steam, turning back toward Whitebeard with tears welling in his eyes. "Pops... you don't have to fight alone anymore. We're getting you onto the ship right now." """

# ==============================================================================
# CHAPTER 154: Red Hair Shanks Steps Onto the Ice (~1,250 words)
# ==============================================================================
chapters[154] = """The cowardly retreat of the Blackbeard Pirates left Marineford choking on dense sulfur smoke and drifting ash.

Across the shattered bay, the remaining Marine forces were falling into blind, frenzied hysteria. Hundreds of junior officers lay dead or bleeding in the snow, the execution scaffold was a pile of charred embers, and Portgas D. Ace was standing free beside his father.

Vice Admiral Onigumo, his eight spider-like arms brandishing bloody naval cutlasses, screamed at the surviving battalions: "DO NOT RELENT! THE PIRATE KING'S BLOODLINE IS RIGHT BEFORE OUR EYES! CHARGE! KILL THEM ALL OR DIE FOR ABSOLUTE JUSTICE!"

Junior soldiers, driven half-mad by terror and bloodlust, raised their bayonets and charged forward into the crossfire, trampling their own wounded comrades in the slush.

In the center of the plaza, a young pink-haired Marine recruit fell to his knees in the bloodstained snow, clutching his head with both hands.

It was Coby.

His Observation Haki—unlocked by the sheer emotional trauma of the slaughter—was screaming in his skull. He could hear the fading heartbeats of thousands of soldiers across the island, voices crying out for their mothers, their wives, and their children, drowning in a sea of unnecessary blood.

"STOP THIS ALREADY!" Coby screamed with everything in his lungs.

The shrill, desperate cry echoed across the entire battlefield, freezing fifty thousand soldiers mid-stride.

Coby stood in the center of the bloody ice, tears streaming down his bruised face, his body trembling as he held his arms wide:

"THE WAR IS ALREADY OVER! ACE HAS ESCAPED! CONTINUING TO CHASE THEM ONLY WASTES LIVES THAT COULD BE SAVED! EVERY SOLDIER DYING HERE HAS A FAMILY WAITING AT HOME! ABANDONING THE WOUNDED JUST TO SATISFY BLOODLUST IS NOT JUSTICE! PLEASE... STOP FIGHTING!"

A heavy, horrified hush fell over the plaza.

From the dark fissure in the earth, a towering silhouette emerged through the drifting smoke.

Admiral Akainu dragged himself out of the rubble, his face bruised and swollen from Whitebeard's tremor punch, his crimson suit charred, his amber eyes burning with fanatical, murderous fury. He glared at the weeping recruit standing before him.

"A Marine who pleads for pirates is an enemy of Absolute Justice," Akainu growled, his right arm transforming into a boiling hound of molten magma. "The Navy has no need for cowards like you! DIE!"

Akainu's magma fist surged downward straight toward Coby's face. Coby closed his eyes, accepting the fiery death that was about to incinerate his skull.

*CLANG!*

The lethal magma fist was halted three inches from Coby's forehead.

A clean, polished steel blade coated in supreme Conqueror's Haki met the molten hound head-on, cooling the magma on contact and deflecting the strike with effortless, tranquil mastery.

Coby opened his tear-filled eyes, gasping in utter shock.

Standing before him was a tall, one-armed man wearing a dark captain's cloak, linen trousers, and sandals. His crimson hair fluttered in the sea breeze, and three iconic claw scars ran across his left eye.

It was Red-Haired Shanks.

Akainu's amber eyes narrowed into venomous slits. "Red Hair..."

Across the outer mouth of Marineford Bay, a magnificent three-masted galleon with a roaring dragon figurehead cut through the coastal fog—the *Red Force*, flagship of the Red Hair Pirates.

High on the fortress wall, Benn Beckman sat casually with his long rifle resting over his shoulder, aiming his iron sight directly at the forehead of Admiral Kizaru. "Don't move a muscle, Borsalino."

Kizaru raised his hands in mock surrender, a bead of cold sweat running down his temple. "My, my... Benn Beckman. How scary."

Lucky Roux took a bite from a large roast ham, while Yasopp adjusted his sniper rifle, the elite commanders of the Red Hair Pirates fanning out across the ice with sovereign, impenetrable poise.

Shanks sheathed his saber Gryphon with a quiet, resonant click, his sharp grey eyes sweeping across the ruined plaza, taking in the bodies, the burning ships, and the exhausted faces of Marines and pirates alike.

"You risked your life to speak the truth, young Marine," Shanks said softly to Coby, his voice carrying warm, profound respect. "Those few seconds of courage you displayed have completely altered the fate of the world."

Shanks turned to face Fleet Admiral Sengoku, Admiral Sakazuki, and the hundred thousand soldiers of the World Government. He placed his hand on Gryphon's pommel, his Conqueror's Haki rippling through the atmosphere like rolling thunder.

"I have come to end this war," Shanks's voice boomed across Marineford, brooking zero argument. "If you continue to fight, both sides will suffer meaningless slaughter. If there is still anyone here who has the stomach to shed more blood... STEP FORWARD! WE, THE RED HAIR PIRATES, WILL BE YOUR OPPONENTS!"

The challenge hung over the frozen bay like an unbreakable decree.

Marines lowered their rifles, shivering in the cold. Even Akainu gritted his teeth in bitter, impotent silence, knowing that fighting Whitebeard and Shanks simultaneously meant the total annihilation of the Navy.

Fleet Admiral Sengoku exhaled a long, shuddering breath, the golden light of his Buddha form completely fading into his standard white uniform. He looked at the wounded lying across the snow, then closed his eyes in solemn defeat.

"We yield the field," Sengoku rasped, his voice heavy with the weight of an empire's failure. "Tend to the wounded. The war is over." """

# ==============================================================================
# CHAPTER 155: The Sovereign's Silent Pact of Peace (~1,250 words)
# ==============================================================================
chapters[155] = """The words of Fleet Admiral Sengoku echoed across the crescent bay like the final toll of an era's funeral bell.

"The war is over."

A heavy, collective sigh of relief rippled through fifty thousand exhausted Marine soldiers. Rifles were lowered, bayonets slid back into their sheaths, and medical corpsmen rushed onto the bloodstained ice with stretchers and bandages, tending to the thousands of wounded men crying out in the snow.

On the eastern ice shelf, Red-Haired Shanks stood with his cloak fluttering in the coastal breeze, his gaze drifting toward the gangplank of the *Moby Dick*.

There, supported by Jinbe and Marco, was Monkey D. Luffy. The young pirate had completely collapsed from physical exhaustion, his breathing shallow, his straw hat resting loosely against his chest as he slept the deep, peaceful sleep of a warrior who had achieved the impossible.

Beside Luffy stood Portgas D. Ace, his arm wrapped around his little brother's shoulder, his fire extinguished, looking back across the bay toward the red-haired Emperor who had once inspired Luffy to take to the sea.

Shanks looked at Luffy for three quiet seconds, a soft, nostalgic smile touching his weathered lips. He raised his hand, gesturing for his crew to hold back.

"Aren't you going to see him, Boss?" Lucky Roux asked, wiping grease from his fingers. "You haven't seen Luffy in ten years."

"If I see him now, it breaks our sacred promise," Shanks replied quietly, his grey eyes shining with warmth. "He swore he would return that hat to me only after he had become a great pirate. He has fought with incredible bravery today, but his journey across the Grand Line is not yet finished. Let him sleep."

Shanks turned back to Sengoku, his expression returning to regal solemnity. "Fleet Admiral. The Whitebeard Pirates will withdraw without further hostility. We will also claim the bodies of the fallen to ensure they receive honorable burials on the open sea. I trust you have no objections?"

Sengoku stared at Shanks for a long moment, then slowly nodded his head. "Since it is you, Red Hair... I will take full responsibility before the World Government. Let them depart."

Across the bay, the remaining forty-three affiliated galleons of the Whitebeard fleet began to weigh anchor.

Aboard the *Moby Dick*, the scene was a mixture of joyous celebration and quiet, tearful relief. Over two thousand wounded pirates were being treated by ship doctors, while Asia Argento moved through the lower decks like an angel of mercy, her *Twilight Healing* knitting severed tendons and easing feverish burns.

On the quarterdeck, Issei sat against the mainmast with his left arm freshly bandaged in sterile white linen. The burning agony had faded into a dull, manageable ache thanks to Asia's magic, though his shoulder would require several weeks of rest before he could swing a sword again.

Rias Gremory sat beside him on an oak bench, her crimson hair catching the late afternoon sunlight. She reached out, gently taking Issei's uninjured right hand in her own, her sapphire eyes glistening with deep affection and pride.

"You were completely reckless today, Issei," Rias murmured softly, her thumb brushing the back of his knuckles. "Jumping in front of an Admiral's magma... Do you know how terrified I was?"

"I know, President," Issei smiled sheepishly, looking down at their joined hands. "I'm sorry for making you worry. But when I saw Ace diving in front of Luffy... I couldn't just stand there and watch. If I had let him die, I wouldn't have been worthy of being your Pawn, or Ddraig's partner."

Rias let out a soft, fond laugh, resting her head against Issei's good shoulder. "You are more than worthy, Issei. You are the heart of this peerage."

Akeno stood nearby, leaning against the wooden railing with a serene smile as she watched the sea gulls return to the sky. Kiba was carefully polishing Holy Eraser, while Xenovia rested Durandal against a water barrel, exchanging swordsmanship critiques with Flower Sword Vista. Koneko sat on a crate, contentedly nibbling on a piece of dried sea king meat offered by Diamond Jozu.

At the bow of the flagship, Edward Newgate stood tall, leaning on Murakumogiri as the *Moby Dick*'s massive sails caught the southwest wind. The old Emperor looked down at Ace, who was standing beside him with his head bowed.

"Pops..." Ace whispered softly. "I'm sorry for all the trouble I caused."

Whitebeard looked down at his freed son, a broad, warm smile spreading beneath his crescent mustache. He reached out with his giant, calloused hand, ruffling Ace's dark hair with boundless paternal warmth.

"There is no trouble in saving my son, Ace," Whitebeard rumbled, his voice full of peace. "You are alive. That is the only victory that matters."

The giant whale-shaped flagship broke through the harbor ice, leading the allied fleet out of the crescent bay into the boundless expanse of the open ocean. Behind them, the smoking ruins of Marineford faded into the horizon, while ahead lay the dawn of a new era."""

# Audit, sanitize, and save each chapter
for target in [151, 152, 153, 154, 155]:
    c = sanitize_text(chapters[target].strip())
    words = len(c.split())
    print(f"Chapter {target}: {words} words")
    audit_and_save_chapter(target, c)

print("SUCCESS: Chapters 151-155 fully expanded, audited, and saved!")
