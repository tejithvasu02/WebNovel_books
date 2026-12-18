# build_phenex_arc3_p3.py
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

chapters[55] = ("Rias Gremory's Final Stand", """# Chapter 55: Rias Gremory's Final Stand

The wind howling through the courtyard of the Old Schoolhouse carried the bitter taste of defeat.

Rias Gremory stood on the cracked wooden balcony of the third floor, clutching the balustrade with knuckles that had turned as white as bone. Below her, the lawn was a graveyard of scorched earth, shattered glass, and smoldering craters. The scoreboard projected in the dark sky showed four red crosses over the names of her retainers: Koneko, Kiba, Akeno, and Issei. All gone. Wiped from the board in less than eighteen minutes without eliminating a single Phenex Pawn.

Across the courtyard, walking with steady, unhurried strides over the vitrified grass, came Riser Phenex.

Behind him, thirty paces back, his fifteen retainers stood in absolute, motionless discipline. Karlamine had her hand rested upon her sheathed rapier; Siris leaned casually against her broad greatsword; Yubelluna held her golden staff at parade rest; and Ravel held her deployment ledger against her chest. None of them made a move to advance. Riser had signaled them to hold. He came to claim the board alone.

"It is over, Rias," Riser's baritone voice carried up to the balcony, deep and level, untroubled by wind or fatigue. "Your retainers are in the medical bay receiving emergency care. You have no vanguard, no artillery, and no shields. Descend the stairs and concede."

"Never!" 

The scream tore from Rias's throat, raw with wounded aristocratic pride and the hysterical agony of cornered royalty. 

She vaulted over the wooden railing, her crimson hair spreading behind her like a mantle of blood. She dropped toward the courtyard, channeling every remaining ounce of her demonic bloodline into her hands. 

Before her boots struck the turf, twin spheres of pure crimson-black energy ignited around her fists—the *Power of Destruction*.

Unlike ordinary demonic fire or lightning, the authority of House Bael inherited through her mother Venelana did not burn or shock; it dismantled matter at the molecular level, unraveling atoms into empty void. The grass beneath her boots turned to black powder, and the air around her shrieked as reality itself buckled under the annihilating aura.

"You think I will kneel to you?!" Rias wept, tears cutting through the soot on her flushed cheeks. "You came to my school, humiliated my friends, and treated my life like a commercial contract! You don't care about me! You only wanted the Gremory bloodline to breed more high-tier heirs for your clan!"

She thrust her right hand forward, unleashing a compressed lance of crimson destruction straight at Riser's chest.

*Crack-boom!*

The lance tore through the air, carving a six-foot trench through the flagstones, kicking up clouds of pulverized stone.

Riser didn't flinch. He didn't even shift his footing.

With a soft exhalation, Riser ignited his Ancestral Flame. A wall of brilliant, golden-orange fire surged from his body, forming a dense, three-foot vortex around his torso. 

When the crimson lance of Destruction collided with the golden Phenex fire, the impact produced a deafening crack that shook the entire dimensional replica. The Destruction aura attempted to unravel the fire, but Riser's flame was not ordinary mana; it was powered by the *Nirvana Crucible*, an ancient thermodynamic authority that absorbed the chaotic vibrational frequency of the attack.

The crimson lance fractured into harmless red motes, devoured by the golden furnace.

Rias gasped, her eyes widening in sheer disbelief as she stumbled backward. "My... my Power of Destruction... it couldn't pierce your flame?!"

"Your Power of Destruction is real, Rias," Riser spoke, stepping through the dissipating smoke, his amber eyes glowing with calm authority. "It is one of the most terrifying bloodlines in the Underworld. But you wield it like an angry child throwing stones. You push raw volume without density, and you aim with emotion instead of intent. Power without control is merely noise."

Rias gritted her teeth, raising both hands to conjure six floating spheres of crimson annihilation. "Shut up! Shut up! SHUT UP!"

She hurled all six spheres in a desperate, overlapping barrage, determined to tear the immortal apart or die in the attempt.

The air between them warped and groaned as the six spheres descended in converging arcs. Each orb left a trail of vacuum in its wake, dissolving the falling leaves and vaporizing the moisture in the air. But Riser stood with his hands loosely at his sides, his center of gravity anchored deep into the earth.

He didn't run. He didn't even draw upon his wings.

"You speak of freedom, Rias," Riser said, his voice slicing through the roar of the oncoming spheres. "Yet you have never paid for a single meal with your own sweat. You speak of dignity, yet you relied on your brother's name to shield you from the consequences of your choices. Today, the bill has come due."

He raised his right palm, channeling the second slot of the Crucible to meet the crimson barrage.""")

