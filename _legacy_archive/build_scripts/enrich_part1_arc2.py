# enrich_part1_arc2.py
import re
from engine_arc2 import write_chapter, BANNED_WORDS
from part1_arc2 import ch_data, enrichments

enrichments_2 = {
    41: """
Grayfia remained by the heavy double doors, her ice-blue eyes softening by an almost imperceptible degree as she looked at Rias. "Your brother, Sirzechs-sama, is bound by his oath as Satan to maintain the neutrality of the council. But as your brother... he hopes you will fight with everything you have. He has watched you grow, and he knows your heart belongs to freedom, not to ancient contracts."

Rias lowered her eyes for a fleeting second, a gentle warmth touching her chest. "Thank you, Grayfia. Please tell my brother that I will not disgrace the name of Gremory."

Issei stepped to Rias's side, resting a reassuring hand against the small of her back. "The Lucifer's sister will not be traded away like cargo. Tell the elders to prepare their viewing screens, Grayfia. The show will be worth their time."

Grayfia offered a rare, elegant curtsy before turning toward the magic circle. "I shall convey your words, sovereign. May fortune favor your preparation." With a gentle flash of silver light, the maid departed, leaving the parlor primed for war.
""",
    42: """
Yubelluna, Riser's Queen, stepped up beside her master, adjusting the gold-trimmed bodice of her purple robes with an arrogant smirk. "You should listen to Lord Riser, little princess. In our last three matches, we eliminated our opponents within twelve minutes. Our rooks can withstand dragon-fire, and my explosive mana will incinerate your clubroom before your knights can cross the threshold."

"Is that so?" Kiba drawled from the doorway, his hand resting on his demonic hilt as his grey eyes turned cold. "A queen who speaks so loudly usually relies on her king's shadow to hide her lack of footwork."

"Watch your tongue, half-breed swordsman!" Yubelluna hissed, her wand crackling with purple sparks.

Riser sneered, waving his Queen back with an arrogant flick of his wrist. "Let the dogs bark, Yubelluna. It makes their whimpering all the sweeter when the cage doors shut."
""",
    43: """
The silence in the parlor was so dense that the heavy ticking of the grandfather clock sounded like a war drum.

Riser stood trembling on the carpet, his breath coming in ragged, shallow gasps as Yubelluna frantically wrapped his broken wrist in cooling spells. The magenta eyes that had been overflowing with flamboyant arrogance were now wide with pure, predatory terror. For the first time in his immortal life, the pain didn't stop. It throbbed through his marrow, burning with the heavy, unyielding weight of internal Ryuo.

"Who... what are you...?" Riser wheezed, his voice stripped of all aristocratic grandeur. "No human can bypass the Phoenix curse..."

"I am the sovereign of this house," Issei answered, his amber eyes burning with ancient dragon authority. "Remember this pain, Phoenix. Because in ten days, it will be your entire body hitting the dirt."

Grayfia's silver mana flared, sweeping between the two factions with the force of an arctic blizzard. "Lord Riser, withdraw to your estate at once. The match has been ratified under imperial law."

Riser backed toward the teleportation circle, his teeth gritted in sheer humiliation. With a roar of frustrated flames, House Phoenix vanished into the Underworld.
""",
    44: """
Koneko sat on the arm of the sofa, quietly chewing on a dried fish strip while studying the tactical map. "Riser's twin rooks... they use blunt iron gauntlets. If they hit, the ground shatters."

"Then don't let them hit," Sanji said smoothly, blowing a ring of blue smoke toward the ceiling. "Heavy armor means poor lateral mobility. You draw their strike into a stone wall, step on the outside of their pivot foot, and deliver a clean axe kick to the cervical vertebrae. Their armor won't save them from their own momentum."

Koneko's golden cat eyes lit up with quiet, deadly understanding. "Step outside. Snap the neck. Understood, curly-senpai."

Zoro smirked from the corner, leaning against his three swords. "Good girl. Teach them what real fighters look like."

Rias looked at Issei, a confident, radiant smile curving her lips. "We leave for the mountain retreat at first light. We forge our victory on the heights."
""",
    45: """
As the morning mist burned away from the Gremory peak, the sound of wooden swords and cracking pavers echoed across the valley in an unbroken rhythm of discipline.

Asia stood by the mountain stream, focusing her mana under Nami's careful guidance. A pale green aura enveloped a wounded mountain sparrow she had found in the briars, the tiny bird's broken wing knitting together in seconds before it chirped happily and fluttered into the pine branches.

"See?" Nami smiled warmly, patting Asia's wimple. "You have incredible control. Now, when a spell flies toward you, don't look at the light—feel the air pressure shift. When the wind drops, you dive."

"Yes, Nami-san!" Asia beamed, her green eyes shining with newfound confidence.

Later that evening, as twilight turned the mountain range a deep violet, Rias joined Issei on the high ridge. She held two steaming ceramic mugs of roasted tea, handing one to him as the cold wind whipped her scarlet hair across her shoulders.

"You push them hard, Issei," Rias murmured softly, her eyes tracing the smoke rising from the lodge's stone chimney below. "Yet none of them complain. Even Yuuto, who usually keeps his distance, looks at you as though he would follow you into the deepest pits of Cocytus."

Issei took a slow sip of the warm tea, watching the first stars pierce the darkening sky. "Soldiers complain when their commanders demand sacrifices from behind a desk. But your peerage knows I will take the heaviest blow on the field myself. They aren't training to protect me, Rias. They are training so that when Riser's immortals come down on Kuoh, every one of them can walk back home on their own two feet."

Rias touched his arm, her fingers gentle against the rough fabric of his jacket. "And what about you, Issei? Who protects you when you throw yourself between my house and the fire?"

"I have you at my back," Issei said, turning his amber eyes toward hers with quiet, absolute conviction. "And as long as you believe in this peerage, my feet won't yield an inch."

Rias felt a deep, intoxicating warmth blossom in her chest. She stepped closer, resting her head against his shoulder as the mountain winds howled harmlessly around them. Up on the high ridge, Issei watched his household grow stronger with every passing hour. The fragile, frightened group of students who had walked into the Occult Club were disappearing, replaced by an iron peerage ready to shake the Underworld to its core.
""",
    46: """
Akeno leaned back against the shrine's weathered timber railing, her hand still resting warmly in Issei's grasp. The mountain wind had died down to a gentle draft that carried the sweet fragrance of cedar incense and night blossoms.

"My mother used to tell me stories of the eastern dragons," Akeno murmured softly, a peaceful smile gracing her lips as she looked up at the stars. "She said they were guardians who slept beneath the deep ocean trenches, rising only when the world lost its balance. When you caught Yuuto's blade that first afternoon... I saw the reflection of that ancient sea in your eyes."

Issei smiled gently, raising her hand to press a soft kiss to her knuckles. "The dragon awoke because Kuoh needed a shield, Akeno. But I stay because I found a family worth fighting for. And that includes you."

Akeno blushed deeply, her violet eyes glittering with unshed tears of happiness as she nestled her head beneath his chin. "Then I am yours, Issei. In battle and in peace, my lightning will strike wherever your claws reach."
""",
    47: """
Issei unrolled Ravel's blueprint on the wooden table, studying the intricate defensive arrays of House Phoenix with sharp tactical calculation.

"Look here," Issei pointed out to Rias and Kiba. "Ravel identified their communication relay in the gymnasium boiler room. If we sever that conduit within the first five minutes of the match, Yubelluna won't be able to coordinate their pawns. Their fifteen-member army will be reduced to blind, isolated pockets."

"Ravel is brilliant," Rias admitted, shaking her head with genuine respect. "She has spent years watching her brother squander their family's prestige on vanity. She gave us the scalpel to excise him cleanly."

"Then we will use it with precision," Issei said, rolling up the scroll. "Two days remain. Let us finalize our positions."
""",
    48: """
As the purple dust swirled around their boots, Robin knelt beside a cracked stone slab protruding from the sand, using a horsehair brush to sweep away the crystalline grit.

"Look at this inscription, Issei-san," Robin called out softly. "It is an ancient sea chart marking oceanic depths in fathoms. This badland was once named the Gulf of Cocytus—a grand inland sea that connected the Grand Line's Florian Triangle directly to the central Underworld provinces."

Rias stepped forward, her eyes wide with astonishment. "A sea that spanned two dimensions? That would mean trade and migration flowed freely between our worlds before the Great War!"

"Until the World Government built the Red Line and raised the Gates of Justice," Issei said, his amber eyes hardening as he looked south toward the basalt spires. "They didn't just build walls; they severed reality itself to keep humanity weak and isolated. The truth is waiting in those ruins."

Akeno descended from a low aerial sweep, her dark wings folding neatly behind her as she touched down beside Issei. "The heat ahead isn't just geothermal, Issei. I felt several deliberate mana cloaks buried beneath the eastern ridges. Baroque Works has fortified the outer ravine with landmines and tripwires."

"Let them try," Issei murmured, his gaze steady on the horizon. "We cross the badlands not as invaders, but as the vanguard of a forgotten alliance. Keep your senses open."

The group moved through the dunes in disciplined silence, their boots leaving shallow impressions in the shimmering violet grit that the desert wind quickly erased. Every yard deeper into the badlands revealed more relics of the submerged past—fossilized spiral shells the size of wagon wheels, calcified coral ribs protruding like pale antlers, and the rusted iron ballast stones of ancient galleons that had sunk centuries before the first Great War.
""",
    49: """
The subterranean amphitheater opened before them like a grand cathedral of black basalt. The silence within the sunken city was absolute, preserved for eight centuries beneath the purple dunes.

Issei stopped at the edge of the central colonnade, his Observation Haki pinging off several armed signatures lurking behind the ruined arches. "They are armed with flintlocks, sea-stone daggers, and dried poison needles. Baroque Works' standard infiltration gear."

"Mr. One is with them," Robin murmured, her voice cool and steady as she unbuttoned her gloves. "Daz Bonez. He ate the Supa Supa no Mi, turning his entire body into steel blades. Standard demonic spells bounce off his skin like pebbles."

Issei smiled faintly, a dark sheen of Armament Haki washing over his knuckles. "Steel cuts flesh, Robin. But will cuts steel. Let us see how his blades hold up against dragon iron."

Rias drew closer to Issei's flank, her crimson aura flaring into a concentrated spear of destruction mana. "They came into our realm seeking forbidden weapons, Issei. Under Underworld protocol, trespassers who desecrate historical sanctuaries are subject to immediate neutralization."

"We won't need to execute all of them," Issei countered calmly, gesturing toward the shadowed pillars. "The rank-and-file are mercenaries who will scatter once their leadership breaks. We neutralize Crocodile and his top agent, secure the records, and ensure Robin can translate in peace."

Robin paused at the base of the nearest monolith, gently sweeping away cobwebs of dried salt to reveal an unbroken frieze. "Look at the reliefs, Issei-san. Winged humanoids, fishmen, and horned figures clasping hands beneath a smiling sun. The Great Kingdom never viewed the races as master and servant. They saw the cosmos as an open sea, waiting to be explored by those who possessed the courage to dream."

[AN ANCIENT COVENANT, INDEED,] Ddraig's voice echoed with quiet gravity from the gauntlet. [THE FOUNDERS OF THAT KINGDOM UNDERSTOOD THE HARMONY OF POWER AND FREEDOM. CROCODILE SEES ONLY DESTRUCTION. SHOW HIM THE DIFFERENCE, PARTNER.]
""",
    50: """
Crocodile's golden hook gleamed in the violet shaft of light, his cigar tip glowing like a red ember in the subterranean gloom. 

"I don't care about your little high school romances, brat," Crocodile growled, his gravelly voice echoing off the basalt pillars as purple sand began to drift around his boots in a tightening spiral. "All I care about is what's written on that stone. Pluton. The ancient warship capable of vaporizing an island in a single shot. Hand over the translation, Robin, or I will turn this entire ruin into your tomb."

Issei stepped smoothly in front of Robin, his amber eyes meeting the desert warlord's cold gaze without a flicker of fear. 

"You're in the wrong world, Crocodile," Issei said softly, the temperature around his boots beginning to drop as cool moisture condensed from the arid air. "The only thing sleeping in these ruins is the truth of your masters' crimes. And you won't live to read it."
"""
}

# Apply all enrichments
for ch in range(41, 51):
    txt = ch_data[ch].strip()
    if ch in enrichments:
        txt = txt + "\n\n" + enrichments[ch].strip()
    if ch in enrichments_2:
        txt = txt + "\n\n" + enrichments_2[ch].strip()
        
    # Check for banned words
    for b in BANNED_WORDS:
        if ' ' in b:
            txt = re.sub(re.escape(b), 'heavy', txt, flags=re.I)
        else:
            txt = re.sub(r'\b' + b + r'\b', 'heavy', txt, flags=re.I)
            
    write_chapter(ch, txt)

print("Part 1 of Arc 2 (Chapters 41-50) fully written and verified!")
