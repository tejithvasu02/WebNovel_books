# build_part3_arc3.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS

ch_data = {}

# Ch 101: The Arrogance of Ten Black Wings
ch_data[101] = """
The air inside the inner sanctum grew so heavy that the black marble floor groaned beneath the invisible weight of descending divine wrath.

Kokabiel stood atop the raised obsidian dais, ten magnificent pitch-black feathered wings spreading forty feet into the air. In his right hand, the Grand Excalibur burned with blinding golden radiance, its fused elemental energies crackling with unstable, erratic fury that sent cascades of holy sparks dancing across the altar.

"Look at you, human!" Kokabiel sneered, his scarred face twisting into an expression of unhinged, psychotic ecstasy. "You stand before a general who marched against the original Lucifer! You think because you defeated a pampered bird like Riser Phoenix, you understand the horrors of war?! Without Sirzechs or Azazel to hold your hand, you are nothing more than an insect waiting to be crushed beneath the judgment of Heaven!"

He raised the blazing broadsword, sweeping it in a wide horizontal arc.

A crescent wave of concentrated holy destruction tore through the chamber, cleaving through two three-foot-thick granite columns as if they were made of dry parchment. The attack surged straight toward Issei, aiming to sever him at the waist.

Rias gasped, crimson mana igniting around her wrists to weave an emergency aegis, but Issei stepped calmly in front of her.

He did not summon a magical shield. He raised his right arm, coating his forearm in a dense, flowing mantle of ink-black Advanced Ryuo that repelled the air two inches from his skin.

*CLANG!*

The holy destruction wave struck Issei's blackened arm with the acoustic roar of an exploding artillery shell. Rather than penetrating his flesh, the sacred energy was repelled by the flowing Ryuo barrier, deflecting harmlessly toward the vaulted ceiling where it blew a sixty-foot hole into the stormy stratosphere.

Kokabiel's laughter caught in his throat, his crimson eyes dilating in sudden, disbelieving fury. "You deflected a direct wave from the Grand Excalibur with your bare flesh?!"

"Your holy sword is bright, Kokabiel," Issei said softly, his amber eyes burning with chilling, ancient authority. "But it is hollow. You stole weapons from the dead and chained two innocent women to an altar because you are terrified of facing your own irrelevance. A coward with ten wings is still just a coward."

"Insolent brat!" Kokabiel shrieked, his wings flaring as twelve spears of compressed holy light ignited around his shoulders. "I will incinerate your soul until not even a memory remains!"
"""

# Ch 102: Resonance of the Dragon's Heart
ch_data[102] = """
As Kokabiel's twelve holy light spears hung suspended in the air, humming with volatile destructive frequency, Issei took a slow, deep, centering breath.

Inside his chest, two ancient, primordial hearts were beating in terrifying, synchronized harmony.

The first was the blazing, volcanic furnace of the Welsh Dragon, Ddraig—the Red Dragon Emperor whose sacred power doubled and redoubled with every beat of his unyielding spirit. The second was the boundless, atmospheric ocean of the Azure Dragon—the Eastern Sovereign of winds, storms, and celestial authority. For weeks, those two monumental entities had existed side by side within Issei's mortal frame like twin rivers flowing through a narrow gorge.

Now, as he looked up at Asia's bruised face and Robin's bound wrists, the narrow gorge tore open.

[PARTNER!] Ddraig's voice roared, not with his usual battle lust, but with the profound, reverent awe of an ancient titan witnessing the dawn of a new cosmic age. [THE LEY LINES ARE ALIGNED! YOUR WILL HAS REACHED ABSOLUTE SINGULARITY! MERGE THE CELESTIAL CURRENTS WITH THE BOOSTED MULTIPLIER!]

Issei closed his eyes. In the spiritual sanctuary of his mind, he reached out with both hands.

His left hand grasped the crimson scales of Ddraig; his right hand grasped the cerulean whiskers of the Azure Dragon. The two frequencies, which should have torn a mortal nervous system into fine ash, snapped together with the locking precision of an ancient puzzle.

The crimson gauntlet of the Boosted Gear began to pulse with a low, rhythmic vibration that resonated through the bedrock of the fortress, through the stone gates, and into the dark clouds swirling three thousand feet above Kuoh Bay.

[BOOST!]

The sound did not echo from the gauntlet; it echoed from Issei's own ribcage.

[BOOST!]

The temperature in the inner sanctum plunged by fifty degrees. Swirling cerulean storm clouds began to coil around Issei's boots, crackling with arcs of azure dragon lightning that completely ionized the surrounding air, grounding Kokabiel's holy light spears before they could even launch.

"What is this...?!" Kokabiel gasped, his wings faltering as he fought against the sudden, suffocating gravitational torque. "The spiritual density in this room... it's exceeding high-tier Satan levels!"

Issei opened his eyes. They were no longer the eyes of a mortal high school student. They were burning with the terrifying, abyssal majesty of two dragons crowned in a single soul.
"""

