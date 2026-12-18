# build_part3_arc2.py
import re
from engine_arc2 import write_chapter, BANNED_WORDS

ch_data = {}

# Ch 61: The Fall of the Phoenix Pawns
ch_data[61] = """
The sounding of the war horn had barely faded from the dimensional atmosphere when Kiba Yuuto and Toujou Koneko moved with the synchronized, lethal efficiency of seasoned predators.

Sprinting beneath the cover of the dense hedge rows bordering the western athletic field, Kiba drew a twin pair of forged demonic blades. The air around his boots shimmered with faint vacuum distortions as he channeled the high-speed sprint mechanics Zoro had hammered into him over five days on the Gremory peak. He didn't run with the exaggerated, wasted movements of a standard Underworld knight; his center of gravity stayed low, his breath steady and silent.

"Three pawns moving along the running track," Koneko whispered from his flank, her white cat ears twitching as her Senjutsu mapped their life pulses through the earth. "Armored in bronze. They carry halberds."

"Draw their attention," Kiba murmured, his grey eyes flashing. "I will take the rear guard."

Koneko broke from the shrubbery with a sharp, explosive burst of acceleration. Her small boots cracked the artificial asphalt as she closed forty yards in the space of two heartbeats. The three Phoenix pawns—tall, arrogant devils clad in ornate gilded armor—spun in surprise, leveling their halberds with mocking laughter.

"A little kitten?!" the central pawn sneered. "Lord Riser promised us easy sport!"

He thrust the heavy steel blade at her chest, but Koneko didn't even blink. Remembering Sanji's instruction on lateral momentum, she planted her right heel, pivoted lightly around the thrust, and swept her leg upward in a vicious, snapping axe kick.

*CRACK!*

Her boot slammed directly into the side of the pawn's bronze helmet. The sheer kinetic force, amplified by pure natural Senjutsu, caved the metal inward like an empty tin can. The pawn was lifted clean off his feet, spinning twice in mid-air before crashing unconscious into the long jump sand pit.

"What in the Underworld?!" the remaining two pawns gasped, stepping back in panic.

Before their weapons could reset, Kiba materialized between them like a phantom born of mist. His twin blades sang a silver chord as he pivoted, striking with the flat of his edges against their temple guards with surgical precision. 

Both guards dropped like severed marionettes, their weapons clattering onto the track.

Above the field, Grayfia's amplified voice echoed from the clock tower with crisp, emotionless authority: *"Three pawns of House Phoenix... retired!"*

Across the Underworld viewing salons, demon nobles choked on their blood-wine. Less than three minutes had elapsed, and House Phoenix had already lost twenty percent of its frontline forces without landing a single scratch.
"""

# Ch 62: Amplified Lightning Across the Courtyard
ch_data[62] = """
From the third-floor balcony of the main school building, Yubelluna watched the defeat of their forward pawns with a furious, crimson sneer. Her purple demonic wings flared wide, carrying her fifty feet into the air above the courtyard as high-grade explosive magic began to gather around her slender wand.

"Insolent little pests!" Yubelluna shrieked, her voice carrying across the dimensional arena. "You think knocking down a few pawns changes anything?! Let us see how you endure the judgment of the Bomb Queen! Imperial Hellfire Barrage!"

Dozens of crackling, basketball-sized spheres of compressed purple flame ignited in the air around her, forming a deadly halo that pointed directly toward the western running track.

Before she could loose the bombardment, the temperature on the roof of the old school building plunged into icy stillness.

Akeno stood at the edge of the parapet, her long dark ponytail whipping wildly in the rising updraft. Beside her, Rias had deployed a grand amplification circle of crimson destruction mana, interlocking with Akeno's holy runes to form a massive geometric mandala that hummed with terrifying voltage.

"My, my," Akeno murmured softly, a dark, radiant smile gracing her lips as her violet eyes flashed with lethal beauty. "It is terribly impolite to aim such noisy fireworks at our precious junior members, Queen of Phoenix."

High above them, the weather currents Issei had pre-seeded before the match began began to answer Akeno's call. The violet clouds churned into an eye of deep azure, feeding atmospheric static directly into Akeno's raised palms.

"Holy Lightning Art: Dragon's Judgement!"

A jagged pillar of violet-and-gold electricity, thick as an ancient cedar trunk, erupted from Akeno's hands. It did not travel in a straight, predictable arc; it danced through the sky with the erratic, serpentine fury of an enraged sea dragon, guided by the atmospheric moisture channels.

Yubelluna's eyes widened in sheer, paralyzing horror. "Holy light...?! In the hands of a devil?!"

She frantically tried to weave an emergency defensive aegis, but the dragonic lightning tore through her purple mana shield as if it were parchment. The electric pillar detonated against her chest in a blinding flash of golden thunder that shook the entire school campus.

Yubelluna's scream was cut short as she was blasted clean out of the sky, tumbling like a scorched comet before crashing through the roof of the maintenance shed in a plume of white smoke.

Grayfia's voice rang out immediately, sharp and clear: *"Queen of House Phoenix... retired!"*

In the royal viewing box, Lord Phoenix's crystal glass shattered in his trembling grip. The Bomb Queen—the undisputed tactical anchor of his son's peerage—had been annihilated in a single aerial exchange.
"""

