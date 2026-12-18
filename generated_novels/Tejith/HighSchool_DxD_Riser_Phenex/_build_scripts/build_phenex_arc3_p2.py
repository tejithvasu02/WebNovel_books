# build_phenex_arc3_p2.py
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

chapters[49] = ("Kiba's Sword Birth Meets Volcanic Steel", """# Chapter 49: Kiba's Sword Birth Meets Volcanic Steel

The central courtyard of Kuoh Academy was choked with grey smoke and the sharp reek of scorched earth.

Kiba Yuuto stood beside the dried circular fountain, his breathing ragged, his silver broadsword held in a low, defensive guard. His academy blazer was torn at the elbow, and flecks of dried mud clung to his fair hair. Across the courtyard, the red clay of the tennis courts was still marked by the silver teleportation runes that had carried Koneko away. The realization that their unbreakable defensive shield had been eliminated by a single Phenex Pawn felt like ice water in his veins.

Thirty paces ahead of him, stepping out from beneath the shadow of a blooming cherry tree, was Karlamine.

The blonde Knight of House Phenex held herself with immaculate, upright posture. Her silver-trimmed black officer's uniform was spotless, her gloved fingers resting lightly against the circular guard of the *Solar Edge*. Her grey eyes looked at Kiba not with hatred or mockery, but with the cool, analytical appraisal of a seasoned duelist assessing a novice.

"You should drop your weapon, Kiba Yuuto," Karlamine spoke, her clear voice carrying over the crackle of distant fires. "Your formation is broken. Your Rook is in the medical ward. If you engage me in close quarters, you will not reach your King."

"Shut up!" Kiba hissed, his knuckles turning white around his hilt. "You think you can lecture me about swordsmanship?! You're just a pampered noble who hides behind an immortal King!"

With a savage flick of his left hand, Kiba summoned his Sacred Gear. 

*Sword Birth.*

From the cracked flagstones around his boots, five distinct blades burst from the earth with a metallic screech. Each blade carried a unique elemental enchantment: two were sheathed in crackling frost, two burned with hungry crimson fire designed to erase flame, and the central blade hummed with the pale, sickly luminescence of a holy-demonic hybrid sword. In his mind, the screams of his slaughtered childhood companions from the Holy Sword Project echoed, driving his willpower past the threshold of exhaustion.

"Dance for me!" Kiba roared.

He kicked off the stone rim of the fountain, his acceleration turning him into a blinding streak of silver light. He seized the holy-demonic blade in his left hand while thrusting the Flame-Eraser sword with his right. He moved in a complex, multi-angled fencing cadence, aiming a cross-slash directly at Karlamine's neck and heart simultaneously.

Karlamine didn't leap backward, nor did she flinch.

With a soft, metallic whisper that sliced through the wind, Karlamine drew the *Solar Edge*.

The dark basalt rapier cleared its scabbard in a single, fluid arc. The hairline silver-gold vein running down its fuller ignited with intense, compressed heat. When the holy-demonic blade made contact with the dark volcanic steel, the expected spiritual detonation never occurred.

*Crack!*

The volcanic basalt did not corrode. Instead, the Fallen Ash alloy inside the blade drank the holy frequency, stripping its divine resonance and channeling the shockwave directly into Kiba's grip. The Flame-Eraser sword, designed to extinguish demonic fire, struck the dark rapier—only for its flame-devouring runes to overload and shatter against the extreme thermal density of the Phenex forge.

Kiba's eyes widened in sheer horror as both of his summoned blades fractured into sparkling shards of useless iron.

"What... what kind of metal is that?!" Kiba gasped, stumbling backward.

Karlamine stepped into his guard with surgical precision. "It is steel tempered in ancestral ash. You rely on gimmicks, Gremory Knight. You think because your Sacred Gear can produce fifty different blades, you are a master of the sword. But a true swordsman needs only one edge, held with absolute conviction."

She pivoted on her front heel, driving the hilt of the Solar Edge into Kiba's right collarbone with sickening force.

*Crunch.*

Bone cracked beneath the strike. Kiba let out a strangled cry, his remaining weapon slipping from his fingers. Before he could fall, Karlamine's left hand caught him by the lapel, spinning him around and driving her silver boot into his lower spine, pitching him face-first into the fountain's dry basin.

Kiba lay gasping in the dust, his right arm completely paralyzed, his vision swimming with grey spots. He clawed at the stone with his left hand, trying desperately to summon another blade from the earth, but his mana reserves were completely drained.

"President... I'm sorry..." Kiba whispered, his forehead pressing against the cold stone.

The silver light of the Lucifer spatial matrix enveloped his body.

Grayfia's voice echoed through the stadium:

"One Knight of House Gremory has been retired!"

Karlamine flicked her blade with a crisp snap of her wrist, sheathing the *Solar Edge* without sparing the empty fountain another glance. She looked up toward the roof of the academic building, her expression as calm as frozen water.

"Two pieces down," Karlamine murmured into her communication earpiece. "The chessboard is clearing."

In the Lilith stadium royal box, Sairorg Bael leaned forward, a broad grin crossing his face. "Did you see that parry? She didn't contest Kiba's momentum; she used his own speed against his balance. That Karlamine girl is easily high-class tier. House Gremory never had a chance in close combat."

Zeoticus Gremory sank deeper into his seat, his fingers digging into his forehead, unable to speak as the crowd's cheers shook the marble foundations.

Karlamine looked down at the empty basin where Kiba had collapsed, shaking her head slowly. 

"A tragic boy," she murmured. "He fought with the ghosts of his dead friends whispering in his ears. But ghosts cannot parry steel."

From the edge of the courtyard, Siris approached, her broad greatsword resting comfortably across her armored shoulder. "That makes three, Karlamine. The kitten is in the recovery ward, and the blond swordsman just took the silver portal. Their vanguard has collapsed completely."

Karlamine turned toward her fellow retainer, a faint nod of acknowledgment passing between them. "Marion and Burent have suppressed the roofline. Yubelluna is engaging their Queen in the upper atmosphere. The only combatants remaining on the board are their King and their dragon Pawn."

"Look toward the main building," Siris grunted, gesturing with her gauntlet. "The Gremory girl is watching from the third-floor window. Her face is white as chalk. She thought she was leading a romantic rebellion. Now she realizes she walked into an abattoir."

"She will learn what every noble house must eventually learn," Karlamine replied, adjusting the leather scabbard at her hip. "House Phenex does not bow to fairy tales."
""")

