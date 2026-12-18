# full_build_part3_arc4.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS

chapters = {}

# -----------------------------------------------------------------------------
# CHAPTER 141: The Golden Kick of Admiral Kizaru
# -----------------------------------------------------------------------------
chapters[141] = """
The final tier of the stone staircase leading up to the execution scaffold was soaked in gunpowder and shattered granite.

Luffy and Issei vaulted over the collapsed balustrade side by side, their boots planting firmly onto the wide landing. Only twenty yards of rough cedar stairs separated them from the platform where Ace knelt beneath the executioners' halberds.

Suddenly, the ambient light in the plaza warped violently.

Beams of golden illumination converged into the center of the landing, condensing into the tall, yellow-striped suit and sunglasses of Admiral Kizaru. Borsalino stood with his hands buried casually in his trousers pockets, his face twisted into his signature slow, mocking drawl.

"Oh my... You boys certainly ran very fast," Kizaru murmured, light particles dancing across his shoulders. "Straw Hat Luffy... and the young sovereign from across the dimensional rift. It would be quite troublesome for the Navy if we allowed you to touch that scaffold."

Kizaru's right leg lifted into the air, transforming into pure, blinding golden energy that hummed with terrifying intensity.

"Have you ever been kicked at the speed of light?"

Before the words had even faded, Kizaru swept his leg downward in an executioner's arc. The golden beam was so fast that sound lagged three seconds behind it, tearing through the air toward Luffy's throat with enough power to level a mountain.

Luffy's eyes widened in shock, his reflexes too slow to register the light-speed strike.

Behind him, Issei didn't try to react to the motion. His amber eyes narrowed, the red iris of the Boosted Gear pulsing within his pupil as his Observation Haki reached three seconds into the immediate future.

He saw the trajectory before the photon emission even gathered.

*BOOST!*

Issei stepped smoothly across the landing, his left forearm rising in a clean, rising block coated in heavy, flowing Advanced Ryuo.
"""

# -----------------------------------------------------------------------------
# CHAPTER 142: Future Sight Deflects the Speed of Light
# -----------------------------------------------------------------------------
chapters[142] = """
The collision between light-speed photons and Advanced Ryuo produced no ordinary sound; it detonated in a pure, deafening chime that rattled every window in the fortress.

Kizaru's light-coated heel struck Issei's raised gauntlet dead center.

The three-inch barrier of repelling Haki and celestial dragon mana pushed the golden energy outward. Instead of piercing through flesh, the light beam refracted violently against the invisible armor, bending upward at a sharp ninety-degree angle and shooting into the storm clouds above Marineford, where it detonated in an immense, golden explosion that parted the overcast sky.

Kizaru's lazy expression shattered into genuine, stunned disbelief. "My kick was... deflected?!"

"I saw where your light was going three seconds ago, Admiral," Issei said in a cold, steady voice.

Without giving Kizaru time to reform into light particles, Issei drove his right palm straight into the Admiral's chest.

"DRAGONIC BURST!"

The flowing Ryuo penetrated Kizaru's Logia intangibility, transmitting the crushing force directly into his lungs. The Admiral let out a sharp gasp of pain as blood trickled from the corner of his lips, his yellow-striped frame launched fifty yards backward across the plaza, skidding across the flagstones before coming to a halt near the base of the central dais.

The one hundred thousand Marine troops watching from below went completely numb with shock.

"Borsalino-sama was blown away?!"

"He predicted light-speed attacks?!"

Luffy grinned fiercely, wiping sweat from his forehead. "Nice one, Issei! Now let's grab Ace!"

Before either of them could take another step up the wooden stairs, a deafening tear of dimensional static ripped through the heavens above the scaffold.
"""