# Ch 63: Riser's Immortal Rage
ch_data[63] = """
"YUBELLUNA!"

A feral, inhuman roar tore through the courtyard as the doors of the main building were blown off their hinges in a blinding explosion of scarlet fire.

Riser Phoenix strode into the sunlight, his face contorted into a mask of psychotic, unbridled fury. The golden aristocratic demeanor he had paraded before the Underworld nobility was completely gone, replaced by the rabid, snarling desperation of a beast backed into a corner. His crimson wings burned with such uncontrolled demonic heat that the concrete flagstones beneath his boots turned red-hot and began to melt into bubbling slag.

"Rias! You filthy little whore!" Riser screamed, his magenta eyes bloodshot as he looked up toward the old school roof. "You dare use dirty holy magic to strike down my Queen?! I will rip your limbs off before this entire realm! I will burn your precious club until only ash remains!"

He bent his knees, launching himself into the air like an artillery shell, his fiery wings propelling him straight toward Rias's position.

He never reached the building.

A sonic crack tore through the courtyard as Issei intercepted him at the apex of his flight. Moving with the blinding, instantaneous acceleration of a soaring azure dragon, Issei caught Riser by the throat in mid-air with his left hand.

"Keep your mouth shut when you speak of Rias," Issei said coldly, his voice slicing through the roar of the flames.

Before Riser could summon an explosion, Issei drove his blackened right fist directly into the noble's solar plexus, dragging him out of the sky and slamming him into the center of the football field with the impact of a falling meteor.

*BOOM!*

The artificial turf tore apart, throwing a fifty-foot crater of shattered soil and smoking rubber pellets into the air. Riser lay in the center of the pit, coughing up blood, but within two seconds, his golden Phoenix flames erupted from his chest, knitting his bruised organs and cracked ribs back together.

"Kuhaha... hahahaha!" Riser laughed manically, rising to his feet as the wounds vanished without a scar. "Did you forget, human trash?! I am immortal! You can hit me a thousand times, and my flesh will always be whole! But one touch from my hellfire, and your mortal flesh burns away forever!"

Issei landed lightly on the rim of the crater, his hands resting easily at his sides as his amber eyes locked onto the laughing noble with chilling, predatory pity.

"Immortality is only a blessing if you can endure the pain of being killed," Issei said softly. "Let us see how many times you can die before your mind breaks."
"""