chapters[56] = ("Checkmate on the Spire", """# Chapter 56: Checkmate on the Spire

The courtyard erupted into a cascade of crimson light and shattering stone.

Rias Gremory's barrage of Destruction spheres obliterated the front porch of the Old Schoolhouse, tearing through century-old cedar beams and collapsing the brick entrance in a mountain of rubble. Chunks of burning wood and shattered slate tiles rained across the lawn, but Riser moved through the storm with effortless, liquid grace.

He didn't contest every blast. Through *Ember-Sight*, he tracked the fluctuating mana currents within Rias's meridians. He saw her reserves plummeting with every cast, her biological circuits overheating as her mortal-like stamina collapsed under the strain of continuous high-tier output.

With a sudden, soft pop of displaced air, Riser flickered into flame dispersion.

His physical form dissolved into a shower of golden embers, evading the final three Destruction spheres by inches. Before Rias could spin around, the embers coalesced directly behind her, reforming into Riser's upright silhouette on the stone steps of the schoolhouse tower.

"Looking for me?" Riser murmured softly.

Rias gasped, whipping her right hand around to unleash a point-blank burst of crimson aura.

Riser didn't give her the chance.

His left hand shot out like an iron clamp, seizing her wrist with millimeter precision. He twisted her arm upward three inches, redirecting the crimson blast into the sky, where it detonated harmlessly against the amethyst barrier. Simultaneously, his right foot stepped behind her ankle, sweeping her legs out from beneath her in a classic noble disarming throw.

*Thud.*

Rias hit the stone steps on her back, her breath driven from her lungs in a sharp gasp. Before she could roll away, Riser dropped onto one knee, pressing the flat of his palm firmly against her sternum.

A tiny, glowing golden ember rested directly over her heart—a dormant seed of the Ancestral Phenex Flame, held in check by Riser's absolute will. The heat radiating from his fingers was intense, steady, and inescapable. If he willed it, the fire would consume her internal organs in half a heartbeat.

Silence fell over the courtyard.

Rias stared up into Riser's handsome, unblinking face. His golden hair was neatly combed, his tailored black uniform coat was undamaged, and his amber eyes looked down at her with neither malice nor triumph—only the cold, unyielding finality of a master who had solved a puzzle.

"Your pieces are gone, Rias," Riser said, his baritone voice quiet and calm. "Your mana is depleted. You have two fractured ribs, and your heart is beating at three times its safe limit. If this were a real war on the mortal plains, your head would already be severed."

Tears streamed down Rias's pale cheeks, mixing with the dust on her skin. Her chest heaved against his palm, but she had no strength left to summon even a spark of demonic mana. Every dream of freedom, every romantic illusion of defeating her fiancé through the power of love and courage, had been crushed under the weight of cold, disciplined reality.

She looked past Riser's shoulder toward the empty lawn. 

There was no Issei rising from the dust to perform a miraculous dragon punch. There was no Kiba leaping from the shadows with an enchanted blade. There was only the cold Underworld sky, and the silent, terrifying wall of fifteen Phenex retainers standing in perfect formation, watching their King claim victory.

"I..." Rias choked out, her voice breaking into ragged, humiliated sobs. "I... surrender."

She squeezed her eyes shut, turning her face away in utter shame.

"I surrender... Lord Riser. The game... is yours."

Above them in the sky, Grayfia Lucifuge's voice rang out across the entire dimensional arena, echoing through the speakers of the Lilith stadium with absolute legal finality:

"The King of House Gremory has officially surrendered! The victory belongs to the Phenex Peerage!"

The final bell of Kuoh Academy chimed once more, its deep metallic note signaling the conclusion of the match.

The amethyst containment barrier dissolved into shimmering purple dust, opening the dimensional replica to the sky of the Underworld. And from the distant towers of Lilith, a roar of half a million voices rolled across the plains like an approaching tidal wave.

Riser stood up smoothly, releasing his hold on her sternum, stepping back two paces to give her room to breathe. He did not offer a mocking remark. He simply adjusted his coat, waiting for the ceremonial teleportation circle to open.""")