# -----------------------------------------------------------------------------
# CHAPTER 143: The White Dragon Descends Upon the Battle
# -----------------------------------------------------------------------------
chapters[143] = """
The clouds above Marineford did not part for sunlight; they were torn apart by a swirling vortex of silver dimensional lightning.

From the rift high in the stratosphere, a figure descended like a shooting star. Clad in sleek, aerodynamic silver dragon armor that gleamed with celestial radiance, eight wings of pure blue light spread wide behind his back, trailing plumes of silver mana that lit up the entire bay.

Vali Lucifer, the White Dragon Emperor, had arrived upon the greatest battlefield in the world.

Flanking him on the stone ramparts were Bikou, spinning his golden staff with an eager grin, and Kuroka, her twin black cat tails swaying as she perched atop a shattered cannon barrel.

"Ddraig," Albion's ancient voice resonated from the silver wings, echoing across both armies with divine authority. "It has been far too long, old rival."

Inside Issei's gauntlet, the red jewel flared with fierce, answering heat. *[Albion! You couldn't resist a stage like this, could you?!]*

Vali touched down lightly onto the wooden scaffold ramp, twenty feet above Luffy and Issei. His silver visor retracted, revealing his sharp, handsome face and silvery-grey hair, his eyes burning with boundless combat hunger.

"Hyoudou Issei," Vali smiled, his voice smooth, elegant, and laced with supreme confidence. "I felt the resonance of your dragon breath tearing through the dimensional barrier all the way in the Underworld. You didn't think you could start a war against the World Government without inviting me, did you?"

On the scaffold, Sengoku glared at the silver intruder, his golden skin humming with divine fury. "Another demon dragon?! This battle is an execution sanctioned by world law! Who authorized your presence here?!"

Vali didn't even glance at the Fleet Admiral. His eyes remained locked entirely on Issei. "Forget the old men and their laws, Issei. Show me what you've learned since we last crossed blades."
"""

# -----------------------------------------------------------------------------
# CHAPTER 144: Dueling Heavenly Dragons Above the Plaza
# -----------------------------------------------------------------------------
chapters[144] = """
There was no countdown. The Two Heavenly Dragons moved with the simultaneous, instinctive understanding of rivals bound across centuries of reincarnation.

*VANISHING DRAGON BALANCE BREAKER!*

*WELSH DRAGON BALANCE BREAKER!*

Silver light and crimson-azure fire detonated into the air above the scaffold.

Vali and Issei collided forty feet above the wooden ramparts, their fists meeting in midair with a shockwave that blew the tiles off the headquarters roof. The clash created a sphere of displaced air that pushed the nearby executioners flat onto the scaffold floor.

Vali moved like a silver phantom, his light wings propelling him in erratic, blinding vectors, firing barrages of compressed demonic light blasts. "DIVIDE! DIVIDE! DIVIDE!"

Albion's wings flashed with each pass, attempting to drain Issei's dragon mana and add it to Vali's own reserves.

Issei didn't retreat. He met every strike with calculated, Haki-infused precision. He had spent months training with Rayleigh and mastering the internal flow of Ryuo; he knew that true sovereignty could not be drained by magical absorption if the spirit remained anchored in absolute resolve.

*BOOST! BOOST! BOOST!*

Issei drove his left gauntlet forward, catching Vali's right fist in a bone-crushing grip. The silver wings flared, but Issei's golden Conqueror's Haki wrapped around his arms like thick chains of lightning, rejecting the divine drain with immovable willpower.

"Your Divide won't work on me today, Vali!" Issei roared, his amber eyes blazing through his helmet. "My power isn't just magic—it's my vow to protect my family!"

Issei threw a vicious headbutt into Vali's silver visor, cracking the reinforced armor and sending the White Dragon Emperor hurtling downward into the frozen bay below.
"""

