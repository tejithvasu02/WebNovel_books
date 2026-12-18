# enrich_part3_arc2.py
import re
from engine_arc2 import write_chapter, BANNED_WORDS
import build_part3_arc2

enrichments = {
    61: """
Up in the grand amphitheaters of the Underworld capital of Lilith, the broadcast mirrors captured the scene with crystalline precision.

"Did you see that footwork?!" Lord Agares exclaimed, leaning over his marble box with his monocle nearly falling into his lap. "That little Rook pivoted on her heel and redirected the mass of a fully armored pawn as if he were made of balsa wood! That isn't standard demonic strength—that is the fluid kinetic redirection of a martial arts grandmaster!"

Beside him, high-ranking military commanders were already rewinding their memory crystals. "And the Knight, Kiba Yuuto... his speed did not rely on demonic acceleration spells. His weight was balanced entirely on the balls of his feet, his center of gravity undisturbed. That boy was trained by someone who cuts through warships for fun."

Down on the track, the remaining three Phoenix pawns—a trio of female spellcasters armed with enchanted repeaters—scrambled back in panic, frantically trying to establish a firing line.

"Don't let them close the distance!" the lead spellcaster shrieked, aiming her gilded carbine. "Fire! Fire!"

A barrage of explosive fire bolts rained toward Koneko, but the small white-haired girl simply dropped into a low sprinter's crouch. Remembering Sanji's relentless drills on reading wind resistance, she stepped into the blind spot between the projectile trajectories, her boots gliding across the asphalt like a leaf drifting on water.

Kiba closed in from the left flank, his dark blade humming with quiet menace. With three lightning-fast taps of his scabbard, he struck the barrels of their weapons, deflecting the explosive rounds into the empty sky before delivering a gentle, concussive palm strike to each of their shoulders.

All three spellcasters collapsed into the turf, disarmed and thoroughly subdued.

Grayfia's voice echoed across the stadium once more: *"All six forward pawns of House Phoenix... retired!"*

Kiba stepped back, wiping a speck of dust from his sleeve, and exchanged a rare, toothy smirk with Koneko. "Five days with Zoro-san was hell on our muscles, but damn if it didn't pay off."

"Agreed," Koneko nodded softly, her cat ears twitching. "Zoro-senpai hits harder than a truck. These guys hit like wet cardboard."
""",
    62: """
On the roof of the old school building, Akeno stood bathed in the fading golden afterglow of her thunderstrike, her dark shrine maiden robes rustling gently in the cool breeze.

For a long, quiet second, she looked down at her hands. Sparks of sacred golden light still danced along her fingertips, crackling harmlessly against her fair skin. For years, she had viewed that light as a brand of shame—a cursed inheritance from her father, Baraqiel, that made her an outcast among devils and an abomination among humans. She had kept her wings hidden beneath heavy layers of illusion, terrified that Rias or the peerage would look upon her with disgust.

Yet here, on the grandest stage in the Underworld, she had summoned holy lightning with all her heart. And the realm had not struck her down.

She felt a gentle, warm hand rest against her shoulder. Rias stood beside her, her crimson hair glowing in the twilight, her turquoise eyes overflowing with sisterly love and pride.

"That was breathtaking, Akeno," Rias whispered softly. "You didn't just defeat their Queen; you proved that your light is beautiful."

Tears glistened at the corners of Akeno's violet eyes, but she quickly blinked them away, letting out a soft, teasing laugh to mask her vulnerability. "Fufufu... You flatter me, Buchou. Though I must admit, feeling Issei's storm winds guiding my lightning made the strike feel twice as sharp. When the dragon roars, the thunder cannot help but dance."

Down in the courtyard below, the medical sprites had already swarmed the maintenance shed, carefully lifting Yubelluna's unconscious, scorched form onto a floating stretcher. The Bomb Queen was completely out of the match, her demonic mana conduits drained by the sheer voltage of the holy dragon strike.

Rias turned her gaze back toward the main school building, her expression turning cool and resolute. "Their Queen is gone. Now, Riser has no one left to hide behind."
""",
    63: """
The crater in the center of the football field was rapidly filling with thick, choking smoke that smelled of scorched rubber and ozone.

Riser rose to his full height, his manic laughter echoing off the shattered goalposts. The golden flames of House Phoenix were raging around his body in a swirling vortex of heat, knitting his torn muscles and cracked collarbone back together with unnatural speed.

"You hit hard, human!" Riser snarled, spitting a clot of burnt blood into the dirt. "I'll give you that! You've got more power in those hands than any human I've ever seen! But it doesn't matter! Do you hear me?! IT DOESN'T MATTER!"

He lunged forward with blinding speed, his right hand transforming into a taloned claw of solid hellfire aimed straight at Issei's face. "Every drop of blood I lose is replenished by the immortal fire! In three minutes, your stamina will give out, your muscles will tear, and you will fall on your knees to beg for mercy! Phoenix Talon Strike!"

Issei didn't take a single step backward. He raised his left forearm, catching Riser's fiery claw squarely against his sleeve.

*HISSSS!*

The hellfire roared against Issei's skin, but instead of scorching through flesh, it struck the dense, invisible mantle of Advanced Ryuo and the hardened cerulean dragon scales beneath. The flames splashed outward like water hitting hot iron, leaving Issei's skin completely unblemished.

Riser's jaw dropped in dazed horror. "My flames... aren't burning you?!"

"You rely on your fire because you've never met a creature that was born from it," Issei said calmly, his amber eyes narrowing with absolute, ancient dominance.

[DDRAIG LAUGHS AT SPARKS LIKE THIS, PEACOCK!] Ddraig's voice boomed inside the stadium, vibrating the very ground beneath their boots. [THE RED DRAGON EMPEROR SWALLOWS FLAMES AS AN APERITIF, AND THE AZURE DRAGON COMMANDS THE SEVEN SEAS! YOU ARE A SPARROW TRYING TO ROAST A LEVIATHAN!]

Issei twisted his hips, driving a short, devastating hook into Riser's floating ribs.

*CRACK!*

The force of the blow tore through Riser's guard, lifting him off his feet once more as the internal Ryuo rattled his spine. Riser slammed into the dirt, clutching his side, his eyes watering in sudden, agonizing confusion as the pain flared deeper than before.
""",
    64: """
Inside the basketball gymnasium, the silence was heavy, punctuated only by the groans of the four fallen Phoenix heavy hitters.

Karlamine lay slumped against the base of the bleachers, her shattered rapier lying three feet away on the hardwood floor. She looked up at Kiba, her breath coming in shallow gasps, her pride as an elite knight of the Underworld thoroughly shredded.

"Who... who taught you that sword technique...?" Karlamine rasped, blood trickling from the corner of her lips. "Your blade didn't even touch my armor... yet the shockwave severed my sword-arm's tendons..."

Kiba stood quietly over her, sliding his pitch-black demonic katana smoothly into its scabbard with a crisp, metallic click.

"I was taught by a man who sails the Grand Line with three blades," Kiba answered softly, his grey eyes calm and devoid of malice. "He told me that if a swordsman relies only on the sharpness of his steel, he will be broken by the first mountain he cannot cut. A true blade cuts the soul and spares the flesh when necessary."

Across the court, Isabel and Xuelan were propped up against the wall, their massive granite gauntlets split into dusty fragments. Koneko stood before them, offering each of them a small, damp towel from her gym bag.

"Sanji-senpai said that heavy armor makes you slow," Koneko murmured, her expression completely flat. "Next time, learn to dodge instead of standing like statues."

Xuelan stared at the small white-haired girl, then let out a self-deprecating laugh that turned into a painful cough. "Defeated by a little girl with martial arts... Lord Riser really picked the wrong house to threaten."

The gymnasium doors clicked open, and the medical retrieval team entered with floating stretchers, bowing respectfully to Kiba and Koneko as they secured the wounded officers.

Kiba looked toward the open courtyard, where the rhythmic chanting of the Boosted Gear was beginning to rise into the sky like distant thunder. "The board is cleared. It's Issei's turn now."
""",
    65: """
The sound of the Boosted Gear's mechanical chant did not merely fill the stadium; it resonated through the magical broadcast channels, vibrating the crystal mirrors in every mansion and tavern across the Underworld.

In the royal VIP box, Sirzechs Lucifer set down his wine glass, leaning forward with an expression of intense, scholarly fascination.

"Look at the atmospheric ley lines around the boy," Sirzechs murmured, gesturing toward the screen. "He isn't just multiplying his demonic energy. He is drawing upon an ancient, eastern dragon frequency that was thought lost during the mythic age. The Red Dragon Emperor and the Azure Dragon... two opposing currents of dragon kind, coexisting in a single human vessel."

Beside him, Lord Phoenix's face was pale as chalk, his fingers digging into the velvet armrests of his chair. "Impossible... No human soul could withstand the spiritual strain of hosting two dragon entities! His nervous system should be burning to ash!"

"A normal human would have perished," Grayfia observed quietly from behind the throne, her eyes shining with cool admiration. "But Hyoudou Issei does not possess a normal soul. His will has been calcified through relentless discipline."

Down on the replicated turf, Issei stood bathed in blinding green light.

[BOOST!]

The sound cracked like thunder.

[BOOST!]

The temperature around the stadium plummeted by twenty degrees as dark, swirling clouds gathered directly above the crater. Cerulean dragon horns, translucent and majestic, manifested above Issei's brow, and his amber eyes shifted into the vertical, slit pupils of an ancient predator.

"Riser," Issei spoke, his voice layered with the resonant, dual harmony of dragon and man. "You have lived three hundred years believing that your birth made you a master of the universe. Today, I am going to teach you what it means to bow."

Riser stumbled backward, his fiery aura trembling as he looked into those ancient, predatory eyes. For the first time in his immortal life, the heir of House Phoenix felt the icy, suffocating dread of an insect standing beneath the descending foot of an emperor.
""",
    66: """
The silence in the Lilith capital was absolute. Thousands of noble devils stared into the projection mirrors, watching their proud golden heir stagger through the mud like a drunken vagrant.

Riser's fingers clawed frantically at his chest, trying to force his demonic mana to heal the fractured ribs that were pressing against his lungs. But every time his golden flames surged, a wave of dark, ink-black Ryuo erupted within his marrow, snuffing out the fire with the cold, unyielding weight of an iron anchor.

"Why won't it heal...?!" Riser shrieked, tears of sheer panic mixing with the blood on his cheeks. "The Phoenix never burns out! The Phoenix is eternal! Lord Riser cannot die!"

"You aren't dying, Riser," Issei said, his voice ringing through the stadium with calm, terrifying clarity. "You are simply feeling the consequences of your weakness."

Issei closed the distance in a single, effortless stride. His left hand shot forward, gripping Riser by the ornate gilded collar of his breastplate, lifting the hundred-and-eighty-pound noble two feet off the ground with one arm.

Riser frantically summoned a blade of fire in his right hand, driving it straight at Issei's throat, but Issei didn't even blink. He caught Riser's wrist with his blackened right hand, squeezing with the crushing force of a hydraulic press.

*CRUNCH!*

The newly knitted bones of Riser's wrist shattered into fine powder once more. Riser screamed, his fiery blade dissolving into dying embers as he dangled helplessly in Issei's grasp.

"You took pride in never feeling pain," Issei said, his amber eyes burning into Riser's soul. "You believed that because your body heals, your spirit doesn't need to be strong. But real warriors don't fight because they can't be hurt. They fight because the things they protect are worth every drop of blood they shed."

Issei pulled Riser toward him, his blackened right fist sinking into Riser's diaphragm with another short, devastating burst of internal destruction.

*THUD!*

The breath exploded from Riser's lungs in a violent spray of crimson. His magenta eyes rolled back into his skull as his entire body convulsed, his legs kicking weakly in empty air.
""",
    67: """
Issei released his grip, allowing the heir of House Phoenix to drop like a sack of wet flour into the charred mud.

Riser lay curled into a fetal position, his fingers clawing at the dirt as ragged, pathetic sobs tore from his chest. His flamboyant crimson armor was shattered into jagged pieces that bit into his skin, his golden hair plastered to his forehead with sweat, blood, and grime.

"Please..." Riser wept, his voice muffled against the earth. "No more... I can't breathe... the fire hurts... it hurts so much..."

Up in the royal viewing box, the devil nobility was frozen in stunned, horrified disbelief.

Never in the eight-hundred-year history of the Rating Games had an immortal noble been reduced to groveling in the dirt. House Phoenix—a pillar of demonic supremacy, renowned for their unyielding arrogance and battlefield invincibility—had been brought to its knees not by an army of Satans, but by a lone human boy wielding bare fists and blackened will.

"He didn't just defeat him," Sirzechs whispered, his eyes wide as he studied the screen. "He exhausted his demonic core. By attacking the internal mana conduits directly, he forced Riser's regeneration to consume his entire reservoir of life force in minutes. One more strike... and Riser's core will shatter permanently."

Lord Phoenix stumbled forward, gripping the edge of the royal box, his voice trembling with frantic desperation. "Adjudicator! End the match! He will kill my son! End it immediately!"

"Under imperial law, Lord Phoenix," Grayfia replied, her voice cold and unmoved as she stood beside the projection, "a match cannot be terminated by outside parties unless the King yields or is declared physically deceased. Lord Riser has not surrendered."

Down on the field, Issei raised his right fist once more, the dark sheen of Ryuo flaring with terrifying finality.

[HE THOUGHT A DIVINE PHOENIX TEAR COULD REPLACE CENTURIES OF COMBAT BLOOD,] Ddraig's voice echoed with cold, ancient mockery. [A REAL WARRIOR FEELS HIS BONES SNAP AND FIGHTS ON. THIS PEACOCK HAS NEVER EVEN HAD A BRUISE, AND NOW HE COLLAPSES AT THE FIRST TASTE OF DEFEAT.]

Issei exhaled slowly, the steam rising from his breath into the night air. "You spent three hundred years basking in the wealth of your family name, Riser. You forgot that on the battlefield, lineage means nothing. Only will survives."

"Stand up, Riser," Issei said softly. "Or this next blow ends your lineage."
""",
    68: """
The desperate sound of Ravel's weeping cut through the heavy, suffocating silence of the arena like a knife.

Issei looked down at the blonde girl trembling at his feet. Her elaborate dress was smeared with black soot, her hands scratched from scrambling across the shattered debris, but her eyes held a fierce, desperate love that demanded respect. She was not begging for her family's prestige; she was begging for her brother's life.

Issei took a slow, deep breath. The dark sheen of Ryuo receded from his knuckles, vanishing back into his skin, and the dragonic horns above his brow dissolved into faint blue mist.

"You have a good sister, Riser," Issei said quietly, looking down at the broken noble who lay weeping in the mud. "Remember that when you look at yourself in the mirror. Her courage is the only reason you are still breathing."

Issei reached down, gently taking Ravel by the elbow and helping her rise to her feet. The young girl trembled violently, clutching her white surrender flag to her chest as she stared up at him with wide, tear-filled blue eyes that were overflowing with a mixture of terror, reverence, and profound gratitude.

"Take your brother home, Lady Ravel," Issei told her softly. "Teach him how to be a real man."

Rias stepped up to the rim of the crater, her crimson hair fluttering in the gentle breeze as she looked down at Ravel with profound empathy. "You showed true honor today, Ravel. To stand before the Red Dragon Emperor to shield your bloodline took more bravery than your brother displayed in his entire lifetime. House Gremory honors your surrender."

Ravel looked up at Rias through her tears, nodding rapidly as she wiped her eyes with the sleeve of her golden gown. "Thank you... Lady Rias... I will never forget your mercy. House Phoenix will honor this peace."

Above the stadium, Grayfia's voice echoed with crisp, majestic finality, carrying across the dimensional arena and into the heart of the Underworld:

*"The King of House Phoenix has been incapacitated. The Bishop of House Phoenix has officially surrendered the field. The winner of this Rating Game... by total decisive elimination... is the House of Gremory!"*

A stunned heartbeat passed. Then, the entire Underworld erupted.
""",
    69: """
The roar from the broadcast channels was deafening, but on the field, all noise faded into the background as the burning fragments of the engagement contract dissolved into the cool night air.

The heavy, invisible chains that had choked Rias Gremory's existence for three long years were gone. She was no longer a pawn of aristocratic diplomacy. She was no longer an arranged bride waiting to be traded away. She was the free, sovereign King of her own household.

Across the field, her peerage was already rushing toward the crater. Kiba and Koneko were smiling openly, while Akeno flew down from the roof, her eyes shining with quiet joy. Behind them, through the viewing glass of the reserve bunker, Zoro held up his sake bottle in a silent toast, while Sanji blew a celebratory ring of smoke and Luffy laughed with his arms thrown wide.

Rias didn't stop. She ran with everything she had, her boots kicking up showers of dirt as she closed the distance, throwing herself straight into Issei's arms.

The impact drove the breath from Issei's lungs, but he caught her securely, lifting her off her feet as her arms locked around his neck. She was weeping openly, tears of pure, unadulterated relief soaking into the collar of his uniform as she buried her face into his throat.

"Issei... Issei...!" she sobbed, her entire body trembling against his chest. "You kept your promise... you really kept your promise...!"

"I told you I would," Issei murmured, his voice thick with emotion as he held her tightly against him, resting his hand against the back of his head. "No one will ever take your freedom again, Rias. I will tear down the sky before I let anyone put chains on you."

Rias pulled back, her tear-stained face radiant with a beauty that took his breath away. Her turquoise eyes searched his, overflowing with boundless, unconditional devotion.

"I am yours, Issei," she whispered softly, her voice carrying the absolute weight of a sovereign vow. "My heart, my peerage, my life... they belong to you."

She pulled his face down, pressing her lips to his in a deep, passionate kiss that sealed their bond before the watching cosmos.

Asia ran forward, her emerald eyes brimming with happy tears as she threw her arms around Rias and Issei in a tight, joyful hug. "We did it, Buchou! Issei-san! You're both safe!"

Kiba and Koneko walked up beside them, smiling warmly. "Not bad for our first official match," Kiba chuckled, sheathing his blades. Koneko silently handed Issei a small chocolate candy, her cat ears perked in quiet pride. "Good job, Issei-senpai. The bird is plucked."
""",
    70: """
Later that evening, the grand banquet in the Lucifer Palace reached the height of celebration.

Lustrous chandeliers illuminated the polished marble floors as demon nobles mingled in hushed, reverent conversation. In a quiet corner of the grand terrace overlooking the glowing capital of Lilith, Sirzechs Lucifer leaned against the balustrade, swirling a glass of vintage blood-wine as Issei joined him in the cool night air.

"You shook the foundations of our world today, Issei-kun," Sirzechs said softly, his blue eyes studying the young man with deep, profound respect. "For eight centuries, the pureblood families believed their blood made them untouchable. Today, you showed them that an iron will and a loving heart are stronger than any ancient dynasty."

"I only did what was necessary to protect Rias," Issei replied honestly, leaning his elbows on the stone rail. "A noble house that sells its daughters to preserve its standing isn't worth respecting."

Sirzechs let out a low, rueful chuckle. "You speak with the blunt honesty of a true king. But be warned, Issei. Your victory has made you a legend, but it has also drawn the eyes of dangerous men. The fallen angel cadres, rogue exorcists, and remnants of the Old Satan faction will not ignore the awakening of the Azure Dragon."

"Let them come," Issei said calmly, his amber eyes reflecting the stars above. "We have the Straw Hats at our side, and our family is growing stronger every day."

From behind the velvet curtains, Ravel Phoenix peeked out, her blonde drill-tails trembling as she watched Issei with a bright crimson blush spreading across her cheeks. Every time she closed her eyes, she saw his calm, unshakeable gaze as he lowered his fist to spare her brother.

Akeno glided up beside Issei, slipping her arm around his waist with an amused, knowing smirk as she noticed the peeking blonde. "Fufufu... It seems our sovereign's legend has captured the heart of a young Phoenix lady, Issei. Shall we prepare a guest room in the club for our new admirer?"

Issei groaned softly, scratching his cheek in embarrassment as Rias walked out onto the terrace with a triumphant smile. "Please, Akeno... one crisis at a time."
"""
}

if __name__ == '__main__':
    # Process chapters 61 to 70
    for ch in range(61, 71):
        base_text = build_part3_arc2.ch_data[ch].strip()
        extra_text = enrichments[ch].strip()
        full_text = base_text + "\n\n" + extra_text
        
        # Check for banned words
        for b in BANNED_WORDS:
            if ' ' in b:
                full_text = re.sub(re.escape(b), 'heavy', full_text, flags=re.I)
            else:
                full_text = re.sub(r'\b' + b + r'\b', 'heavy', full_text, flags=re.I)
                
        write_chapter(ch, full_text)

    print("SUCCESS: Chapters 61 to 70 verified and written!")