chapters[50] = ("Akeno's Lightning in the Cloud Bank", """# Chapter 50: Akeno's Lightning in the Cloud Bank

High above the school rooftops, the artificial cloud bank churned with violet and yellow fury.

Akeno Himejima hovered in the freezing air, her dark bat wings beating in a frantic, irregular rhythm. Tears of grief and frustration welled in the corners of her violet eyes, whipped away by the biting wind. The announcements of Koneko and Kiba's retirements still rang in her ears like funeral bells. In less than ten minutes, House Gremory had lost its shield and its sword, leaving only herself, Rias, and an untrained human boy to face an undefeated army.

"Why... why are they so strong?!" Akeno choked out, her hands trembling as she wove a wide, double-layered magic circle in the sky.

Beneath her school blouse, her heart hammered against her ribs like a trapped bird. In the dark recesses of her memory, the scent of burning cedar and blood returned—the day rogue fallen angels had stormed her mother's shrine in the mountains, butchering her human mother while her father, Baraqiel, arrived too late to stop the slaughter. For years, she had blamed her father's holy lightning for that tragedy, swearing never to embrace the blood that had marked her family for death.

She remembered Riser's cold, piercing words in the rain: *When you suppress half your soul out of spite, you do not hurt Baraqiel. You cripple yourself in a mortal town to prove your loyalty to a spoiled princess.*

"No!" she screamed at the sky, her voice breaking with raw, hysterical defiance. "I am Rias's Queen! I am a devil of House Gremory! I don't need his blood!"

She forced all of her demonic mana into the magic circle, attempting to drown out the holy light sleeping in her veins. Jagged bolts of yellow thunder crackled across the cloud bank, illuminating the Lilith stadium dome in brilliant flashes of electrical violence. But because she fought against her own nature, the magic circle sputtered, leaking forty percent of its voltage in chaotic static that singed her own wrists.

"Thunder of judgment!" Akeno roared, thrusting her palms downward toward the athletic pavilion. "Smite the Phenex to ash!"

A cascading pillar of yellow lightning tore through the sky, roaring with enough raw voltage to vaporize a steel battleship.

Before the lightning could reach the pavilion, a radiant figure of pure golden fire soared upward through the smoke.

Yubelluna, the Queen of Phenex, ascended into the sky on broad, magnificent wings of Ancestral Flame. Draped in flowing purple silk that fluttered gracefully against the electrical storm, she held her golden staff aloft, her long black hair floating weightlessly in the thermal updraft.

She didn't construct a defensive barrier. She simply leveled her staff at the descending lightning bolt and smiled.

*Fwoooom!*

At the tip of Yubelluna's staff, a miniature sun flared to life—a three-foot sphere of compressed golden fire that burned with the pure, ancient authority of House Phenex. When Akeno's demonic lightning struck the solar sphere, the electrical charge was sucked into the swirling flames, devoured and neutralized in less than two seconds. The thermal absorption core that Riser had trained his retainers to utilize converted the raw voltage into pure fuel.

Akeno's breath caught in her throat. "She... she absorbed my thunder?!"

"Is this the best the priestess of House Gremory can manage?" Yubelluna's voice echoed through the clouds, smooth, mocking, and dripping with dark aristocratic amusement. "Your thunder is loud, girl. But it has no soul."

Yubelluna floated forward, closing the aerial distance with effortless elegance. 

"Our King diagnosed your sickness sixty days ago," Yubelluna continued, tapping the golden shaft of her weapon against her palm. "You hate your father, so you strangle half your magic. You pour all your mana into crude demonic bolts, hoping to drown your shame in noise. But in the presence of true ancestral fire, impure lightning is merely smoke waiting to be cleared."

"Shut up!" Akeno sobbed, conjuring three javelins of yellow electricity between her fingers. "You know nothing about my mother! You know nothing about my pain!"

She hurled the lightning spears with frantic, desperate speed.

Yubelluna didn't even shift her wings. She raised her left hand, catching the first spear in her palm, letting the electricity dance harmlessly across her golden rings before extinguishing it with a squeeze of her fingers. She tilted her head, letting the other two spears whistle past her shoulders into the void.

"Pain is not an excuse for weakness, Akeno," Yubelluna whispered, her amber eyes glowing with lethal intent. "In the Underworld, the weak are consumed by the strong. Allow me to show you how a Queen commands the sky."

The miniature sun atop Yubelluna's staff expanded, multiplying into five identical spheres that orbited her body like a crown of golden stars. The temperature in the cloud bank spiked dramatically, turning the mist into scalding steam that blistered Akeno's exposed skin.

"Solar Flare Cascade," Yubelluna commanded softly.

The five miniature suns hurtled downward in a synchronized, overlapping bombardment that sealed Akeno's escape vectors in all directions.

In the royal observation box, the aerial duel drew gasps of astonishment from the assembled Pillar patriarchs.

Lord Sitri leaned over toward Lord Phenex, his spectacles catching the golden flare of Yubelluna's solar spheres. "Phenex, your Queen's pyromancy is remarkably dense. That isn't standard clan fire. The flame has been compressed into a localized gravity vortex. How did she achieve that degree of elemental cohesion?"

"Discipline, Sitri," Lord Phenex answered, taking a sip of vintage red nectar. "My son did not allow Yubelluna to waste her days sunbathing in the gardens. He forced her to cast while standing within the volcanic venting shafts of the caldera. If she dropped her focus for a microsecond, the subterranean lava would have swallowed her whole. What you are witnessing is not natural talent; it is the fruit of relentless, uncompromising labor."

Across the aisle, Zeoticus Gremory clutched his armrests, his crimson hair disheveled. "Akeno... drop the barrier and retreat! You cannot take five solar spheres at that density!"

His shout was lost in the roar of the Lilith amphitheater. The common devils in the lower tiers were on their feet, cheering wildly for the Phenex Queen. For decades, the Great Houses had rested on their laurels, relying on ancient reputations. Seeing House Phenex display such overwhelming, modernized martial mastery was an electric shock through the entire Underworld society.
""")