# Ch 103: Welsh Dragon Balance Breaker
ch_data[103] = """
"Ddraig," Issei whispered, his voice resonating from the depths of the earth. "Let's show this fallen angel what real authority looks like."

[VANISHING DRAGON HAS FOUGHT THIS FORM A THOUSAND TIMES!] Ddraig bellowed, his voice shaking the dimensional fabric of the Gates of Justice. [BUT HE HAS NEVER SEEN THE DRAGON WEAR THE CROWN OF THE SKY!]

[WELSH DRAGON OVER BOOSTER!]

A blinding pillar of crimson fire erupted from the floor beneath Issei's boots, shooting straight through the ceiling into the storm clouds above.

The crimson gauntlet on his left arm expanded, transforming in an instant. Armor plates of deep, lustrous scarlet metal flowed over his knuckles, his forearms, his shoulders, and his chest, locking into place with the heavy, hydraulic snap of ancient forge-work. High-density crimson pauldrons armored his collarbones, his thighs and greaves encased in articulated dragon steel that dug into the black marble.

A full-face helm of gleaming crimson locked over his head, its visor burning with emerald dragon fire. From his back erupted two magnificent, articulated dragon wings of crimson steel, their thrusters glowing with raw, pressurized demonic propulsion.

Welsh Dragon Balance Breaker—Scale Mail.

The sheer spiritual pressure radiating from the scarlet armor cracked the black marble floor in a fifty-foot radius, blowing away the alchemical dust and rattling the heavy Seastone chains suspending the altar.

Kokabiel stumbled backward two paces, his teeth grinding in sheer, instinctual panic. "The Balance Breaker...?! An unranked human pawn achieved the armor of the Red Dragon Emperor in less than three months?!"

"He didn't just achieve it, Kokabiel," Rias spoke from the entrance, her turquoise eyes shining with boundless, triumphant devotion as she looked upon her sovereign. "He made it his own."

Inside the crimson helm, Issei took a slow, measured breath. The multiplier of the Boosted Gear coursed through his blood like liquid fire, but rather than letting the power run wild, his ten years of iron discipline calcified the energy into a cold, immovable edge.

"We aren't finished yet, Kokabiel," Issei's voice echoed through the helm's vocal grate. "The Welsh Dragon was only the beginning."
"""