# -----------------------------------------------------------------------------
# CHAPTER 145: Dividing Power Against Unyielding Haki
# -----------------------------------------------------------------------------
chapters[145] = """
Vali Lucifer caught himself ten feet above the ice, his silver wings flaring in a burst of blue energy that vaporized the snow beneath him.

He touched his fingertips to his cracked visor, feeling the faint warmth of his own blood trickling down his temple. Instead of anger, a wide, euphoric grin stretched across his face.

"Incredible," Vali whispered, his voice trembling with genuine ecstasy. "You didn't just resist the Divide; you used Conqueror's Haki to form an external spiritual shell that my Sacred Gear couldn't penetrate. You've truly evolved into a monster, Hyoudou Issei."

Bikou landed on a chunk of raised ice beside Vali, leaning on his staff and scratching his cheek. "Hey, Vali... The kid is already at the top of the ramp. If you keep playing with him, the giant golden Buddha up there is going to squash him."

Vali let out a soft chuckle, his wings folding behind his back as his silver armor dissipated into particles of light.

"Go, Issei!" Vali called out, waving a dismissive hand toward the scaffold. "Save your brother! A duel between dragons is meaningless if you're distracted by family chains. Settle your war with the Navy... and then we will finish this in the sky!"

"I'll hold you to that, Vali!" Issei shouted down, turning back toward the scaffold summit.

With the White Dragon stepping aside, the path was clear.

Luffy was already ten feet ahead, his red vest soaked in sweat, his sandals slapping onto the final wooden landing of the execution platform. "ACE! I'M HERE!"

Ace looked up, tears finally spilling over his lashes as his little brother reached the summit. "Luffy... you idiot..."
"""

# -----------------------------------------------------------------------------
# CHAPTER 146: The Shattered Shackles of Fire Fist Ace
# -----------------------------------------------------------------------------
chapters[146] = """
The final confrontation on the scaffold summit erupted before the eyes of the entire world.

Fleet Admiral Sengoku had fully transformed into his mythical Daibutsu form—a thirty-foot-tall Golden Buddha radiating blinding divine light. His eyes burned with wrath as he raised his immense golden palm above his head.

"STRAW HAT! DRAGON BOY! YOU SHALL BOTH BE EXECUTED HERE ALONGSIDE ROGER'S BLOODLINE!"

Sengoku slammed his golden palm downward, unleashing a crushing shockwave of divine force that splintered the heavy timber platform into thousands of flying planks.

"GEAR THIRD! GUM-GUM GIANT BALLOON!" Luffy roared, inflating his entire torso into a giant rubber shield, taking the brunt of Sengoku's palm strike. The impact broke the scaffold's support beams, sending the entire wooden structure collapsing toward the plaza below in freefall.

As the platform fell through the air, Mr. 3—who had disguised himself as an executioner—tossed a freshly molded candle-wax key toward Luffy. But before the key could reach Luffy's fingers, a stray bullet from a Marine sniper shattered the wax into white powder.

"THE KEY IS GONE!" Mr. 3 shrieked in horror.

"We don't need a key," Issei said calmly, descending through the falling timber like a comet.

Issei landed directly behind Ace in mid-air. He placed both palms against the heavy Seastone cuffs bound to Ace's wrists, channeling the purest, deepest pulse of Advanced Ryuo he had ever summoned.

*FLOW... DESTROY!*

The internal destruction Haki bypassed the Seastone's exterior density, shattering the tumblers, the pins, and the internal hinges into dust in an instant.

*CLANG!*

The Seastone cuffs broke open and fell away into the smoke.

For the first time in three weeks, Ace's Devil Fruit powers surged through his veins without restriction. Bright, roaring orange flames erupted from Ace's shoulders, swirling around Luffy, Issei, and Mr. 3 in a protective vortex of fire.

"HAVE YOU EVER SEEN A DRAGON AND A PHOENIX CRY?!" Ace roared, throwing his fiery fist into the sky. "I AM FREE!"
"""