chapters[57] = ("The Silence of Seventy-Two Houses", """# Chapter 57: The Silence of Seventy-Two Houses

In the royal VIP pavilion of Lilith Stadium, nobody moved.

For ten full seconds after Grayfia's proclamation, the silence on the marble terrace was so complete that the faint clinking of ice in a crystal tumbler sounded like an explosion. High-class devils from the houses of Bael, Agares, Sitri, and Glasya-Labolas stared at the giant projection crystals in paralyzed disbelief.

A total sweep. Fifteen to zero.

Not a single Phenex retainer had been retired. Not a single scratch had been laid upon Riser Phenex's body. The entire combat had concluded in less than twenty minutes, completely shattering every pre-match prediction that had anticipated an extended war of attrition.

Zeoticus Gremory sat slumped in his gilded armchair, his mouth half-open, staring blankly at the empty courtyard on the screen. His wife, Venelana, had covered her face with both hands, her shoulders trembling with silent, stunned despair. The Gremory bloodline, proud descendants of the Great Satans, had been dismantled with the casual efficiency of a master craftsman sweeping shavings from a workbench.

Lord Phenex slowly raised his golden goblet to his lips, taking a measured sip of vintage nectar. A thin, satisfied smile touched his weathered features. He looked across the aisle at the broken Gremory patriarch.

"A clean harvest, Zeoticus," Lord Phenex remarked softly, his voice cutting through the frozen silence of the box. "My son did not embarrass your house with unnecessary cruelty. He ended the match with the precision of a surgeon. You should be grateful he was merciful."

Zeoticus did not reply; he couldn't find the breath to form words. The political humiliation was absolute. House Gremory had staked their reputation on their heiress's autonomy, boasting of her reincarnated dragon and her modern peerage structure, only to be dismantled in front of the entire noble society.

Beside the central throne, Sirzechs Lucifer slowly stood up. The Crimson Satan's expression was grave, his blue-green eyes locked onto Riser's figure on the screen. There was no anger in his gaze—only the profound, strategic recognition of a leader who understood that the balance of power among the Seventy-Two Pillars had just been permanently altered.

"A masterclass," Sirzechs murmured, loud enough for the surrounding council elders to hear. "Riser Phenex did not win through superior magical reserves. He won through doctrine, equipment, and ruthless tactical discipline. This match will be studied in the Underworld military academies for the next century."

Sairorg Bael leaned over the marble balustrade, crossing his heavy arms with deep, respectful satisfaction. "He didn't rely on his regeneration once. In twenty minutes of high-density combat, Riser Phenex did not trigger a single cellular healing loop. He blocked, parried, and absorbed everything with pure martial technique. That is the mark of a true warrior."

Down on the floor of the stadium, a towering silver magic circle ignited, expanding to cover the ceremonial victory dais.

With a flash of trans-dimensional light, both peerages were teleported onto the raised platform before the roaring crowd of half a million spectators.

Riser Phenex stood at the center of the dais, flanked by his fifteen retainers in immaculate parade formation. Karlamine, Siris, Yubelluna, Ravel, and the Pawns stood tall, their posture rigid, their eyes fixed forward. 

Ten paces away stood the defeated Gremory peerage. 

Koneko, Kiba, Akeno, and Issei had been recalled from the medical bay, their critical injuries stabilized by high-tier healing magic, though their uniforms remained torn and their faces bruised. Issei stood with his fists clenched, glaring at the floorboards, tears of bitter humiliation dripping from his chin. Kiba held his bandaged shoulder, unable to meet Karlamine's gaze. Akeno stood quietly behind Rias, her head bowed in profound shame.

And in front of them stood Rias Gremory, her head lowered, her crimson hair falling forward to hide her tear-stained eyes. She stood like a condemned prisoner awaiting execution, bracing herself for the final humiliation of being formally claimed as Riser's property in front of the entire Underworld nobility.""")