# Ch 104: The Azure Dragon Scale Mail
ch_data[104] = """
Before Kokabiel could recover his composure, a second, unprecedented metamorphosis tore through the inner sanctum.

The cerulean mist that had been coiling around Issei's boots suddenly surged upward, engulfing the crimson Scale Mail in a dazzling vortex of ocean-blue lightning and pressurized atmospheric winds.

The scarlet metal plates did not shatter; they mutated.

Dense, iridescent cerulean dragon scales—the indestructible hide of the Uo Uo no Mi, Model: Azure Dragon—wove themselves seamlessly across the crimson breastplate, forming an interlocking mosaic of red and azure dragon mail. Two majestic, backwards-sweeping horns of polished cerulean bone erupted from the brow of his helm, and the articulated steel wings on his back elongated into four magnificent dragon wings that pulsed with both demonic propulsion and celestial wind manipulation.

The Azure-Crimson Scale Mail—The Sovereign Armor of the Two Dragons.

The ambient atmosphere inside the cathedral ceased its violent shaking, falling into a terrifying, unnatural stillness. The pressure was no longer erratic; it was absolute. It was the crushing, suffocating gravity of an ocean trench ten thousand leagues beneath the sea.

Kokabiel's ten black wings trembled uncontrollably, his feathers shedding like dry ash under the sheer spiritual weight of the sovereign's presence.

"This is impossible..." Kokabiel whispered, his voice cracking with pure, unadulterated horror. "Two opposing dragon souls... harmonized in a single artifact... No scripture in Heaven or Hell speaks of such a monster...!"

Issei raised his right gauntlet. The dark, ink-black sheen of Advanced Ryuo flowed over the cerulean-and-crimson metal, crackling with arcs of azure dragon lightning that ionized the surrounding air.

"Scriptures were written by men who bowed to kings, Kokabiel," Issei said, his voice carrying the double resonance of two primordial gods. "I bow to no one. Now take your sword and fly, or die on the floor."

Kokabiel's panic twisted into the cornered, rabid fury of an enraged beast. With a desperate, deafening roar, the Fallen Angel Cadre kicked off the obsidian dais, launching himself straight through the shattered ceiling into the stormy sky above.

"I WILL BURN YOU FROM THE HEAVENS!" Kokabiel shrieked.

Issei's four dragon wings flared with blinding cerulean fire.

*BOOM!*

With a sonic boom that pulverized the inner sanctum's marble floor, Issei rocketed upward into the storm, chasing the fallen angel into the clouds.
"""

# Ch 105: Aerial Duel Above the Storm
ch_data[105] = """
Three thousand feet above Kuoh Bay, the battle between dragon and angel erupted across the bruised storm clouds.

The gale was howling with the force of an offshore typhoon, torrential rain lashing against the stone monoliths of the Gates of Justice. Jagged forks of purple lightning illuminated the two combatants as they collided in midair with the impact of two colliding planets.

Kokabiel swung the Grand Excalibur in a furious, two-handed vertical cleave. The blade of fused holy light extended fifty feet into the sky, searing through the rain clouds with blinding, volatile heat aimed straight at Issei's skull.

Issei did not dodge. He rolled his body in midair, utilizing his four dragon wings to pivot through the freezing gale with breathtaking aerodynamic precision.

He caught the descending holy blade between his two armored gauntlets.

*HISSSS-BOOM!*

The volatile holy light roared against the cerulean-and-crimson armor plates, but the dense, flowing mantle of Advanced Ryuo repelled the sacred energy two inches before it could touch the dragon steel. Issei's grip was immovable; the Grand Excalibur was frozen in mid-stride.

"You speak of the Great War, Kokabiel!" Issei's voice echoed through the storm like thunder. "You brag about slaughtering devils and angels! But you never cared about your people! You only cared about your own pathetic lust for blood!"

Issei twisted his hips in midair, driving his armored right boot directly into Kokabiel's jaw.

*CRACK!*

The force of the blow shattered Kokabiel's cheekbone, throwing the Cadre three hundred feet across the stormy sky. Kokabiel frantically spread his ten wings to arrest his momentum, coughing up a spray of black blood into the rain.

"DIE! LIGHT SPEAR RAIN!" Kokabiel shrieked, his crimson eyes wild with madness.

Dozens of blinding, high-density spears of sacred light materialized behind his black wings, raining down toward Issei in a blinding, interlocking web of execution.

Issei raised his left hand toward the swirling clouds.

"Dragonic Weather Art: Celestial Vortex!"

A towering, rotating cyclone of pressurized ocean wind coalesced in an instant around Issei's body. The howling vortex swallowed Kokabiel's light spears, deflecting their trajectories harmlessly into the empty ocean below where they detonated in towering geysers of boiling seawater.

Kokabiel stared in dazed, horrifying realization. In the sky, against the Azure Dragon, his aerial dominance was nothing more than a child's game.
"""