# -----------------------------------------------------------------------------
# CHAPTER 147: Fire and Rubber Clean the Ramparts
# -----------------------------------------------------------------------------
chapters[147] = """
The landing of the freed brothers onto the frozen flagstones of the plaza was a spectacle of roaring fire and stretching rubber.

Dozens of elite Marine infantry rushed forward with bayonets leveled, attempting to encircle the brothers before they could regroup.

"FIRE FIST!" Ace bellowed, sweeping his arm across the courtyard in a tidal wave of roaring orange flame that incinerated the Marine rifles and melted their bayonets into harmless iron slag.

Beside him, Luffy dropped low, his arms stretching forty yards behind him before snapping forward in a twin strike. "GUM-GUM PISTOL!"

The two brothers moved in perfect, instinctual harmony—the exact coordination they had forged as wild orphans in the forests of Mt. Colubo. Where Ace burned a path through the barricades, Luffy shattered the stone shields; where Marines tried to flank with nets, Ace burned the cords to ash before they could spread.

From the quarterdeck of the *Moby Dick*, Edward Newgate threw his head back and let out a roar of pure, triumphant joy that shook the entire island.

"GURARARARA! WELL DONE, BOYS! WELL DONE!"

Whitebeard slammed the butt of *Murakumogiri* onto the deck, his voice echoing across the bay like a sacred command:

"HEAR ME, SONS OF THE WHITEBEARD PIRATES! OUR MISSION IS ACCOMPLISHED! THE RETREAT ORDER IS GIVEN! ALL DIVISIONS, COVER THE REAR AND WITHDRAW TO THE SHIPS!"

"YEAAAAAH!" forty thousand pirates cheered, tears of relief streaming down their battle-hardened faces.

The retreat began with disciplined, unhurried precision. New World captains formed defensive wedges, covering the wounded, while Marco and Vista cleared the rear guard.

Ace and Luffy sprinted side by side across the ice, their grins identical, heading straight for the waiting ships.
"""

# -----------------------------------------------------------------------------
# CHAPTER 148: The Magma Fist of Absolute Justice
# -----------------------------------------------------------------------------
chapters[148] = """
The retreat was progressing smoothly until a cold, guttural voice cut through the sound of gunfire like an executioner's bell.

"Running away with your tails between your legs, are you?"

Admiral Akainu stood upon a high ridge of frozen rubble, his magma fist dripping thick, bubbling slag onto the snow, his eyes locked onto Ace's back with venomous disgust.

"Edward Newgate came all this way with an armada, only to run like a dog the moment his little orphan is unchained. In the end, Whitebeard is nothing more than a loser from an expired era—a coward who was never fit to become King of the Pirates."

Across the ice, Ace stopped dead in his tracks.

"Ace! Don't listen to him!" Luffy pleaded, tugging at his brother's arm. "Pops gave the retreat order! We have to go!"

"Take back what you said," Ace whispered, his voice trembling with quiet, deadly rage. He slowly turned around, flames erupting along his forearms as he stared up at the Admiral. "Take back what you said about Pops!"

"I speak only the truth," Sakazuki sneered, stepping down from the ridge. "Your father died twenty-four years ago in Loguetown, and your foster father is an old relic clinging to worthless sentiment. Neither of them deserves to breathe the air of this era."

Ace lunged forward, throwing a fire fist into Akainu's chest, but the magma easily overwhelmed the fire, scorching Ace's knuckles.

"My magma burns hotter than your flame, boy!" Akainu roared.

Instead of pressing the attack on Ace, Akainu's eyes flickered to the right. He saw Luffy kneeling on the snow, exhausted from overusing Gear Second, his guard completely down.

"Dragon's son and Roger's son... Neither of you leaves this island alive!"

Akainu lunged directly toward Luffy, his right arm transforming into an immense hound of boiling molten magma aimed straight at Luffy's unguarded back.

Ace didn't hesitate. He leaped to throw his own bare body between Akainu's fist and his little brother.
"""

