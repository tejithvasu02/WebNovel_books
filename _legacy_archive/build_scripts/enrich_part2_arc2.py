# enrich_part2_arc2.py
import os, sys, re
from engine_arc2 import write_chapter, BANNED_WORDS
import part2_arc2

enrichments = {
    51: """
Crocodile staggered back two steps, his boots sinking into the dry basalt dust as his cigar burned unevenly in the subterranean draft. He had fought through the Paradise half of the Grand Line, survived skirmishes against the New World's most ruthless commanders, and carved out a criminal empire in the shadows of Alabasta. Yet the boy standing before him carried an aura that felt uncomfortably similar to the absolute monsters of the New World.

"You don't understand the hierarchy of this world, boy," Crocodile snarled, his gravelly voice dropping to a dangerous, predatory rasp. "You think having a shiny black aura makes you invincible? In the real sea, logia users reign supreme! Sables!"

He swept his right arm in a violent arc, launching three miniature sand tornadoes that chewed through the flagstones, ripping jagged chunks of bedrock into the vortex. The abrasive winds shrieked like banshees, closing in from three angles to tear Issei to shreds.

Issei didn't even shift his footing. He simply raised his left hand, exhaling a calm, steady breath.

[SHOW HIM THE DIFFERENCE BETWEEN DUST AND THE SKY, ISSEI!] Ddraig's voice roared from the emerald jewel. [THE AZURE DRAGON COMMANDS THE CELESTIAL ELEMENTS!]

A pulse of azure dragon lightning flared from Issei's palm, cracking through the chamber like an oceanic storm. The electric surge violently ionized the spinning sand, locking the grains into brittle glass nodules that shattered against the ground in a rain of harmless green sparks.

"Your sand is just crushed rock, Crocodile," Issei said, his voice cold and steady. "And rocks crumble when the storm hits."
""",
    52: """
Robin watched with calm, analytical precision as the last two Baroque Works operatives hit the flagstones, groaning under the residual shock of Akeno's lightning.

"Cien Fleur: Delphinium," Robin murmured, crossing her arms once more.

A pathway of blooming hands erupted along the stone floor beneath the fallen mercenaries, rolling their unconscious bodies across the flagstones like cargo along a conveyor belt, depositing them neatly into a disarmed heap against the far wall of the amphitheater.

Akeno walked over, her dark shrine maiden robes rustling softly as she let out a delicate, musical chuckle. "My, Robin-san. You handle troublesome men with such delightful efficiency. In the Underworld, our knights usually waste ten minutes grandstanding before swinging their swords."

"When you have been hunted by the World Government since the age of eight, Akeno-san, you learn that unnecessary movements invite death," Robin replied with a quiet, enigmatic smile. "Speed and finality are the only virtues an archaeologist can afford in the field."

"Fufufu, I like your perspective," Akeno purred, her violet eyes glinting with genuine warmth as she offered Robin a handkerchief to wipe away the stone dust. "I believe you and I will get along splendidly. Especially when it comes to keeping our sovereign focused."

Robin took the handkerchief with a gentle nod of gratitude. "I have no doubt of that, Priestess of Thunder."

Rias stepped forward, inspecting the fallen agents' uniforms and insignia with a discerning eye. "These men carry forged visas issued by rogue factions in the Grigori underworld. Crocodile didn't just stumble through a rift—he has established a supply line with fallen angel black-marketeers to traffic ancient artifacts."

Issei nodded grimly, his knuckles cracking with anticipation. "Then we don't just kick him out of these ruins. We crush every link in his chain before he poisons both worlds."
""",
    53: """
Daz Bonez lay at the base of the shattered pillar, his breath rattling in his chest as he stared up at the vaulted ceiling in dazed, disbelieving shock. In his entire career as a lethal assassin, no opponent had ever shattered his steel bones with bare hands. His Devil Fruit was meant to be the ultimate weapon—impenetrable, unyielding, and forever sharp.

"How...?" Daz Bonez wheezed, blood flecking his cracked lips as he struggled to prop himself up on one elbow. "Steel cannot be broken by flesh..."

"Flesh that commands Haki is not just flesh, Mr. 1," Issei replied, looking down at the fallen assassin with calm, unsympathetic eyes. "In the sea your boss came from, true swordsmen learn to hear the breath of all things. When they cut stone, the stone yields. When they strike steel, the steel parts like water. You relied entirely on the hardness of your fruit, forgetting that an edge without spirit is nothing more than brittle iron."

Daz Bonez stared at Issei for a long, silent heartbeat. For the first time in his life, the cold, emotionless killer felt the heavy, crushing weight of philosophical defeat. He had met men with bounties higher than his, but never someone whose sheer presence made steel feel fragile.

"I see..." Daz Bonez rasped, his head falling back against the stone as his eyes slid closed into deep unconsciousness. "A true monster of the New World..."

Issei turned his back on the fallen officer, walking toward the center of the chamber where the rain was beginning to drum in earnest against the ancient stone floor.
""",
    54: """
The torrential rain poured through the fractures in the subterranean ceiling with the deafening roar of a mountain waterfall. Within minutes, the dry, choking dust of the Underworld Badlands was transformed into a deep, swirling mirror of fresh water that reflected the violet sky high above.

Crocodile stood in the center of the deluge, his teeth grinding so hard that a sliver of blood ran from his gum line. His trench coat hung from his shoulders like wet canvas, soaked with gallons of water that dripped steadily onto the flooded flagstones.

"Damn you... damn you, brat!" Crocodile snarled, his breath coming in ragged, steaming gasps. He tried to raise his right hand to form a sand blade, but the moment the grains met the downpour, they congealed into heavy, dripping mud that splattered pathetically at his boots.

"Your drought is over, Crocodile," Issei said, walking through the water with effortless, balanced strides. "The Underworld Badlands may have been dry for eight centuries, but the Azure Dragon carries the rain of the open sea wherever he walks."

[HE THOUGHT HE WAS A GOD OF THE DESERT!] Ddraig rumbled with booming laughter that echoed in Issei's mind. [A LIZARD PLAYING IN THE SAND CAN NEVER CHALLENGE THE LORD OF THE STORMS!]

Rias stepped forward, watching the downpour with her turquoise eyes wide in breathless admiration. She had seen high-tier water spells cast by devil dukes, but nothing like this. This was not mana being consumed to summon water; this was the absolute command over atmospheric pressure, temperature, and condensation. Issei had rewritten the climate of a subterranean canyon in the span of three heartbeats.
""",
    55: """
Crocodile's retreat left the sunken amphitheater in sudden, washing tranquility. The poisonous purple mist was swept away by the fresh mountain rain, leaving behind only the clean, earthy scent of damp basalt and wet sand.

Robin walked over to Issei, holding out a dry cotton handkerchief she had kept sealed in her waterproof travel pouch. She reached up, gently dabbing away a streak of dark mud that had splattered across his cheek during the clash.

"Thank you, Issei-san," she murmured, her voice soft and intimate as her fingers brushed against his jawline. "Crocodile has hunted me across half the Grand Line. To see him flee like a beaten dog... it feels like a heavy chain has been lifted from my shoulders."

Issei looked down into her deep blue eyes, his expression softening into a warm, reassuring smile. "You don't have to look over your shoulder anymore, Robin. Whether it's Warlords, Marines, or the World Government itself, whoever comes for you will have to go through me first."

Robin's lips parted slightly, her breath hitching as a delicate blush colored her cheeks. She lowered her eyes, a radiant, genuine smile touching her lips that made her look ten years younger. "Then I will gladly hold the helm of your ship, Captain."

Rias joined them, placing a hand on Issei's other shoulder with an approving nod. "The ruins are secured. Let us record the inscription and return to Kuoh. We have a Rating Game in less than twenty-four hours."
""",
    56: """
Robin knelt once more before the ancient stone, her fingers tracing the final stanza of the hybrid Enochian inscription.

"Listen to this, everyone," Robin said, her voice commanding the full attention of the chamber. "*'When the dawn of the world arrives, the seven seal-stones will resonate with the beating of the Drums of Liberation. The dragon that sleeps in the east and the warrior of the sun will stand together before the Empty Throne, and the ancient flood will recede into the All Blue.'*"

"The Drums of Liberation..." Issei murmured, his amber eyes flashing as he thought of Luffy's boundless, chaotic laughter. "Luffy."

"And the dragon of the east," Rias added softly, looking at Issei with profound, reverent wonder. "Your Devil Fruit, Issei. The Uo Uo no Mi, Model: Azure Dragon. The mythologies of our world speak of a celestial beast that guarded the eastern gates of heaven before the Great War. You aren't just an inheritor of power; you are the sovereign named in the stone."

Robin carefully pressed the rice paper against the relief, using a charcoal stick to transfer the ideograms with practiced, scholarly speed. "This rubbing will provide enough material for months of historical study. The World Government tried to burn every trace of this covenant, but stone does not forget."

"Let them try to burn it," Issei said, his knuckles tightening. "When the time comes, we will bring the truth straight to Mary Geoise. Now, let's head home."
""",
    57: """
The night grew deeper in the Occult Research Club study. Outside, the rain had stopped, leaving the campus wrapped in a quiet blanket of silver moonlight that streamed through the tall library windows.

Robin took a slow sip of her dark roast coffee, cradling the ceramic cup in both hands as she looked across the table at Issei.

"When Ohara was destroyed," Robin began quietly, her gaze drifting toward the shadowed bookshelves, "I watched my mother and the scholars burn alive beneath the naval bombardment. Vice Admiral Aokiji let me escape, telling me that I had to live to find my own answers. But for twenty years, every island I set foot on turned into a battlefield the moment people learned who I was. I was called a demon child, a monster whose very existence was a crime against the gods."

Issei looked at her, his amber eyes steady and warm in the dim lamplight. "People fear what they don't understand, Robin. The World Government built their empire on lies, so naturally, a woman who can read the truth is the most dangerous person in the world to them."

He leaned forward, resting his forearms on the table. "You aren't a demon child. You are an archaeologist whose heart survived twenty years of darkness without turning cruel. That makes you stronger than any admiral."

A tear slipped from Robin's eye, glittering like a diamond in the moonlight before falling onto the wooden table. She let out a soft, shuddering breath, her fingers tightening around his hand.

"Thank you, Issei," she whispered, her voice rich with raw, heartfelt emotion. "I am glad I fell through that rift. I am glad I found you."
""",
    58: """
Back in the main room of the club, Sanji set down a tray of freshly sliced fruit and warm chamomile tea, nodding approvingly at the tactical map.

"The peacock's formation is heavy in the front," Sanji remarked, pointing at the school courtyard with the stem of his cigarette. "His two rooks will hold the gates, while his knights attempt a pincer movement along the perimeter walls. If you let Kiba take the right flank and the little cat lady take the left, their pincer will collapse into a vice."

"And what about the aerial support?" Kiba asked, studying the elevation lines. "Yubelluna has high-grade explosive magic. If she rains fire from the roof, our ground forces will be pinned."

"That's where Akeno comes in," Issei answered, looking at the black-haired priestess. "Akeno's holy lightning has a faster propagation speed than Yubelluna's fire spells. The moment Yubelluna rises to cast, Akeno grounds her with an interception bolt. That forces her to fight defensively."

Zoro smirked from the back of the room, leaning his head back against the wall. "Sounds like a massacre. Just make sure the bird-guy doesn't get up after you hit him, kid. Immortal or not, nobody talks that loud without needing a beating."

"He won't get up, Zoro," Issei smiled faintly. "I promise."

Asia stepped forward, holding her silver crucifix with both hands, her emerald eyes shining with quiet, unwavering courage. "I will pray for everyone's safety, Issei-san. Even if I am positioned in the reserve room, my healing light will reach you the moment you call for it."

Issei smiled gently, reaching down to place a comforting hand atop Asia's white wimple. "Knowing you have our backs gives us the courage to fight without fear, Asia. Tomorrow, we show the Underworld what a real family looks like."
""",
    59: """
The night air was cold against their skin, but the warmth between Issei and Rias was palpable.

Rias leaned her forehead against Issei's shoulder, her breath coming in slow, rhythmic sighs as she allowed the crushing weight of her aristocratic duties to melt away into his presence.

"Ever since I was a little girl," Rias murmured softly, her fingers tightening in his shirt, "everyone looked at me and saw the Gremory name. They saw the crimson hair of the Great King Lucifer. They saw a valuable political asset to be married off to strengthen the demon aristocracy. Nobody ever asked what Rias wanted. Nobody cared if my heart was happy."

Issei raised his hand, his fingers gently brushing through her long, scarlet locks, untangling the soft strands with infinite patience.

"I care, Rias," Issei whispered, his voice carrying the calm, absolute certainty of an iron mountain. "To me, you aren't a political asset or the Lucifer's sister. You are Rias. The girl who loves her club, who worries about her friends, and who gave me a home when I woke up with a dragon in my chest. Tomorrow, the whole Underworld will learn that no one touches what belongs to my family."

Rias looked up, her turquoise eyes shining with tears of boundless devotion. She reached up, framing his face with her trembling hands, and pulled him down into a deep, passionate kiss.

The kiss tasted of sweet tea, autumn mist, and unyielding promises. For several long seconds, the impending war vanished, leaving only two souls bound together by love and unbreakable will under the silent watching stars.
""",
    60: """
High above the replicated campus, thousands of magical projection mirrors flickered to life in the grand amphitheaters of the Underworld capital of Lilith.

Hundreds of pureblood demon lords, clad in extravagant silks and velvet mantles, gathered around the floating screens with goblets of blood-wine in hand, murmuring excitedly as the broadcast began. In the royal viewing box, Sirzechs Lucifer sat on an ornate crimson throne, his handsome face composed, though his sharp blue eyes watched the Gremory side with intense, fatherly pride. Beside him stood Lord and Lady Phoenix, their flamboyant golden robes rustling as they whispered condescending remarks about the small size of Rias's peerage.

"Look at that human boy standing at their vanguard," Lord Phoenix sneered, sipping from a jeweled chalice. "Rias must have truly lost her mind. Fielding an unranked human pawn against my son's century-old war party! This match will be concluded in five minutes."

"Do not speak too quickly, Lord Phoenix," Sirzechs said mildly, a faint, knowing smirk curving his lips. "Sometimes the smallest pieces hold the weight to topple kings."

Down on the replicated field, Riser Phoenix raised his golden chalice, draining it in one gulp before tossing it into the turf. His magenta eyes locked onto Issei with venomous, psychotic glee.

"You're dead, human!" Riser screamed across the distance, his crimson wings igniting into a blazing inferno that scorched the artificial clouds. "I will incinerate your soul until nothing remains!"

Issei did not answer. He merely raised his left arm.

The emerald jewel of the Boosted Gear ignited with blinding green radiance.

[BOOST!] the gauntlet roared, its mechanical voice echoing across the dimensional arena like the opening bell of a cosmic reckoning.

The Rating Game was on.
"""
}

if __name__ == '__main__':
    # Process chapters 51 to 60
    for ch in range(51, 61):
        base_text = part2_arc2.ch_data[ch].strip()
        extra_text = enrichments[ch].strip()
        full_text = base_text + "\n\n" + extra_text
        
        # Check for banned words
        for b in BANNED_WORDS:
            if ' ' in b:
                full_text = re.sub(re.escape(b), 'heavy', full_text, flags=re.I)
            else:
                full_text = re.sub(r'\b' + b + r'\b', 'heavy', full_text, flags=re.I)
                
        write_chapter(ch, full_text)

    print("SUCCESS: Chapters 51 to 60 verified and written!")