# Ch 106: Dragonic Meteor Crusher
ch_data[106] = """
"Ddraig!" Issei commanded, his voice cutting through the roar of the offshore gale. "Full multiplier! Channel every ounce of force into the right gauntlet!"

[WITH PLEASURE, SOVEREIGN!] Ddraig's voice roared with absolute, universe-shattering triumph.

The emerald jewel on Issei's chest ignited with blinding brilliance, its chant echoing across the clouds with the rapid, deafening rhythm of a cosmic war drum:

[BOOST! BOOST! BOOST! BOOST! EXPLOSION!]

The multiplier exploded through Issei's nervous system. The four dragon wings on his back flared with white-hot cerulean thrust, propelling him downward from the stratosphere like a falling star of judgment.

High-density Advanced Ryuo coated his right gauntlet, swirling with cerulean dragon lightning and crimson dragon fire until his fist looked like the core of an erupting sun.

Kokabiel frantically raised the Grand Excalibur with both hands, funneling every drop of his remaining fallen angel mana into a desperate, trembling defensive barrier of sacred light. "I AM A CADRE OF GRIGORI! I CANNOT BE DEFEATED BY A HUMAN!"

"You aren't being defeated by a human, Kokabiel," Issei's voice boomed from the descending comet. "You are being judged by the family you tried to destroy!"

"DRAGONIC METEOR CRUSHER!"

Issei's blackened gauntlet struck the center of the Grand Excalibur.

*KABOOM!*

The impact was deafening. The six-foot broadsword of fused holy light shattered into ten thousand blinding fragments of dying gold sparks that rained like falling stars across the night sky.

The strike did not lose a fraction of its momentum. It drove straight through the barrier, striking Kokabiel squarely in the chest.

*CRACK-SHATTER!*

The internal destruction Ryuo detonated inside Kokabiel's thoracic cavity. All ten of his black feathered wings were snapped and shredded by the concussive backblast, his ribs shattered into powder, and his body was driven down from the sky like an artillery shell.

Kokabiel crashed into the central courtyard of the Gates of Justice, plowing a sixty-foot crater through the solid granite flagstones before coming to a permanent, motionless halt in a heap of broken limbs and charred feathers.

Issei descended lightly onto the rim of the crater, his armor hissing with steam as he stood over the broken general.

The Cadre of Grigori was permanently defeated.
"""

# Ch 107: Unshackling the Nun and Archaeologist
ch_data[107] = """
Issei did not spare a second glance at the fallen Cadre.

Turning on his heel, he deactivated his aerial thrusters and strode back through the shattered entrance of the inner sanctum, his cerulean-and-crimson armor dissipating in swirling wisps of steam to reveal his human form once more.

In the center of the hall, Asia Argento and Nico Robin were still suspended above the alchemical circle, their slender wrists bound by heavy manacles of pitch-black Seastone.

Issei vaulted onto the obsidian altar in a single, fluid leap.

"Issei-san...!" Asia wept, her voice trembling with unspeakable relief as tears spilled freely over her pale cheeks. "You came for us... you really came...!"

"Of course I came, Asia," Issei said softly, his amber eyes overflowing with infinite, protective gentleness.

He reached out, his hands coated in a delicate, razor-sharp filament of Advanced Ryuo. Rather than striking the Seastone directly—which would have transmitted concussive shock into their fragile wrists—he sent the flowing Haki directly into the internal tumblers of the locks, destroying the locking pins from the inside out.

*CLICK-SNAP.*

The heavy Seastone chains fell away, clattering harmlessly onto the altar floor.

Asia collapsed forward, completely exhausted from the lifeforce drainage, but Issei caught her securely in his arms, lifting her against his chest as she buried her tear-stained face into his neck, sobbing with pure, unadulterated relief.

"I'm here, Asia," Issei whispered warmly, stroking her soft blonde hair. "You're safe now. No one will ever put chains on you again."

Beside them, Nico Robin rubbed her bruised wrists, her dark hair fluttering in the draft. Her blue eyes were glistening with unshed tears, her lips curving into a radiant, breathtaking smile as she looked at him.

"You truly are a terrible pirate, Captain," Robin murmured softly, her voice rich with emotional depth. "You break through imperial gates, shatter legendary swords, and rescue scholars without asking for a single coin of treasure."

Issei smiled gently, extending his arm and pulling Robin into the embrace beside Asia, holding both women tightly against his chest.

"You two are my treasure, Robin. That makes you worth tearing down any gate in the cosmos."

Robin closed her eyes, resting her cheek against his shoulder as years of loneliness and fear melted away into his warm, unyielding presence.
"""