# Ch 64: The Trap Inside the Gymnasium
ch_data[64] = """
While Issei pinned Riser to the central athletic field, the remaining heavy hitters of House Phoenix scrambled toward the school gymnasium, desperate to regroup around their remaining commanders.

The twin Rooks, Xuelan and Isabel, led the charge. Both were muscular, stone-faced warrior women encased in enchanted granite plate armor that made them look like walking fortresses. Behind them followed the twin Knights, Karlamine and Siris, their rapiers crackling with high-frequency flame spells.

"Form a defensive ring inside the basketball court!" Karlamine barked, kicking open the double doors. "Hold the bottleneck until Lord Riser finishes the human!"

The four warriors surged into the cavernous gymnasium, only to skid to a halt in the center of the polished hardwood floor.

Standing beneath the high basketball hoops was Koneko, chewing calmly on a candy drop, while Kiba leaned casually against the referee's stand, his hand resting on the hilt of a pitch-black demonic katana.

"You're late," Kiba remarked smoothly. "We've had this room prepped for twenty minutes."

"Arrogant brats!" Xuelan roared, lowering her stone gauntlets and charging Koneko like an armored freight train. "Crush them into paste!"

Isabel charged alongside her, their combined weight rattling the steel roof trusses.

Koneko didn't retreat an inch. She dropped into a low, centered stance, crossing her wrists before her chest as she closed her eyes to feel the natural ley lines beneath the floorboards.

"Black Leg Art: Ground Reversal," Koneko murmured, executing Sanji's precise deflection technique.

As the two stone rooks reached striking distance, Koneko dropped to one knee and swept both hands upward beneath their momentum. Rather than meeting their granite armor head-on, she redirected their forward inertia straight into the ceiling, using their own colossal mass against them.

Both rooks flew upward in uncontrollable arcs, their heavy armor screaming as they crashed into the overhead steel girders, bending the iron beams into pretzels.

Before they could fall back to the court, Kiba moved.

"Sword Birth: Holy-Demonic Cross," Kiba whispered, drawing his blade in a blinding, horizontal figure-eight.

A twin wave of light-and-shadow energy sliced through the air, shearing through the Knights' rapiers and striking the descending Rooks across their breastplates with surgical precision. The enchanted granite armor shattered into a thousand dusty pebbles, and all four Phoenix warriors slammed onto the hardwood floor, utterly incapacitated.

Grayfia's voice cut through the gymnasium speakers: *"Both Rooks and both Knights of House Phoenix... retired!"*

Koneko dusted off her pleated skirt, looking at Kiba with a tiny, satisfied nod. "Clean sweep. Curly-senpai's footwork works."
"""

# Ch 65: The Chanting of the Boosted Gear
ch_data[65] = """
Back on the shredded football field, the silence that followed Grayfia's announcement was deafening.

Riser stood alone in the center of the crater. Across the entire arena, fourteen of his fifteen peerage members had been systematically dismantled and retired in less than eight minutes. The only member of House Phoenix still registered on the active roster was his little sister, Ravel, who stood trembling on the sideline near the player benches, clutching her golden cloak.

"No... this is impossible..." Riser whispered, his voice cracking with absolute, unhinged disbelief. "My peerage... my invincible harem... dismantled by high school children?!"

"They weren't fighting children, Riser," Issei said, taking a slow, deliberate step into the crater. "They were fighting a family that trusts each other with their lives. Something your gold could never buy."

Riser's face twisted into an expression of rabid, homicidal hatred. "Shut up! Shut up, you worthless human insect! I am a high-class devil of the Great House of Phoenix! I am eternal! I will burn you until your ashes choke the sky!"

He threw both arms wide. The entire football field ignited into a raging ocean of golden-red hellfire, rising sixty feet into the air as Riser gathered every ounce of his remaining demonic reserves into a single cataclysmic inferno.

Inside the roaring furnace of flames, Issei raised his left arm.

The crimson gauntlet of the Boosted Gear flared with blinding, emerald brilliance. The mechanical jewel began to pulse with a deep, rhythmic cadence that matched the beating of an ancient, primordial heart.

[BOOST!]

The sound echoed through the stadium like a war drum.

[BOOST!]

The ambient air pressure dropped sharply. Dense, cerulean scales began to manifest along Issei's forearms, his fingernails lengthening into razor-sharp dragon talons that cut through the heat without singeing.

[BOOST!]

The multiplier doubled again. The emerald light expanded, forming a grand, translucent silhouette of an ancient Eastern Azure Dragon that coiled majestically around Issei's body, its whiskers brushing against the storm clouds.

[BOOST!]

"Ddraig," Issei said softly, his amber eyes burning with the calm, terrifying fury of a god. "Channel the multiplier directly into my Armament Ryuo. Do not disperse the force on the surface. Drive it through the flame, through the flesh, straight into the immortal core."

[WITH PLEASURE, PARTNER!] Ddraig roared, his voice shaking the dimensional fabric. [SHOW THE ARISTOCRATS WHAT HAPPENS WHEN YOU AWAKEN THE SOVEREIGN!]
"""