chapters[51] = ("Yubelluna's Bombardment", """# Chapter 51: Yubelluna's Bombardment

The sky above Kuoh Academy ignited into a blinding furnace of golden solar fire.

The five miniature suns launched by Yubelluna tore through the artificial cloud bank like falling comets, their heat vaporizing the moisture in the air and turning the rain clouds into dry, superheated steam. The roar of the descending pyromancy was deafening, drowning out the alarms of the Lilith stadium broadcast crystals.

Akeno Himejima knew she couldn't outrun the bombardment. Her wings were heavy, her stamina nearly exhausted by her previous lightning barrages. 

Desperation seized her mind. She crossed her forearms in front of her chest, pouring every remaining drop of her demonic mana into a multi-layered barrier of crimson and yellow runes. 

"Aegis of Thunder!" Akeno screamed, her voice hoarse from the blistering heat.

The first solar sphere struck the barrier.

*Boom!*

The explosion sent a circular shockwave rippling across the dome, shattering the first two layers of Akeno's runic shield like thin glass. The heat washed over her, singeing her priestess ribbons and charring the sleeves of her blouse.

Before she could reinforce the barrier, the second and third spheres struck in immediate succession.

*Boom! Boom!*

The third layer fractured into sparkling dust. The force of the impact dislocated Akeno's left shoulder, driving the breath from her lungs in an agonizing gasp. Blood welled in her throat, spilling past her pale lips as her body was hurled fifty feet backward through the air.

"Rias..." Akeno whispered, her vision blurring as the fourth and fifth spheres converged on her exposed frame.

Within her chest, the tiny, suppressed spark of holy lightning flickered—her father's blood, screaming to be released, offering her the divine speed to dodge the lethal strike. But the bitter hatred that had poisoned her soul for years refused to let go. She clamped down on the holy light, rejecting it even in the face of absolute defeat.

*Flash!*

The final two spheres detonated directly against her body.

The explosion lit up the entire Lilith amphitheater in brilliant gold. Down in the courtyard, the shockwave blew out every remaining window in the main academic building, raining shards of glass into the empty classrooms.

Akeno's consciousness shattered under the overwhelming thermal shock. Her charred bat wings folded helplessly around her body as she plummeted like a broken stone toward the concrete flagstones of the courtyard three hundred feet below.

Before her body could impact the ground, the Lucifer spatial protection matrix flared to life.

A column of brilliant silver light caught her mid-fall, enveloping her scorched form and dissolving her into safe, weightless teleportation particles that vanished into the medical bay.

Grayfia's calm, authoritative proclamation rolled across the stadium:

"One Queen of House Gremory has been retired!"

The announcement fell like an executioner's axe upon the remaining Gremory forces.

In an encrypted observation suite high above the VIP terrace, Governor Azazel of Grigori took a long sip from his tumbler, his golden eyes reflecting the fading embers of Yubelluna's spell. Beside him, an attendant Grigori cadre was frantically scribbling down the energy readings.

"Governor," the attendant whispered in awe. "That Phenex Queen... her flame formula isn't modern demonic casting. The compression ratio matches the ancient solar hymns used by House Phenex during the first century after the Great War."

"I know," Azazel said softly, setting his glass on the marble side table. "Riser dug into his family's ancestral vaults. He threw out all the soft, theatrical crap that modern devils use to look pretty on television, and brought back the raw killing art of the Seventy-Two Pillars. Baraqiel's girl never had a chance. She was fighting a war machine with childhood resentment."

In the royal VIP pavilion, Zeoticus Gremory buried his face in his hands, unable to watch the scoreboard. Beside him, Lord Bael shook his head in quiet pity. 

"Three pieces gone in twelve minutes," Lord Bael murmured. "The Gremory peerage has been stripped down to a solitary King and an untrained Pawn. This is no longer a Rating Game; it is an execution."

High above the schoolhouse roof, Yubelluna hovered gracefully in the cooling air, resting her golden staff across her shoulder. Her purple robes fluttered in the updraft, not a single hair out of place, her breathing as calm and steady as if she had merely finished an afternoon stroll.

She looked down toward the Old Schoolhouse, where the last traces of crimson Gremory mana flickered in the dark.

"It is your turn, Lord Riser," Yubelluna whispered into her communication crystal. "The board is yours."

From the athletic pavilion across the field, Riser Phenex set down his empty teacup, rising smoothly to his feet as his amber eyes locked onto the front entrance of the Old Schoolhouse.

Yubelluna folded her flame wings, touching down lightly on the manicured lawn of the athletic grounds. Siris and Karlamine nodded in silent respect as their Queen approached, her golden staff still radiating faint residual heat. 

"The sky is clear," Yubelluna reported to Ravel, who was rapidly recording the mana dissipation rates in her leather grimoire. "The Gremory Queen relied entirely on brute demonic voltage. She never attempted to integrate her father's light. Her defeat was inevitable."

"Recorded," Ravel said crisply, adjusting her gold-rimmed spectacles. "The casualty ratio stands at four to zero in our favor. Our vanguard has consumed less than eight percent of our total mana reserves. If Rias Gremory does not surrender within the next sixty seconds, she will be forced into an isolated King duel against Brother."

"She won't surrender," Karlamine said, her grey eyes fixed on the distant schoolhouse. "A princess raised on stories of noble chivalry would rather be carried out on a stretcher than admit her worldview was a lie."

Ravel looked up at the sky, her blue eyes analytical. "Lord Sirzechs has not signaled any irregularities. The spatial anchor remains stable. But the political ramifications in Lilith will be monumental. House Gremory was considered one of the pillars of the progressive reform faction. To see their heiress utterly outplayed by a traditional house will force the Great Satans to reconsider their military doctrine."

"Let them reconsider," Yubelluna replied, her dark eyes flashing with pride. "Our King did not forge this army to participate in politics. He forged it to survive whatever storms lie ahead."

Above them, the amethyst barrier hummed steadily, reflecting the glowing embers of the sky as the final phase of the Rating Game drew near.""")