# -----------------------------------------------------------------------------
# CHAPTER 149: The Interception at the Critical Second
# -----------------------------------------------------------------------------
chapters[149] = """
Time seemed to slow to an agonizing crawl.

Luffy looked up from the snow, his eyes widening in pure horror as he saw Ace diving in front of him, preparing to take the molten magma fist directly through his chest.

Akainu's face was twisted in a triumphant, murderous sneer, the magma hound inches from Ace's flesh.

Then, a streak of blinding azure and gold light tore through the smoke like a falling meteor.

*CRASH-THUD!*

Issei Hyoudou dropped from the sky directly between Ace and Akainu. He didn't just step into the path; he planted his boots into the frozen bedrock and drove his left gauntlet straight into the roaring maw of the magma hound.

*BOOST! BOOST! BOOST!*

The crimson gauntlet shrieked with Ddraig's ancient power, while the iridescent scales of the Azure Dragon coated Issei's arm from shoulder to knuckles. Around the scales, a three-inch barrier of pure, concentrated Advanced Ryuo flared into existence—an immovable wall of repelling Haki that held the molten magma in mid-air.

The boiling magma splashed outward, hissing violently as it hit the snow, but it could not penetrate the dragon's spiritual armor.

Issei stood completely unmoved, his amber eyes locked onto Sakazuki with the cold, immovable fury of a sovereign king.

"You won't lay a finger on Ace, Admiral," Issei said in a low, resonant growl that silenced the nearby battlefield.

Ace tumbled backward onto the snow, landing safely beside Luffy, completely unharmed. Both brothers stared in stunned disbelief at the dragon who had intercepted the lethal blow with bare hands.

Akainu's eyes widened in furious disbelief as the heat of his magma was completely deflected by the external Ryuo barrier. "You insolent demon brat... You dare stand against Absolute Justice?!"
"""

# -----------------------------------------------------------------------------
# CHAPTER 150: Azure Armor Cools the Molten Fist
# -----------------------------------------------------------------------------
chapters[150] = """
The standoff lasted for only a fraction of a second before Issei unleashed his counterattack.

"Absolute Justice?" Issei scoffed, his voice ringing with disgust. "Murdering defenseless brothers isn't justice, Sakazuki. It's just butchery disguised as law!"

With a roar of celestial power, Issei drove his right fist into Akainu's chest.

"DRAGONIC OVER-CRUSH!"

The strike was infused with internal destruction Ryuo and the ninth multiplier of the Boosted Gear. The shattering shockwave bypassed Akainu's Logia magma body, transmitting the full blunt trauma directly into the Admiral's ribs and sternum.

*CRACK!*

Akainu's eyes rolled back in agony as two of his ribs snapped with a sickening crunch. The Fleet Admiral was blasted fifty yards backward across the frozen bay, skipping across the ice like a thrown pebble before crashing into the reinforced stone foundations of the rear headquarters building, coughing up a mouthful of dark crimson blood onto the snow.

The boiling magma around his fist cooled instantly into brittle, black volcanic basalt, crumbling onto the frozen ground.

Jinbe and Marco rushed forward, scooping up Ace and Luffy by their collars. "WE HAVE THEM! MOVE TO THE SHIPS!"

Rias and Akeno appeared at Issei's flanks. Rias unleashed a broad, sweeping wall of Power of Destruction that severed the ground between Akainu and the retreating allied forces, creating a smoking trench of anti-matter that prevented any immediate pursuit.

Issei retracted his dragon armor, exhaling a plume of white steam into the freezing air, his arm resting naturally around Rias's waist as they turned toward the *Moby Dick*.

Ace was safe. Luffy was smiling through his tears.

And on the ice behind them, the Fleet Admiral lay broken in the rubble, his Absolute Justice shattered beneath the fist of the Dragon Sovereign.
"""

if __name__ == '__main__':
    for ch in range(141, 151):
        text = chapters[ch].strip()
        write_chapter(ch, text)
    print("Arc 4 Part 3 (Chapters 141-150) base written successfully!")