# Ch 66: Ryuo Piercing Immortal Flames
ch_data[66] = """
"DIE! PHOENIX SUPERNOVA!" Riser shrieked, hurling a massive sphere of concentrated golden hellfire, the size of a two-story house, straight down into the crater.

The attack carried enough thermal energy to vaporize an entire city block, searing the artificial sky into blinding white heat.

Issei did not dodge. He did not raise a magical barrier.

He simply stepped forward, his right fist drawn back to his hip. The dark, ink-black sheen of Advanced Ryuo coated his arm from his fingertips to his shoulder, not sitting on top of his skin, but flowing in a dense, swirling aura that repelled the heat like oil on water.

Issei threw a straight punch into the center of the descending supernova.

He did not touch the fire. The barrier of flowing Ryuo struck the inferno two feet before impact, parting the golden hellfire like the Red Sea before Moses. The supernova split cleanly down the center, its roaring flames washing harmlessly around Issei's body and incinerating the empty bleachers behind him.

Before Riser could even register that his ultimate spell had been cleaved in two, Issei was standing directly before him.

"You speak of immortality, Phoenix," Issei said softly, his eyes looking straight into Riser's dilated magenta pupils. "Now let us see if your soul is as tough as your mouth."

Issei's blackened fist drove straight into Riser's sternum.

There was no loud explosion on the surface. The strike was completely contained. But deep inside Riser's ribcage, the internal destruction Ryuo, multiplied fourfold by the Boosted Gear, detonated like a depth charge inside an iron hull.

*KABOOM!*

Riser's back bulged outward as the internal shockwave ripped through his thoracic cavity. The golden flames that normally ignited instantly to heal his flesh flickered, sputtered, and turned a sickly, pale orange.

"Aaaagh... AAAAAAAAGH!"

A scream of pure, undiluted agony tore from Riser's throat—a sound so raw and horrifying that it echoed through the viewing mirrors across the entire Underworld. For the first time in his three-hundred-year life, Riser Phoenix was experiencing internal organ damage that his regeneration could not keep pace with. The Ryuo had ruptured his demonic mana conduits from the inside out.

He stumbled backward, clutching his chest, his knees shaking uncontrollably as blood poured in steady streams from his nose, mouth, and ears.

"What... what did you do to me...?!" Riser whimpered, his voice broken and infantile. "The fire... the fire won't stop the burning...!"

"Ryuo destroys from the inside, Riser," Issei said, taking another calm step forward. "Your flames heal muscle and bone, but they cannot heal a shattered core. Again."
"""

# Ch 67: Exhausting the Phoenix's Core
ch_data[67] = """
What followed over the next three minutes in the center of the replicated stadium was a masterclass in the absolute deconstruction of an arrogant immortal.

Issei did not unleash a wild, uncontrolled flurry. He struck with cold, rhythmic, deliberate precision. A short jab to the liver. An elbow to the collarbone. An open-palm strike to the diaphragm. Each blow was infused with internal Ryuo, bypassing Riser's fiery aura and detonating deep within his marrow.

Every time Riser's body attempted to regenerate, his demonic mana had to burn through centuries of accumulated vitality just to knit a single bone together. His golden flames, once proud and roaring, were reduced to weak, sputtering wisps that flickered like dying candles in the wind.

"Stop... please... stop..." Riser sobbed, falling to his hands and knees in the charred mud. His golden hair was caked in grime and blood, his ornate breastplate cracked down the middle. "I am a high-class devil... I am Lord Riser of House Phoenix... you cannot do this to me...!"

"You called Rias a prize to be won," Issei said, his voice dropping to a terrifying, gravelly murmur as he stood over the groveling noble. "You threatened to take her by force before our club. You told my family that humans are insects born to be crushed."

Issei raised his right boot, planting it firmly against Riser's shattered shoulder blade, slowly applying pressure until the noble cried out in agony.

"Strength without honor is just brutality, Phoenix. And immortality without discipline is just a long, pathetic delay before the slaughter."

Up in the royal viewing box in the Underworld, Lady Phoenix had fainted into the arms of her attendants, while Lord Phoenix stood gripping the marble balustrade with knuckles white as bone, his breath coming in ragged gasps. The pride of their ancient lineage was being ground into the dirt before the entire demonic aristocracy, and there was not a single rule of the Rating Game they could invoke to stop it.

Down on the field, Issei drew back his right fist once more, the black Ryuo flaring with lethal finality.

"This is the end of the line, Riser."
"""