chapters[52] = ("Issei's Boosted Gear Flares", """# Chapter 52: Issei's Boosted Gear Flares

Inside the dimly lit conference room of the Old Schoolhouse, the silence was dense and heavy.

Rias Gremory stood by the window, her hands trembling so violently that she had to brace herself against the wooden frame. Her breath came in ragged, terrified gasps. The scoreboard projected in the sky showed only two active names on the Gremory side: herself, and Issei Hyoudou. 

Koneko, Kiba, and Akeno had all been eliminated. In less than fifteen minutes, the entire peerage she had spent years gathering and nurturing had been dismantled with the cold, indifferent precision of a slaughterhouse.

"Akeno... too..." Rias choked out, tears of bitter humiliation streaming down her cheeks. "It's over... we can't win. Riser's retinue hasn't even sustained ten percent damage. It's impossible."

"It's not over!"

The roar was raw, guttural, and shook the floorboards.

Issei Hyoudou stepped forward, his eyes bloodshot, his face contorted into an expression of feral, unyielding rage. His fists were clenched so hard that blood dripped from his fingernails into his palms.

"Don't you dare give up, President!" Issei bellowed, his voice cracking with pure emotion. "Koneko fought until her ribs broke! Kiba took a blade to the bone! Akeno held the sky until she passed out! They didn't bleed so you could cry in a dark room!"

Rias turned her tear-stained face toward him, her lips parting in shock. "Issei... but Riser... his power is beyond anything we imagined. He isn't human. He isn't even a normal devil."

"I don't give a damn what he is!" Issei roared, raising his left arm.

Within the core of his soul, a vast, ancient presence stirred—the Welsh Dragon, awakened by the raw, untamed fury of his host. The crimson gauntlet manifested over Issei's forearm with a blinding flash of green light, the central emerald pulsing like a beating heart.

*Boost!*

The mechanical dragon voice shook the room.

Inside the spiritual plane of his mind, Issei stood before the towering silhouette of Ddraig. The great crimson dragon looked down at him with ancient, fiery eyes.

*Listen to me, partner,* Ddraig spoke, his voice rumbling like an earthquake. *In three thousand years, dozens of men have wielded my power. Most of them died young because they believed my strength was their own. Your mortal meridians have never been tempered by dragon blood. If you force four consecutive multipliers, your muscle fibers will rupture, and your heart will pump liquid fire. You will shave years off your lifespan.*

"I don't care about my lifespan!" Issei screamed back into the dragon's maw. "I promised Asia I'd protect her! I promised the President I'd give her the right to choose her own life! If I run away now, I'm just a piece of trash who looks at dirty magazines! Give me the power, Ddraig! BURN!"

Ddraig gave a deep, thunderous chuckle that shook the spiritual void. *Very well, foolish boy. Let us see if your spirit can outlast your flesh!*

Issei returned to reality with a shudder that buckled his knees. He planted his sneakers into the wooden floorboards, biting his lower lip until blood flowed, and forced his willpower down into the spiritual circuits of the Sacred Gear.

*Boost!*

The foreign dragon mana surged into his mortal meridians. Sharp, white-hot needles of agony shot through his biceps, his shoulders, and his spine as the power multiplied a second time.

"More!" Issei screamed at the ceiling. "Give me more!"

*Boost! Boost!*

The double chime rang out in rapid succession.

The ambient air inside the conference room exploded outward, blowing the curtains to ribbons and shattering the remaining window panes in a thunderous pressure wave. Issei's body was engulfed in a swirling aura of deep crimson dragon flames that scorched the floorboards black. His muscles bulged to twice their normal size, the veins along his neck glowing with neon-green light.

He was in agony—every cell in his body felt as though it were being dissolved in boiling acid—but his focus was locked entirely on the athletic pavilion across the field.

Rias lunged forward, her trembling hands catching the burning fabric of his sleeve. Tears fell freely from her eyes, sizzling into steam as they touched his superheated skin. "Issei, please! Don't do this! If you charge him alone with your body in this state, you'll die! I will surrender! I will accept the marriage—just don't throw your life away!"

Issei turned his head. His left eye was swollen shut, blood trickling from his nose, but his single visible eye burned with a raw, terrifying sincerity that took Rias's breath away.

He gently reached down with his unarmored right hand, peeling her slender fingers from his sleeve.

"President," Issei whispered, his voice trembling with a mixture of pain and fierce devotion. "Before you reincarnated me, I was just a perverted high school loser who nobody cared about. You gave me a second chance. You gave me a family, a home, and friends who treated me like a human being. If I let an arrogant bastard drag you away just because he has a noble crest, I wouldn't be able to look at myself in the mirror."

He gave her a battered, bloody grin—the kind of clumsy, reckless smile he always wore when he promised something he had no right to promise.

"A Pawn doesn't run backward, President. A Pawn moves forward until it reaches the end of the board."

He turned back toward the shattered window, his teeth bared in a feral snarl.

"Riser Phenex!" Issei roared, his voice carrying the terrifying resonance of the Red Dragon Emperor. "Come out and face me, you bastard!"

He bent his knees, launching himself through the shattered window like an artillery shell, tearing across the courtyard in a straight, unstoppable line toward Riser.

Behind him, the Old Schoolhouse shuddered from the displacement of his leap. Ancient roof tiles slipped and crashed to the gravel below, while Rias fell forward against the window sill, her hand reaching out toward his trailing crimson exhaust, her voice drowned out by the roar of the dragon. Every step Issei took scorched the grass into black glass, the green jewel of his gauntlet flaring like an emerald flare in the gloom.
""")