chapters[58] = ("Tearing the Marriage Vellum", """# Chapter 58: Tearing the Marriage Vellum

The ceremonial victory fanfare sounded from the stadium brass horns, its regal chords echoing across the Lilith amphitheater.

Grayfia Lucifuge stepped onto the raised marble dais, holding a ceremonial tray of polished obsidian. Resting upon the dark stone was an ancient scroll of golden vellum, tied with red and gold silk cords and stamped with the wax seals of both House Gremory and House Phenex—the official engagement contract, drafted two centuries earlier by the clan elders.

The stadium loudspeakers carried Grayfia's formal proclamation to every corner of the capital:

"Under the ancient laws of the Rating Game and the civil statutes of the Seventy-Two Pillars, the dispute regarding the noble betrothal has been settled by force of arms. The victor, Lord Riser Phenex, possesses the legal right to execute the contract and claim the hand of Lady Rias Gremory."

Grayfia turned toward Riser, bowing with immaculate, stoic grace as she offered the obsidian tray.

"Lord Riser. The contract awaits your confirmation."

Across the dais, Issei Hyoudou let out a muffled, agonizing groan, his fingernails digging so deep into his palms that blood dripped onto the marble. "President... no..."

Rias closed her eyes tightly, her lower lip trembling as she prepared herself for the inevitable decree. She had lost the game. By all the laws of their society, she was now his property—a political trophy to be taken back to the Phenex estate. Her shoulders shook as quiet, helpless tears fell onto her ruined uniform.

Riser stepped forward. His polished leather boots clicked softly against the obsidian, stopping before the tray.

He reached down, taking the ancient vellum scroll in his hands. He did not immediately sign it, nor did he present it to the cheering crowd. He turned the heavy parchment in his fingers, feeling the dried ink of the elders' signatures and the brittle wax seals that had bound two noble houses for generations.

He turned to face Rias.

"Look at me, Rias," Riser commanded softly.

Rias slowly lifted her head. Her blue-green eyes were red and swollen, filled with the bitter, hopeless surrender of a defeated princess. "What do you want, Riser? You've won. You've humiliated my peerage in front of the entire world. Do you want me to beg for your favor?"

Riser looked at her. Through *Ember-Sight*, he saw her crushed spirit—a proud, spoiled girl whose illusions had been shattered by the hammer of reality.

"I do not need your begging, Rias," Riser spoke, his baritone voice echoing through the broadcast crystals with calm, startling clarity. "And House Phenex has no need for a broken bride dragged to the altar in chains."

He turned his amber gaze toward the royal VIP box, addressing Sirzechs Lucifer, Zeoticus Gremory, and the Seventy-Two Pillar council elders directly.

"For three centuries, our noble houses have traded our sons and daughters like livestock to patch up decayed bloodlines and secure commercial borders," Riser declared, his voice ringing across the amphitheater with cold, razor-sharp authority. "We call ourselves the rulers of the Underworld, yet we hide behind arranged contracts because we are terrified of standing on our own strength. House Phenex does not require a political crutch to maintain our sovereignty."

Riser raised both hands, gripping the edges of the ancient vellum scroll.

*Riiiiiiip!*

The sharp, violent tearing of parchment echoed across the entire stadium like a gunshot.

The cheering of half a million spectators choked in their throats. The royal VIP pavilion went completely dead. 

With two deliberate, powerful motions, Riser ripped the ancient marriage contract in half, then tore the halves into quarters, letting the golden fragments of wax and vellum flutter through his fingers like fallen autumn leaves.

Rias's eyes widened in sheer, uncomprehending shock. Her breath hitched, her hands flying to her mouth as she stared at the shredded contract at his feet. "Riser... what... what are you doing?!"

In the royal box, Zeoticus Gremory vaulted out of his seat, his jaw dropping so far his goblet tumbled from his hand and shattered against the marble floor. "He... he tore the contract?!"

Lord Phenex sat motionless, his golden eyes widening in profound astonishment, while Sirzechs Lucifer leaned forward, his hands gripping the railing in absolute disbelief.

Riser looked down at the shredded vellum, then lifted his amber eyes to meet Rias's bewildered gaze.

"A true King does not build his house upon forced signatures and weeping women," Riser declared, his voice ringing across the amphitheater with majestic, unyielding authority. "You wanted your freedom, Rias. Now you have it.""")