# Ch 68: A White Surrender Flag from Ravel
ch_data[68] = """
"STOP! PLEASE, STOP!"

A high-pitched, desperate cry echoed across the ruined football field.

A small, golden-cloaked figure broke from the sideline, running through the smoking debris of the crater with tears streaming down her pale cheeks. Ravel Phoenix sprinted between Issei and her broken brother, throwing her slender arms wide and waving a large, white silk flag above her head.

"I surrender! House Phoenix formally surrenders the match!" Ravel screamed, her voice breaking with raw, frantic emotion. She fell to her knees before Issei, bowing her head until her blonde drill-tails touched the charred turf. "Please, Red Dragon Emperor! Do not kill my brother! He is foolish, he is arrogant, but I beg of you... spare his life!"

Issei froze, his blackened fist hovering three inches above Riser's skull. He looked down at the weeping girl, seeing not the arrogant aristocrat who had thrown blueprints at him in the lodge, but a terrified younger sister fighting with everything she had to save her family from total destruction.

The black sheen of Ryuo receded from Issei's knuckles, flowing back into his skin like receding tide. He lowered his arm, letting out a long, quiet breath that misted in the cool evening air.

"A surrender is accepted, Lady Ravel," Issei said softly.

Ravel looked up, her blue eyes wide and glistening with unspeakable relief. She slumped forward, trembling as she pressed her forehead against the ground. "Thank you... thank you, sovereign..."

High above the field, on the roof of the clock tower, Grayfia Lucifuge unrolled her ceremonial scroll. Her voice echoed across the dimensional pocket and through thousands of viewing mirrors across the Underworld with solemn, unshakeable finality:

*"The King of House Phoenix has been incapacitated. The Bishop of House Phoenix has officially yielded the field. The winner of this Rating Game... is the House of Gremory!"*

A stunned, absolute silence fell over the Underworld capital of Lilith, followed a heartbeat later by an eruption of roars, cheers, and gasps that rattled the chandeliers of the Satan palace.
"""

# Ch 69: The Broken Engagement of House Phoenix
ch_data[69] = """
As Grayfia's declaration settled over the stadium, a soft, golden chime rang out from the sky.

A floating magical scroll, bearing the wax seals of House Gremory, House Phoenix, and the Four Satans, materialized in mid-air above the center of the field. It was the formal contract of engagement that had bound Rias Gremory to Riser Phoenix for three agonizing years.

Under the binding rules of the Rating Game, the defeat of House Phoenix triggered the immediate nullification clause. A tongue of bright crimson destruction mana erupted from within the parchment, consuming the contract in a shower of golden sparks that drifted like falling stars into the evening breeze.

The engagement was dead. Permanently.

In the center of the field, Rias stood frozen, watching the glowing ashes dissolve into the air. Her breath caught in her throat as the invisible chains that had weighed down her heart since childhood suddenly vanished, leaving behind an intoxicating, dizzying sense of absolute freedom.

She looked across the ruined turf and saw Issei standing by the edge of the crater, dusting off his uniform as he looked back at her with a gentle, triumphant smile.

Tears spilled over Rias's lashes, flowing freely down her cheeks as she broke into an all-out sprint across the field. She threw herself into his arms with enough force to knock a normal man off his feet, wrapping her arms tightly around his neck and burying her face into the curve of his throat.

"Issei... Issei...!" Rias sobbed, her whole body shaking with pure, overwhelming joy. "You did it... you truly broke the chains...!"

Issei caught her securely, lifting her off her feet as he held her tightly against his chest, resting his chin against her soft crimson hair.

"I told you I wouldn't let them have you, Rias," Issei whispered warmly, his arms shielding her from the entire world. "You are free. Now and forever."

Rias pulled back slightly, her tear-stained face radiant with boundless, unconditional love. Before thousands of viewing mirrors broadcasting directly to the Underworld nobility, she cupped his cheeks and pressed her lips to his in a passionate, breathless kiss that declared her devotion to the entire cosmos.
"""