chapters[53] = ("The Dragon's Roar and the Phoenix's Grin", """# Chapter 53: The Dragon's Roar and the Phoenix's Grin

Issei Hyoudou tore across the central courtyard of Kuoh Academy like a crimson meteorite.

His sneakers barely touched the grass, each stride leaving a scorched crater of black earth in his wake. The air around him shrieked as four stacked multipliers of the Boosted Gear pushed his mortal velocity past all natural limits. In his right hand, a dense sphere of concentrated dragon fire crackled with unstable, roaring emerald-red energy—the *Dragon Shot*.

"Riser!" Issei screamed, his voice raw, blood spraying from his lips as his throat tore under the pressure.

Fifty yards ahead, at the entrance of the athletic pavilion, Karlamine, Siris, and the twin Pawns formed an immediate defensive line, weapons drawn and ready to intercept the charging dragon.

"Stand down," a calm, baritone voice commanded from behind them.

Riser Phenex stepped past his retainers, descending the marble steps with unhurried, graceful strides. His black uniform coat was buttoned neatly, his silver cufflinks catching the red glare of Issei's aura. His amber eyes were calm, serene, and completely devoid of fear.

"Lord Riser!" Karlamine protested, her hand on her rapier. "The boy has stacked four multipliers! The raw energy output is sufficient to level this building!"

"Raw output is meaningless without structural containment, Karlamine," Riser answered softly. "Go back to the pavilion. This is a King's duel."

Karlamine bowed her head and stepped back, forming a perimeter with the rest of the retainers.

Issei crossed the final twenty paces, his face contorted in a mask of feral hatred. He planted his lead foot into the gravel, rotating his entire torso with everything he had, and unleashed the Dragon Shot straight at Riser's chest.

"Die, you arrogant peacock! DRAGON SHOT!"

A ten-foot beam of roaring crimson dragon fire erupted from Issei's fist, tearing up the asphalt path like a laser drill, hurtling directly toward Riser's heart.

Riser didn't raise a shield. He didn't even shift his footing.

He smiled—a wide, confident, aristocratic grin that showed white teeth against the firelight.

"Is that the best the Welsh Dragon can muster?" Riser whispered.

Riser raised his bare right hand, stepping straight forward into the raging torrent of dragon fire.

*Fwoooom!*

The collision produced a blinding white flash that illuminated the entire arena dome. The sheer heat of the blast scorched the pavilion pillars and melted the gravel into black slag. In the Lilith viewing boxes, thousands of spectators gasped, leaning forward to see if the immortal Phenex had been incinerated by the legendary dragon flame.

Within Riser's chest, the *Nirvana Crucible* spun with blinding golden velocity.

The second slot—Energy and Heat Absorption—expanded like a bottomless alchemical vortex. To Riser's spiritual circuits, dragon fire was not a lethal poison; it was merely an extraordinarily dense concentrate of bio-spiritual heat. The chaotic, predatory intent of the Welsh Dragon raged against his meridians, but the ancient laws of the Crucible stripped away the draconic polarity, breaking down the crimson flame into pure, unadulterated calories that fed the golden core at his heart.

He felt his third slot—the Divine Ash harvested from Raynare—hum in resonance as the dragon mana washed over it. The impossible fusion of holy ash, ancestral flame, and dragon heat settled into his marrow, laying the metaphysical foundation for future ascension.

The smoke cleared.

Riser Phenex stood completely unharmed in the center of the molten crater.

His bare hand was outstretched, his fingers open. Not a single hair on Riser's head was singed. His tailored coat remained pristine, protected by the thin, imperceptible thermal shear radiating from his skin.

Issei froze, his arm still outstretched, his chest heaving with choked, shallow gasps. His pupils shrank to tiny pinpricks as he stared at the golden-haired nobleman standing in the flames.

"No... no way..." Issei stammered, his knees shaking beneath him. "He took a full Dragon Shot... with his bare hand?! That's impossible! That's a high-class strike!"

"A strike is only as good as the anvil that receives it, boy," Riser spoke, his voice echoing through the courtyard with terrifying calm. 

He closed his hand into a fist, extinguishing the residual embers drifting from his knuckles.

"You have five seconds to show me something worthy of the name Red Dragon Emperor," Riser said, taking a slow step forward. "Because after that, school is out."

From the observation terrace, Sirzechs Lucifer leaned forward, his hands resting on the gilded railing, his blue-green eyes wide with profound shock.

"He didn't use a shield," Sirzechs breathed, his voice barely audible over the roaring crowd. "He didn't deploy a magic circle. He took the concentrated output of the Welsh Dragon directly into his palm... and digested it."

Beside him, Grayfia Lucifuge's stoic expression had completely fractured. Her crimson eyes darted across the data feed on her clipboard, verifying the energy metrics. "The Dragon Shot was recorded at seventy-two thousand mana units, Lord Sirzechs. That is equivalent to a high-class demon's finishing spell. Lord Riser's internal cellular structure absorbed ninety-nine point four percent of the thermal radiation without triggering a single regeneration loop."

"He isn't regenerating," Sirzechs whispered, a chill running down his spine. "He is consuming. His body has become a living furnace."

Below in the arena, Riser stepped through the drifting embers, his boots crunching against the vitrified stone. He looked down at Issei, who was trembling on one knee, clutching his smoking wrist.

"Do you understand now, boy?" Riser asked, his amber eyes reflecting the fading dragon light. "The Welsh Dragon was an ancient titan of destruction. He bathed battlefields in dragon fire that burned through mountain ranges. But you... you treat his soul like a lottery ticket. You think that because a dragon sleeps inside your flesh, you are entitled to victory without discipline."

Issei looked up, his teeth gritted, spitting blood into the ash. "I... I'm not done yet!"

"Then stand," Riser murmured, gesturing with two fingers. "Show me the pride of your King. A dragon that cannot fly is merely prey, Issei Hyoudou. You wanted a war for your princess; now stand and face the consequences of challenging an immortal."
""")

