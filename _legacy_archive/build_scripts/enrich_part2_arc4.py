# enrich_part2_arc4.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS
import full_build_part2_arc4

enrichments = {
    131: """
On the observation deck of the Marine headquarters building, Great Staff Officer Tsuru stood beside Vice Admiral Momonga, her sharp, wrinkled eyes scanning the bay through brass binoculars.

"The wind has shifted toward the southwest," Tsuru observed in a low, measured voice. "Whitebeard has always sailed with the tide at his back. He knows the geography of this harbor better than our junior officers."

"We have three layers of iron siege walls concealed beneath the seabed, Staff Officer," Momonga replied, his hand resting firmly on the hilt of his katana. "The moment the allied pirate crews cross the outer crescent, Fleet Admiral Sengoku will trigger the mechanical lifts, encasing the inner bay in an unbreakable ring of Seastone-plated steel. They will be trapped inside our artillery kill zone."

Tsuru lowered her binoculars, her expression remaining severe. "Do not underestimate an Emperor of the Sea, Momonga. A man who carries the power to shake the ocean does not care about walls. And we have received zero telemetry regarding that Gremory household from the Kuoh incident. If they have allied with Straw Hat, our tactical forecasts are already compromised."

Up on the scaffold, the morning breeze whipped Portgas D. Ace's dark hair across his bruised forehead. The young commander looked out over the endless sea of white Marine uniforms, feeling the freezing chill of the morning mist on his bare skin.

Garp sat heavily upon the timber bench beside him, resting his elbows on his knees, his knuckles white. The legendary Hero of the Marines looked like an old, weary grandfather whose soul was being carved into pieces.

"Why didn't you just live the way I told you to, Ace?" Garp whispered, his voice cracking with raw, suppressed grief. "You and Luffy... If you had just joined the Navy, you could have been proud admirals of the sea. Why did you have to become pirates?!"

Ace looked at his grandfather through swollen, bloodshot eyes, a bitter, fragile smile touching his lips. "Even if the whole world hated me, Old Man... I found people who gave me a reason to breathe. I have zero regrets about the path I chose."
""",
    132: """
Across the dimensional boundary, inside the pristine velvet room of the Pangaea Castle atop Mary Geoise, the Five Elders sat gathered around a golden transponder crystal, watching the broadcast in utter silence.

Topman Warcury leaned forward on his cane, his scarred brow furrowing with ancient malice. "The execution of Roger's child is overdue. For twenty-two years, that boy's existence has been an insult to the World Government's authority."

"Indeed," Ethanbaron V. Nusjuro said coldly, resting his hand on the hilt of Shodai Kitetsu. "The execution will serve as a demonstration of Absolute Justice. When Roger's bloodline is severed before the entire world, the pirate era will begin to lose its romantic delusion."

"Do not celebrate prematurely," Marcus Mars warned, his tall, avian shadow stretching across the marble floor. "Edward Newgate is entering the bay. And our sensory arrays detected the resonance of the Two Dragons near the dimensional boundary. If the sovereign pawns intervene, the war will not remain terrestrial."

Back in Marineford, the announcement of Ace's bloodline reverberated like an earthquake through the pirate fleets holding the outer perimeter.

Aboard his flagship, Squard the Maelstrom Spider gripped the railing with trembling hands, his face pale with sudden, horrifying realization. Roger had slaughtered his entire original crew years ago in the New World. Learning that Ace was Roger's biological son sent a shockwave of grief and suspicion through his heart.

Beside him, Marco landed on the bulwark, placing a firm, reassuring hand on Squard's shoulder. "Keep your mind clear, Squard. It doesn't matter whose blood flows in Ace's veins. He is our brother. He has bled for Pops, and Pops has bled for him. That's all that matters on this sea."

Squard swallowed hard, looking down at his cutlass, slowly nodding as he reined in his shaking hands.

On the scaffold, Ace looked up at the sky, his chest heaving with ragged breaths. The truth was out. The burden he had carried in secret his entire life was laid bare before all of humanity, and for the first time, he felt neither shame nor fear.
""",
    133: """
The rainbow sheen of popping Yarukiman bubbles filled the harbor with sweet, pine-scented mist as the *Moby Dick* settled into the water, its broad wooden keel sending rolling swells across the stone docks.

On the main deck, thousands of New World veterans raised their cutlasses, muskets, and spears into the morning air, letting out a deafening roar of defiance that drowned out the hum of the Marine sirens.

"WE'RE HERE, ACE!"

"POPS IS HERE! WE'RE TAKING YOU BACK TO THE NEW WORLD!"

Whitebeard stood at the center of the quarterdeck, the salt spray dripping from his broad shoulders, his white mustache framing a smile of calm, unshakeable majesty. His Observation Haki washed over the entire island in an instant, cataloging every enemy commander. He felt Kuzan's freezing chill, Borsalino's bright luminescence, Sakazuki's boiling magma, and the immovable, sorrowful mountain of Garp's spirit on the scaffold.

Beside the Emperor, Diamond Jozu crossed his arms, his body humming with dense Haki, while Flower Sword Vista rested his hands on his curved sabers, his feathered hat tilted against the wind.

"The Navy brought quite a welcome committee for us, Pops," Vista smiled, his mustache twitching with amusement. "One hundred thousand men, fifty battleships, and all three Admirals."

"Gurararara!" Whitebeard laughed, his deep voice carrying the resonance of a moving continent. "It would be an insult to Ace if they brought anything less!"

Up on the scaffold, Fleet Admiral Sengoku gripped his golden microphone with white knuckles, his face dark with fury. He had planned for every possible naval approach—surface charges through the minefields, long-range artillery duels, even an airborne assault from Marco's division. But Whitebeard had completely bypassed the Navy's outer defensive ring by submerging his entire main fleet beneath the seabed and surfacing directly inside the crescent harbor.

"All coastal batteries, aim inward!" Sengoku roared through the speakers. "Target the *Moby Dick*! Do not allow them to set foot on the dockyards!"
""",
    134: """
The physics of the ocean itself rebelled against nature as Whitebeard's vibration strikes ripped through the atmospheric bedrock.

The sound that echoed across Marineford was not thunder; it was the horrifying groan of tectonic plates being torn apart by pure, focused spiritual will. The ocean water that had vanished into the newly formed seabed trench roared back toward the surface with the velocity of an erupting geyser, pushing two four-hundred-foot walls of dark saltwater into the clouds on either side of the crescent island.

From the fortress walls, sea gulls and coastal falcons dropped from the air, their inner ears ruptured by the overwhelming infrasonic vibrations.

Cannons on the dock walls broke free from their heavy iron moorings, tumbling across the stone flagstones like toys as the entire island tilted violently on its geological axis. Ensigns and lieutenants fell to their knees, clawing at the stone pavers, vomiting from the sheer, disorienting vertigo of the world tilting sideways beneath their boots.

"Hold your footing!" Vice Admiral Onigumo snarled, his eight spider-arms gripping the masonry. "It's just water! Don't let the waves shake your discipline!"

Up in the air, Admiral Aokiji's *Ice Age* struck the western wave with surgical perfection.

The transition from roaring liquid to crystalline solid happened in an eerie, breathless silence. The pale blue frost lanced through the four-hundred-foot tsunami, locking the foaming crest into thousands of glittering ice spires that reflected the morning sun like a mountain range of diamonds. The temperature in the bay dropped fifty degrees in three seconds, turning the humid sea air into clouds of freezing vapor that coated every gun barrel in thick white rime.

When Kuzan froze the entire surface of the bay, the ice sheet groaned and settled into a three-foot-thick plain of solid tundra, bridging the gap between the *Moby Dick* and the Marine dockyards.

Whitebeard looked down at the newly formed ice plains with an amused, wolfish grin. "Kuzan-boy always was a helpful lad. He just built us a highway straight to the scaffold."
""",
    135: """
Across the three-square-mile ice sheet, the battle exploded into a frenzy of steel, gunfire, and roaring elemental strikes.

Whitey Bay's armored paddle-ship charged forward, its reinforced ice-breaking prow smashing through the frozen ridges, creating an open canal for the allied infantry to advance. On the eastern flank, the Decalvan brothers moved like twin whirlwinds, their dual cutlasses deflecting musket volleys before slicing through the ranks of Vice Admiral Strawberry's vanguard.

Near the center of the frozen bay, Vice Admiral Dalmeshia shifted into his spotted Dalmatian Zoan form, trading rapid claw strikes against the New World captain McGuy, whose thunder-charged saber crackled with blinding yellow sparks across the ice.

High on the scaffold dais, Admiral Akainu watched the advancing pirate ranks with a sneer of absolute disgust.

"Filthy scoundrels who dare speak of family," Sakazuki rumbled, his fists smoking with thick black ash. "A criminal's blood is tainted from birth. If we do not exterminate every single one of these vermin today, the order of the World Government is meaningless."

His *Great Eruption* had vaporized Jozu's iceberg, but the boiling rain of scalding water had melted deep trenches into the ice plains, creating hazardous pools of bubbling slush that hindered both sides.

Above the battlefield, Marco and Kizaru traded blinding strikes in the sky.

Kizaru swept his leg through the air at light-speed, launching a golden laser kick that pierced clean through Marco's torso. But before the wound could bleed, blue phoenix flames swirled through the opening, regenerating the flesh and muscle instantaneously. Marco countered with a talon strike coated in Armament Haki, forcing Kizaru to raise his crossed forearms to block the shattering blow, sending the Admiral skidding backward through the air like a skipping stone.

"My, my... How scary," Kizaru drawled, adjusting his yellow glasses with a lazy smile. "The mythical Zoan of the Phoenix... truly a bothersome ability."

"Save your compliments for the afterparty, Admiral!" Marco called back, diving toward the execution platform.
""",
    136: """
Inside the falling Marine dreadnought, the scene was pure, unadulterated pandemonium.

Buggy the Clown was clinging to the mainmast with all four limbs, his red nose glowing with terror as he screamed at the top of his lungs: "WE'RE ALL GOING TO DIE! CAPTAIN BUGGY'S GLORIOUS REIGN IS ENDING IN A TWO-THOUSAND-FOOT FREEFALL! WAAAAAAAH!"

Around him, two hundred escaped prisoners from Impel Down fell to their knees, weeping with tears of religious devotion. "Look at Captain Buggy! Even in the face of certain death, he remains pinned to the highest mast to guide us to the scaffold! A true savior of the high seas!"

"HE'S JUST PARALYZED WITH FEAR, YOU IDIOTS!" Mr. 3 shrieked, frantically trying to build a giant wax cushion on the forward deck before getting knocked flat by an empty sake barrel.

On the quarterdeck, Sanji stood calmly beside Rias and Akeno, shielding them from flying timber and salt spray with a lit cigarette between his teeth. "Hold on to the handrails, ladies. The landing might be slightly rough."

"We have endured far worse descents, Sanji-kun," Akeno smiled with a sultry giggle, her fallen angel wings rustling softly beneath her uniform.

When the battleship smashed into the three-foot ice sheet, the impact generated a shockwave of displaced snow that completely engulfed the center of the battlefield in a blinding blizzard.

Marines and pirates alike lowered their cutlasses, wiping the frost from their eyelashes, coughing as the snow settled.

And there, standing on the shattered bowsprit of the dreadnought beneath the clearing fog, was the most absurd, terrifying alliance the world had ever witnessed.

Monkey D. Luffy cracked his knuckles with a wide, confident grin, his red vest fluttering in the frozen gale. Beside him, Issei Hyoudou stood tall, his half-dragon armor glowing with sovereign golden-blue mana, his amber eyes locked onto the execution scaffold three hundred yards away.

Behind them, Boa Hancock tossed her long black hair, her violet eyes blazing with possessive fury as she stood beside the Crimson Ruin of House Gremory.

The silence that followed was absolute.

Then, from the top of the scaffold, Sengoku's voice shattered the quiet in a roar of pure disbelief: "HOW DID THOSE TWO GET HERE?!"
""",
    137: """
The roar that erupted from the allied pirate lines shook the very ice beneath their feet.

"STRAW HAT LUFFY!"

"AND THE DRAGON SOVEREIGN FROM KUOH!"

The two rookie emperors whose bounties totaled three point five billion beli had arrived in the heart of the battlefield, bringing with them the Pirate Empress, the former Warlord Crocodile, the Knight of the Sea Jinbe, and the elite peerage of House Gremory.

Five Marine giants from the Vice Admiral squad—each wielding fifty-foot iron halberds and battleaxes—charged toward the bow of the dreadnought to crush the allied vanguard before they could regroup.

"Clear the road!" Luffy roared. He bit his thumb, pumping air directly into his bone structure with *Gear Third*, inflating his right fist into an immense, black-coated wrecking ball of pure Armament Haki. "GUM-GUM... GIGANT PISTOL!"

The immense fist struck the center giant squarely in the chest plate, shattering the steel armor and blasting the fifty-foot soldier backward across the ice like a ragdoll.

Simultaneously, Issei launched himself off the railing.

*BOOST! BOOST! BOOST! BOOST!*

The Boosted Gear roared with the fury of Ddraig. Issei's body became a streak of golden light. He drove his Ryuo-infused elbow into the second giant's knee joint, transmitting the internal destruction shockwave directly through the bone, bringing the mountainous soldier crashing down into the snow.

Jinbe unleashed a volley of high-pressure water spears through the third giant's shield, while Crocodile swept his hook, summoning a desert vortex of razor-sharp sand that blinded the remaining two giants, sending them tumbling onto the ice in disarray.

Issei and Luffy landed side by side on the frozen tundra, charging forward through the Marine infantry ranks like twin battering rams.

From the deck of the *Moby Dick*, Edward Newgate leaned over the railing, his amber eyes studying Issei's iridescent scales and Luffy's straw hat with deep, booming satisfaction.

"Gurararara!" Whitebeard laughed, his voice rumbling like an earthquake. "The boy with Roger's will... and the dragon sovereign of the new era! You brats certainly know how to make an entrance!"

Issei looked up at the Emperor, his amber eyes burning with unshakable resolve. "We promised Ace we'd bring him home, Whitebeard! Keep your cannons firing!"

Whitebeard grinned fiercely, pointing his bisento toward the execution platform. "ALL DIVISIONS! BACK UP STRAW HAT AND THE DRAGON! WE TAKE THE PLAZA TODAY!"
""",
    138: """
While Luffy and Issei spearheaded the central breakthrough, the western flank was engulfed in a storm of beauty and absolute destruction.

Commodore Smoker, his lower body trailing white smoke, brandished his broken Seastone jitte with gritted teeth, lunging toward Luffy's flank. "Straw Hat! You won't reach that scaffold alive!"

Before Smoker could close the distance, Boa Hancock appeared in a blur of purple silk. Her slender heel struck Smoker's shoulder with the force of an armored battering ram, launching the Marine officer fifty yards through a wall of ice.

"Insolent smoke insect!" Hancock hissed, her dark eyes flashing with lethal venom. "Any man who dares target my beloved husband's brother shall be crushed into powder and scattered to the four winds!"

She drew back her slender fingers, summoning dozens of pink energy arrows. "SLAVE ARROW!"

The barrage of pink light rained down across the Marine infantry battalions. Every soldier struck by an arrow turned instantly into solid stone, their terrified expressions frozen in grey rock. Hancock leaped into the ranks, her long legs sweeping through the statues with *Perfume Femur*, shattering their stone limbs into harmless gravel.

On her left, Rias Gremory advanced with royal, unflinching poise.

Hovering around her fingertips were dense spheres of crimson destruction magic—pure anti-matter energy that crackled with black sparks. With a flick of her wrists, Rias launched the crimson spheres toward the Marine artillery embankments. The red energy expanded on contact, completely disintegrating forty heavy brass cannons, their iron mountings, and the stone parapets into powdery dust without harming a single retreating soldier.

Beside her, Akeno unfurled six dark fallen angel wings, ascending twenty feet into the air. Golden bolts of holy lightning rained down upon the Marine sniper nests, collapsing the wooden observation towers in explosive showers of silver sparks.

Hancock turned her head, observing Rias's effortless destruction magic with a sharp, calculating gleam in her violet eyes. "You handle that red flame with decent skill, devil woman."

"I am the King of this peerage, Empress," Rias answered with a cool, regal smile, vaporizing another barricade. "A true queen does not allow her vanguard to fight without artillery support."

The two women exchanged a brief, understanding nod before turning their fury back upon the advancing Marine battalions.
""",
    139: """
The sky above Marineford darkened into an ominous, churning vortex of black storm clouds as Nami and Akeno synchronized their elemental authority.

Nami spun the Sorcery Clima-Tact between her fingers, launching cool balls and heat balls into the cloud layer, while Akeno fed holy fallen angel mana into the electrical field. The two atmospheric currents merged, producing a supernatural supercell that blanketed the execution plaza in jagged blue lightning and hailstones the size of cannonballs.

Marine mortar squads were forced to abandon their heavy artillery, scrambling beneath iron shields to avoid the barrage of freezing ice and electrical strikes.

From the Thousand Sunny's deck, Franky adjusted the targeting dials on the lion figurehead.

"SOLDIER DOCK SYSTEM... GAON CANNON... MAXIMUM PRESSURE!"

The lion figurehead opened wide, illuminating the harbor in a blinding halo of white light. With a deafening roar that rattled the ice foundations, the Gaon Cannon discharged. The concentrated beam of high-velocity air punched through the front courtyard wall, blowing a thirty-foot breach through the reinforced masonry, opening a direct highway toward the scaffold stairs.

"BREACH CONFIRMED!" Franky cheered, striking his star pose with his metal forearms. "CHARGE THE GAP, BROTHERS!"

However, as the dust cleared, the ground began to vibrate with heavy, mechanical stomping.

Emerging from the smoke of the breached wall were five identical, twenty-foot-tall cyborgs clad in dark Marine coats, their glowing red optical sensors scanning the battlefield. Behind them marched Sentomaru, resting his broad axe over his shoulder.

"Pacifistas, target the Straw Hats and the Gremory peerage!" Sentomaru ordered. "Open fire!"

The five Pacifistas opened their mouths, yellow laser energy gathering in their throats.

Before the beams could fire, four blurs of steel crossed the ice.

Sanji was the first to strike, his leg igniting in white-hot flame with *Diable Jambe*, driving his heel into the jaw of PX-1, spinning the cyborg's head completely around in an eruption of sparks. Zoro followed, three black blades humming with Advanced Ryuo as he executed *Three-Sword Style: 1080 Pound Cannon*, slicing PX-2 cleanly across the chest plates.

Kiba and Xenovia moved like twin phantoms. Kiba's holy speed-blade dismantled PX-3's internal circuitry in three blinding thrusts, while Xenovia swung Durandal with both hands, the holy sword cleaving PX-4's titanium shoulder armor in half with a ringing chime of celestial light.

Four Pacifistas collapsed onto the ice, erupting into smoky fireballs.

Sentomaru gaped in horror, his jaw slack. "M-My Pacifistas... Taken down in three seconds?!"
""",
    140: """
With the Pacifistas dismantled and the courtyard wall breached, only thirty yards of stone ramparts separated Luffy and Issei from the base of the execution scaffold.

Suddenly, the air in front of them turned sharp enough to cut skin.

Dracule Mihawk stepped onto the stone ramp leading up to the plaza, the Black Blade Yoru resting across his shoulder. His golden hawk-eyes were cold, tranquil, and utterly devoid of hesitation.

"Fate," Mihawk spoke, his deep voice cutting through the gunfire like a razor. "Will that boy's life end here upon this stone, or will his allies find a way to turn away this black blade?"

Mihawk stepped forward, bringing Yoru downward in a casual, two-handed vertical strike. A clean, silent slash of compressed air—sharp enough to cleave an island in half—rushed straight toward Luffy's throat.

Luffy braced his boots, but before he could dodge, Zoro stepped directly into the path of the strike.

Zoro didn't just draw his swords; his body shifted into his full Leopard-human Zoan form. Thick spotted fur rippled across his muscular shoulders, his eyes turning predatory yellow, his jaws clamping tightly around the hilt of Wado Ichimonji. The three blades turned pitch-black, coated in heavy, flowing Ryuo.

*CLANG-SHATTER!*

Zoro parried Mihawk's slash with a crossing block of Shusui and Sandai Kitetsu. A shockwave of displaced air carved a thirty-foot trench through the stone rampart beneath their feet, sending sparks showering across the plaza like fireworks.

Zoro's boots slid backward three inches, but his footing held firm. He looked through his bangs at the World's Greatest Swordsman with a fierce, wolfish grin.

"I didn't train for two years just to let you cut my Captain, Mihawk," Zoro growled around Wado's hilt.

Mihawk's golden eyes widened slightly in genuine, impressed respect. "You have learned to coat the steel with the flowing breath of the beast. Very well, Roronoa."

Vista, the Fifth Division Commander of the Whitebeard Pirates, leaped onto the rampart beside Zoro, drawing his twin sabers with a theatrical flourish of rose petals. "Let me share this dance with you, swordsman! Luffy-kun, Issei-kun, go! Leave the Hawk-Eye to us!"

"Thanks, Zoro! Thanks, Vista!" Luffy shouted, vaulting past the duel without looking back.

Issei leaped alongside Luffy, his boots hitting the stone ramp that wound up toward the scaffold summit. Above them, Ace knelt beneath the halberds, his eyes wide with desperate hope as his little brother and the dragon closed the final distance.

Ahead on the platform, Fleet Admiral Sengoku began to glow with a blinding, golden divine light as his body swelled to enormous proportions, his palms crackling with golden shockwaves.
"""
}

if __name__ == '__main__':
    for ch in range(131, 141):
        base_text = full_build_part2_arc4.chapters[ch].strip()
        enrich_text = enrichments[ch].strip()
        full_text = base_text + "\n\n" + enrich_text
        
        # Check banned words
        for b in BANNED_WORDS:
            pattern = re.escape(b) if ' ' in b else r'\b' + b + r'\b'
            matches = list(re.finditer(pattern, full_text, re.I))
            if matches:
                raise ValueError(f"Ch {ch} contains banned word '{b}'!")
                
        write_chapter(ch, full_text)
    print("Arc 4 Part 2 (Chapters 131-140) written and enriched successfully!")