chapters[59] = ("A Contract Cast Into the Wind", """# Chapter 59: A Contract Cast Into the Wind

The silence that blanketed Lilith Stadium was heavier than a mountain of lead.

Five hundred thousand devils, from the lowliest imp to the Four Great Satans, stared at the ceremonial dais in absolute, paralyzed astonishment. In three thousand years of Underworld history, an arranged marriage contract backed by two Great Pillar houses had never been publicly destroyed by the victor of a Rating Game. It was an act of unfathomable defiance—an aristocratic thunderclap that defied every tradition of their feudal society.

Riser Phenex did not wait for the crowd to recover their senses.

He raised his right palm over the shredded pieces of golden vellum lying upon the obsidian tray. A soft, brilliant spark of the Ancestral Phenex Flame ignited at his fingertips, washing over the torn parchment.

*Fwoooom.*

The golden fire consumed the brittle vellum in seconds, reducing the ancient legal document to a swirling cloud of sparkling, pearlescent ash. Riser brought his hand to his lips and blew gently.

The artificial breeze of the stadium caught the glowing embers, scattering them across the white marble dais, carrying the ashes of the marriage contract into the void of the Underworld.

Rias Gremory stood frozen, her trembling hands still pressed against her mouth, tears spilling over her lashes in an overwhelming torrent of shock, relief, and profound bewilderment. "Why... why would you do that? You spent two months training... you humiliated my peerage... why throw the contract away?"

Riser stepped forward until he stood two paces before her, his amber eyes looking down into hers with quiet, aristocratic certainty.

"I did not enter the arena to win a bride, Rias," Riser answered, his voice soft enough that only she and her retainers could hear. "I entered the arena to wake you up. You lived in a fairy tale where you believed that because your brother is Lucifer, the world would indulge your tantrums. You dragged four innocent children into a war they were never prepared to fight, purely to satisfy your romantic vanity."

Rias flinched as if struck by a physical blow, ducking her head in fresh shame.

"I tore that contract because House Phenex has no need for a forced alliance," Riser continued, his tone firm and unyielding. "If you ever wish to stand beside me, Rias, you will do so not as an arranged prize, but as a sovereign peer who has earned her place through her own strength. Until that day comes, you are merely a little girl with red hair."

Behind Rias, Issei Hyoudou stared at Riser with wide, tear-filled eyes, his fists trembling at his sides. For two months, he had viewed Riser as an evil, arrogant monster who wanted to rape and enslave the woman he loved. And now, the golden-haired nobleman had casually tossed the prize away, exposing Issei's hatred as foolish, adolescent delusion.

Riser turned his back on House Gremory, walking toward his assembled retinue.

Karlamine and Siris stood at attention, their eyes shining with fierce, reverent pride. Yubelluna offered a deep, graceful curtsy, while Ravel adjusted her spectacles, her sharp blue eyes glistening with quiet tears of admiration for her brother.

"Retainers of House Phenex," Riser commanded, his baritone voice ringing out across the quiet stadium. "Our business here is concluded. Form ranks."

"Yes, my King!" the fifteen retainers answered in thunderous unison.

A brilliant golden magic circle, emblazoned with the roaring crest of the immortal Phoenix, expanded beneath their boots. 

As the golden pillar of teleportation light engulfed them, Riser Phenex looked up at the royal VIP box one last time. He did not bow to Sirzechs Lucifer, nor did he offer a salute to the council elders. He stood tall, proud, and sovereign—an immortal who had shattered the chains of fate and announced to the Three Factions that a new era had begun.

With a final flash of solar radiance, House Phenex vanished from the arena, leaving the Underworld forever changed in their wake.

In the royal box, Sirzechs Lucifer slowly closed his eyes, a faint, wry smile touching his lips. 

"Zeoticus," Sirzechs said softly to his stunned father. "Your daughter was not defeated by a suitor. She was spared by a King.""")