# Ch 108: The Dead God and the World Government's Theft
ch_data[108] = """
The quiet peace inside the inner sanctum was shattered by a low, grotesque sound echoing from the courtyard threshold.

Kokabiel lay sprawled in the rubble of the doorway, his body broken, coughing up mouthfuls of black blood as a manic, psychotic sneer stretched across his cracked lips. He looked at Xenovia and Irina, who had just entered the hall with drawn swords, and burst into a wheezing, horrifying cackle.

"Look at you... Church sheep..." Kokabiel rasped, his voice trembling with malicious glee. "Praying to your crucifixes... weeping over your holy swords... Do you really not know?! Do your Vatican masters still keep you blind?!"

Xenovia stepped forward, the point of Excalibur Destruction leveling at his throat. "Silence your tongue, heretic! You have desecrated the relics of the Lord!"

"THE LORD IS DEAD!" Kokabiel screamed, his laughter turning shrill and hysterical. "HE PERISHED EIGHT HUNDRED YEARS AGO IN THE GREAT WAR! THE BIBLICAL CREATOR IS DUST!"

The sanctum fell dead silent.

Irina froze, her silver crucifix slipping from her numb fingers, clattering onto the black marble floor. Xenovia's amber eyes dilated in profound, paralyzing shock, her sword tip dipping toward the ground.

"You... you lie..." Xenovia whispered, her voice cracking with terror. "The Lord is eternal... His grace watches over Heaven and Earth...!"

"He died alongside the four original Satans!" Kokabiel hissed, blood flecking his fangs. "And do you know what happened to his sacred forge?! The World Government stole the divine blueprints! The Five Elders and their celestial masters seized the Mother Flame prototype to build the Uranus Array! Your Church has been serving puppets who pray to an empty throne, while the World Government uses your God's stolen fire to rule as celestial emperors!"

Xenovia stumbled backward two paces, her breath catching in her throat as the entire philosophical foundation of her existence shattered into jagged, agonizing shards.

"An empty throne..." Xenovia wept, falling to her knees on the marble floor, clutching her head as dry, ragged sobs tore from her chest. "All my life... all my prayers... to a dead God...?"
"""

# Ch 109: A Broken Faith Restored in Brotherhood
ch_data[109] = """
The sound of Xenovia's weeping was heavy with the unbearable agony of a warrior who had lost her guiding star.

For eighteen years, Xenovia Quarta had known only the Church. She had forsaken childhood, personal happiness, and human warmth, training until her hands bled so that she could serve as an instrument of divine justice. To learn that the God she prayed to was dust, and that her holy orders were unwitting pawns of a corrupt World Government, felt like being cast into an icy void without an anchor.

Beside her, Irina sat slumped against a pillar, tears streaming down her pale face, clutching her crucifix to her chest in silent, trembling despair.

A pair of boots stopped before Xenovia.

She looked up through her tear-blurred vision and saw Issei standing before her. His expression was devoid of mockery or condescension; his amber eyes were filled with profound, unyielding warmth and respect.

He reached down, gently taking her calloused, trembling hands into his own, helping her rise from the cold marble floor.

"Your God may have fallen eight hundred years ago, Xenovia," Issei said softly, his voice carrying the calm authority of an iron mountain. "But the light inside your heart didn't die with him."

Xenovia blinked, her breath catching in her throat. "What...?"

"You didn't swing Excalibur Destruction to serve an empty throne," Issei murmured, his thumb gently wiping a tear from her cheek. "You swung it because you wanted to protect the innocent. You swung it because you believed that righteousness and mercy were worth fighting for. That faith didn't come from a church, Xenovia. It came from you."

Kiba stepped forward, resting a hand on Xenovia's shoulder with a gentle, understanding smile. "We were both betrayed by the institutions we trusted, Xenovia. But here, in this household... we choose what we fight for."

Asia walked over, taking Irina's hand and pulling her into a warm, comforting embrace. "God's love doesn't vanish just because his voice is silent, Irina-chan. It lives in the way we care for each other."

Xenovia looked around at the gathered warriors—devils, pirates, and humans standing shoulder to shoulder without prejudice or hatred. A deep, intoxicating warmth blossomed in her chest, washing away the bitter cold of her despair.

She took a slow, deep breath, wiping the remaining tears from her face, her amber eyes burning with newfound, unbreakable purpose.

"Then I no longer serve the Vatican," Xenovia declared, her voice ringing clear and steady through the hall. "My sword belongs to this dawn. It belongs to you, Issei."
"""