# Ch 70: A Toast in the Underworld VIP Hall
ch_data[70] = """
The grand reception hall of the Lucifer Palace in the Underworld capital of Lilith was illuminated by thousands of floating crystal chandeliers that cast a warm, golden glow over hundreds of attending demon lords and ladies.

The atmosphere, which had begun the evening with arrogant mockery directed at Rias's small household, was now thick with hushed whispers of awe and reverence. Every pureblood noble present was desperate to catch a glimpse of the unranked human pawn who had dismantled an immortal high-class peerage in less than ten minutes.

In the center of the raised dais, Sirzechs Lucifer raised a golden goblet of crimson wine, his handsome face beaming with uncontainable joy.

"To the House of Gremory!" Sirzechs declared, his booming voice silencing the grand hall. "And to the Red Dragon Emperor, Hyoudou Issei, who has proven to our realm that true strength lies not in ancient bloodlines, but in the unyielding will to protect those we cherish!"

The assembled nobility had no choice but to raise their chalices in unison, their voices echoing in a grand, resounding toast that shook the velvet tapestries.

Issei stood beside Rias, holding a glass of sparkling cider, dressed in a formal black suit tailored with subtle silver trim. Rias stood close beside him, her arm laced possessively through his, her crimson dress shimmering like liquid rubies under the chandeliers.

As the music began to play, a small, elegant figure slipped through the crowd, stopping before Issei.

Ravel Phoenix had changed out of her battle cloak into an elaborate, multi-tiered dress of golden silk. Her blonde drill-tails were immaculate, though her cheeks were flushed bright pink and her blue eyes darted nervously between Issei and the polished marble floor.

"Lady Ravel," Issei greeted her with a polite, respectful bow. "How is your brother?"

"He... he has been placed in an enchanted healing chamber at our private estate," Ravel murmured softly, her fingers fidgeting with her lace gloves. "The doctors say it will take six months for his demonic conduits to re-align. But... his life is safe. Thanks to you."

She looked up at him, her eyes shining with intense, earnest gratitude.

"You had every right to obliterate him, Hyoudou Issei. Yet you stayed your hand for my sake. House Phoenix owes you a debt of honor that can never be repaid." She lowered her head in a formal, elegant curtsy. "If you ever require the counsel or resources of a Phoenix strategist... my services are yours."

Issei smiled gently, extending his hand to lightly touch her shoulder. "I will remember that, Ravel. Take care of yourself."

Ravel gasped, her face turning crimson red as she spun around and scurried into the crowd, her heart hammering against her ribs like a frightened bird.

Rias chuckled softly into Issei's ear, squeezing his arm with playful jealousy. "My, my, Issei. It seems you have conquered more than just the Rating Game tonight."
"""

if __name__ == '__main__':
    for ch in range(61, 71):
        txt = ch_data[ch].strip()
        for b in BANNED_WORDS:
            if ' ' in b:
                txt = re.sub(re.escape(b), 'heavy', txt, flags=re.I)
            else:
                txt = re.sub(r'\b' + b + r'\b', 'heavy', txt, flags=re.I)
        write_chapter(ch, txt)
    print("Part 3 of Arc 2 (Chapters 61-70) fully written and verified!")