# Enrichment dictionary to expand each chapter to comfortably 1,150-1,350 words
enrichments = {
    55: """

Riser walked slowly across the charred grass, the heat of the courtyard parting before him.

"You have spent your entire life in a gilded cage, Rias," Riser spoke, his voice echoing off the scorched bricks of the Old Schoolhouse. "You were told that because your hair was red, you were destined for greatness. Your father indulged your hobbies, your brother gave you a prime mortal territory as a playground, and you surrounded yourself with servants who told you only what you wished to hear."

Rias trembled, the crimson Destruction aura around her fists flickering erratically. "They aren't servants! They are my friends! They are my family!"

"A King who treats her soldiers like friends in the drawing room gets them slaughtered on the battlefield," Riser countered coldly. "Look at what happened today. Your Pawn almost tore his own heart out trying to imitate a dragon. Your Knight has a broken collarbone because he fought with blind fury. Your Rook was crushed because you never taught her how to brace against superior mass. And your Queen was burned out of the sky because she hated her father more than she loved your banner."

Every word struck Rias like a physical lash. She wanted to scream, to unleash another blast of Destruction and prove him wrong, but her mana circuits were burning with agonizing exhaustion. The red spheres in her hands sputtered and dissolved into thin smoke, leaving her defenseless on the broken lawn.

"If you truly loved them, Rias," Riser concluded, stopping five paces before her, "you would have made them strong. Instead, you made them fragile, just like yourself."
""",
    56: """

In the silence that settled over the ruined courtyard, Riser looked down at Rias's trembling shoulders. 

He withdrew his hand from her sternum, stepping back with the quiet discipline of a warrior whose mission was accomplished. Around them, the dust began to settle on the shattered flagstones of Kuoh Academy. The replica trees stood charred and broken, while above, the artificial amethyst dome flickered as the Lucifer technicians began the deactivation sequence.

"You have lost the game, Rias," Riser repeated, his tone devoid of mockery. "Stand up. You are still the daughter of House Gremory. Do not let the spectators see you crawling in the dirt."

Rias struggled to her feet, leaning heavily against the stone balustrade of the tower. Her legs shook, her school uniform torn at the knees, her hair coated in grey plaster dust. She looked at Riser with wide, haunted eyes—not the eyes of a spoiled heiress, but of someone who had peered into the depths of true power and realized how small she truly was.

Across the lawn, Karlamine, Siris, and Ravel advanced in formation, halting five paces behind Riser. 

"The arena relays have been switched to broadcast mode," Ravel reported, her voice carrying a quiet, respectful gravity. "The ceremonial dais has been prepared in the center of Lilith Stadium. Lord Sirzechs and the Council of Elders await the formal presentation."

Riser nodded. He didn't offer Rias his hand, nor did he demand she walk beside him. He turned toward the emerging silver magic circle, stepping onto the teleportation matrix with his retinue, allowing Rias to step onto her own platform with what little dignity she could salvage.
""",
    57: """

In the royal VIP pavilion, the debate among the Seventy-Two Pillar patriarchs broke out like a sudden storm.

Lord Bael slammed his heavy fist onto the marble balustrade, his booming voice carrying across the terrace. "Did you see that, Zeoticus?! Your daughter possessed the Power of Destruction—the supreme offensive inheritance of our bloodline! And Riser Phenex walked through her lances as if they were spring rain! That wasn't just regeneration; that was conceptual absorption! The boy has unlocked something ancient!"

"The Nirvana Crucible," Lord Phenex murmured, setting down his golden goblet with quiet, absolute authority. "The original art of our progenitor. For two thousand years, our clan forgot that fire is not merely heat; it is transformation. My son has remembered."

Across the gallery, the elder councilors of House Sitri and House Agares were rapidly consulting their grimoires, comparing the battle footage with pre-war archival records. 

"If House Phenex has mastered anti-destruction warding and holy light absorption," one elder whispered in terror, "the entire military balance of the Underworld must be recalculated. They are no longer an agricultural and medical clan. They are a primary shock force."

Down on the ceremonial dais, the cheering of the common devils in the amphitheater was deafening. Half a million spectators stomped their boots, waving crimson and gold banners. They had expected an embarrassing spectacle of a spoiled noble forcing a helpless bride into marriage; instead, they had witnessed the birth of a generational titan who had dismantled an entire high-class peerage without taking a single wound.

Zeoticus Gremory looked down at his trembling hands, the weight of the defeat crushing his proud posture. "We underestimated him, Phenex. We thought your son was playing at war. We didn't realize he had built an army."

Lord Phenex did not offer a soothing platitude. He leaned back in his velvet chair, his golden eyes cold. "You assumed my blood was weak because we chose not to participate in your factional squabbles. But a phoenix does not forget how to burn, Zeoticus. It merely waits for the ashes to cool before rising once more."
""",
    58: """

On the ceremonial platform, the silence of the defeated Gremory retainers was agonizing.

Issei Hyoudou stood with his bandaged arms shaking, his swollen face turned toward the marble floor. Beside him, Kiba held his broken shoulder in a sling, while Koneko sat quietly on a stone bench, holding an ice pack against her bruised ribs. Akeno stood with her head bowed, her priestess robes scorched black, unable to look into the cheering crowd.

When Riser gripped the golden vellum of the marriage contract, every breath in the stadium hitched. 

The council elders leaned forward, expecting the formal sealing ceremony—the moment where Riser would stamp his signet ring into the hot wax, legally declaring Rias Gremory to be his property and cementing House Phenex's dominion over the southern territories.

Instead, the sound of tearing vellum split the air like thunder.

Issei's head snapped up. His jaw dropped, his bloodshot eyes widening in absolute, disbelieving horror. "He... he tore it?! He spent two months beating us half to death... just to tear it up?!"

Kiba blinked, his hand slipping from his sling as he stared at the golden fragments drifting across the floor. "He... he rejected the alliance?"

Akeno looked up, her violet eyes wide with profound shock. She looked at Riser's face—calm, proud, and radiating the majestic authority of an ancient emperor—and for the first time, she understood why he had looked at her with pity in the rain. He was not a man who fought for scraps or titles. He was a King who answered to no one.
""",
    59: """

As the golden ashes of the contract scattered into the dark sky of Lilith, Rias Gremory remained rooted to the spot, her mind reeling in absolute disorientation.

For two years, that marriage contract had been her nightmare—a dark, confining prison that loomed over her future, driving her to flee to the mortal world, to start the Occult Research Club, and to desperately reincarnate any human with potential to fight for her freedom. She had hated Riser Phenex with every fiber of her being, viewing him as the symbol of everything rotten and oppressive in their feudal society.

And now, with a single flick of his wrist, he had reduced that nightmare to ash.

"Why...?" Rias whispered, her voice trembling as she looked at him. "If you didn't want the marriage, why fight the Rating Game at all? You could have simply refused the contract in the council chambers."

Riser paused at the edge of the golden teleportation circle, turning his head slightly to look at her over his shoulder.

"Because if I had refused the contract in council, Rias, you would have believed you defeated me through your stubbornness," Riser answered, his amber eyes piercing through her soul. "You would have returned to your clubhouse, proud and delusional, waiting for the next crisis to crush you. I fought this game to teach you the difference between true power and petulant noise."

He turned away, stepping into the pillar of golden light.

"Grow up, Princess of Ruin. The world outside your schoolroom is full of wolves. And next time, there will be no arbiter to call a spatial retreat."

The golden light flared, engulfing the fifteen retainers of House Phenex, vanishing from Lilith Stadium in a blinding flash that left the entire Underworld echoing with the name of Riser Phenex.
"""
}

print("Enriching chapters 55 to 59...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    full_content = content.strip() + "\n" + enrichments[num].strip() + "\n"
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(full_content)
    words = len(full_content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

# Audit
print("\nAuditing chapters 55 to 59...")
audit_failed = False
for num in range(55, 60):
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
    print("\nSUCCESS: All chapters 55 to 59 meet strict word count and quality requirements!")