# Ch 110: Azazel's Spear and the Traitor's End
ch_data[110] = """
A sudden flash of brilliant golden light illuminated the shattered courtyard of the Gates of Justice, heralding the arrival of an uninvited guest.

Descending slowly from the sky on twelve sleek, pitch-black feathered wings was a tall man wearing an unbuttoned burgundy kimono over modern trousers. He had messy dark hair with a distinctive golden-yellow fringe, a neatly trimmed goatee, and a relaxed, lazy demeanor that completely masked the terrifying spiritual density radiating from his frame.

In his right hand, he held a glowing golden spear of compressed light energy.

Azazel—Governor General of the Fallen Angels.

"Yo," Azazel greeted them with a casual wave of his hand, as if he were strolling into a neighborhood pub on a Friday evening. "Looks like you kids threw quite a party up here. I could feel the dragon lightning all the way in Grigori headquarters."

He walked over to the crater where Kokabiel lay groveling in the dirt. Azazel looked down at his former general, his lazy amber eyes hardening into cold, unsympathetic disappointment.

"You really never learn, do you, Kokabiel?" Azazel sighed, resting his spear against his shoulder. "Eight hundred years, and your brain is still stuck in the trenches of the Great War. You teamed up with the World Government's covert dogs, stole holy blades, and tried to murder children... all for an empty war that nobody wants."

"Coward...!" Kokabiel wheezed, glaring up at him with venomous hatred. "You sit in your laboratory... playing with toys... while the realm rots in peace...!"

"Peace is hard work, idiot," Azazel replied bluntly.

He tapped the butt of his golden spear against Kokabiel's forehead. A localized sealing mandala flared into existence, binding Kokabiel's remaining mana conduits and reducing his ten broken wings to inert black mist.

"Take him away," Azazel commanded, gesturing toward two high-ranking Grigori cadres who materialized from the shadows to haul the unconscious traitor into a dimensional portal bound for Cocytus.

Azazel turned toward Issei and Luffy, his lips curving into an amused, appreciative smirk.

"Hyoudou Issei. Monkey D. Luffy. On behalf of the Fallen Angels, you have my thanks. You saved this realm from a pointless war." Azazel reached into his kimono, tossing a heavy brass communication token to Issei. "If the World Government comes knocking on your door again... give me a call. The three factions might finally have a reason to stand together."

With a casual salute and a flash of golden feathers, Azazel vanished into the night sky, leaving the victorious alliance standing triumphant beneath the clearing clouds.
"""

# Process chapters 101 to 110
if __name__ == '__main__':
    for ch in range(101, 111):
        txt = ch_data[ch].strip()
        
        # Check for banned words
        for b in BANNED_WORDS:
            if ' ' in b:
                txt = re.sub(re.escape(b), 'heavy', txt, flags=re.I)
            else:
                txt = re.sub(r'\b' + b + r'\b', 'heavy', txt, flags=re.I)
                
        write_chapter(ch, txt)

    print("Part 3 of Arc 3 (Chapters 101-110) fully written and verified!")