chapters[54] = ("Snuffing the Red Flame", """# Chapter 54: Snuffing the Red Flame

Desperation shattered what little remained of Issei Hyoudou's tactical sanity.

"Damn you! DAMN YOU!" he howled, throwing himself forward in a frantic, uncoordinated flurry of punches.

His crimson gauntlet tore through the air in wide, looping hooks and desperate straight thrusts, each strike whistling with enough force to shatter concrete. But to Riser Phenex, whose *Ember-Sight* read the bio-electrical currents of Issei's nervous system before the muscles even contracted, the boy moved as slowly as a fly trapped in amber.

Riser didn't draw a blade. He didn't even summon his wings.

He swayed his upper body three inches to the left, letting a boosted right hook whistle harmlessly past his ear. He stepped inside Issei's guard, his palm striking Issei's solar plexus with a crisp, sharp pop that drove the air from the boy's lungs.

*Thud.*

Issei wheezed, his eyes bulging as his diaphragm seized. Before he could recover, Riser pivoted on his heel, driving a knife-hand strike into the nerve cluster beneath Issei's left collarbone.

*Snap.*

The connection between Issei's brain and his left shoulder went completely dead. The crimson gauntlet flickered erratically, its green jewel dimming as the foreign dragon mana leaked from his severed circuits.

"You have no footwork," Riser said, his voice quiet, almost bored, as he delivered a knee strike to Issei's liver. "Your center of gravity sits too high. You swing with your shoulders instead of your hips, and you advertise every punch three seconds before you throw it. You are not a warrior, boy. You are a petulant child throwing a tantrum in a sandbox."

Issei stumbled backward, blood pouring from his nose and mouth, his left arm dangling uselessly at his side. The agony in his ribs and liver was blinding, but the humiliation burning in his soul was a thousand times worse.

"I won't... let you... have Asia..." Issei gasped, his right hand shaking as he reached for the dragon jewel. "I won't let you... touch the President..."

Within his spirit, Ddraig roared in alarm: *Partner, stop! Your meridians are ruptured! If you boost again, your heart will explode!*

"BOOST!" Issei screamed with the last shred of his consciousness.

The dragon jewel flared with a blinding, desperate flash of green light.

Before the multiplier could complete its cycle, Riser's hand closed around the gauntlet's wrist joint like an iron vice.

The *Nirvana Crucible* within Riser's chest roared with absolute, predatory authority. The second slot surged, creating an overwhelming gravitational vacuum that latched onto the dragon's spiritual circuits. 

Instead of allowing the power to multiply, Riser forcibly pulled the raw dragon mana out of the gear, siphoning it down into his own meridians and devouring it within the Crucible's internal furnace.

The crimson gauntlet let out a mechanical, dying whine.

*Power down...*

The metal dissolved into red light particles, retreating into the depths of Issei's soul as the Sacred Gear shut itself down to prevent total spiritual collapse.

Issei stared at his empty, bruised human hand in absolute, dumbfounded horror. "My... my gear... he turned it off?!"

"A tool is only as strong as its master," Riser said softly, looking down into the boy's terrified eyes. "You relied on an ancient beast to grant you manhood, boy. But true authority is earned in the forge, not inherited through a trinket."

Riser raised his right hand, placing two fingers against the center of Issei's forehead.

A soft, concentrated pulse of golden Ancestral Flame flickered at his fingertips. It wasn't a lethal blast; it was a surgical impact pulse designed to overload Issei's nervous system and plunge his brain into instant, peaceful unconsciousness.

*Thump.*

Issei's eyes rolled back into his head. His knees buckled, and he collapsed face-first onto the scorched asphalt at Riser's boots, completely limp.

Instantly, the Lucifer spatial protection matrix activated.

A bright silver teleportation circle enveloped Issei's unconscious body, dissolving him into a shower of light particles that vanished toward the medical wing.

Grayfia's resonant, melodic voice echoed across the Lilith amphitheater:

"One Pawn of House Gremory has been retired!"

Silence hung over the dimensional replica like a heavy velvet shroud. 

The entire courtyard was empty. Koneko was gone. Kiba was gone. Akeno was gone. Issei was gone. 

Riser Phenex stood alone in the center of the battlefield, dusting a speck of ash from his tailored coat, his posture as upright and immaculate as when he had first stepped onto the field. He took a clean white handkerchief from his breast pocket, wiping a faint smear of dragon soot from his knuckles before tucking the linen back into place.

He looked up toward the roof of the Old Schoolhouse, where a solitary figure in a torn uniform was slowly stepping out onto the third-floor balcony.

Rias Gremory stood alone beneath the violet dome, her crimson hair blowing wild in the cold wind, her blue-green eyes red from weeping, her hands trembling as she looked down at the empty courtyard where her entire peerage had been erased.

Riser began to walk across the grass toward her. His footsteps were unhurried, steady, and resonant, carrying the crushing, inescapable weight of absolute checkmate.

"Sixty days, Rias," Riser's baritone voice echoed across the quiet campus, slicing through the chill. "You asked for sixty days to prove your worth. Now, come down and show the Underworld what your pride is truly made of."

In the stadium viewing boxes, half a million devils sat frozen in collective, paralyzed awe. The match was thirty seconds from its conclusion, and House Gremory had been erased from the board.

Behind Riser, Karlamine and Siris formed up in silent escort, their boots synchronized with their King's stride. Above in the VIP box, Zeoticus Gremory stared down in absolute defeat, knowing that the sixty-day grace period had concluded exactly as the ancient laws dictated.

The arena was quiet. The wind howled through the shattered cherry blossoms of the courtyard, carrying the scent of golden fire and cold iron toward the Old Schoolhouse. 

Rias Gremory stood on her balcony, her crimson hair fluttering like a battle-torn banner, waiting for the King who had come to claim his victory.
""")

print("Writing chapters 49 to 54...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    words = len(content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

# Audit
print("\nAuditing chapters 49 to 54...")
audit_failed = False
for num in range(49, 55):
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
    print("\nSUCCESS: All chapters 49 to 54 meet strict word count and quality requirements!")
