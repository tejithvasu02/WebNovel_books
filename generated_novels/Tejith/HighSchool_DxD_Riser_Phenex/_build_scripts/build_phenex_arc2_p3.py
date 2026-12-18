# build_phenex_arc2_p3.py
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

chapters[33] = ("Raynare's Crow-Feathered Trap", """# Chapter 33: Raynare's Crow-Feathered Trap

Midnight draped the southern outskirts of Kuoh in a shroud of cold, clinging mist.

On the forgotten fringe of town, where the suburban developments ended and the steep cedar slopes of Mount Kuoh began, an abandoned Catholic chapel stood behind a rusted wrought-iron gate. Decades earlier, Western missionaries had constructed the sanctuary from pale river stones and thick slate tiles, but the diocese had dissolved during the postwar era when the congregation dispersed into Tokyo. The stained-glass windows were cracked and dark, the wooden bell tower had partially collapsed under winter storms, and wild blackberry brambles clawed across the damp stone steps like crooked fingers.

Inside the dark nave, the atmosphere was frigid. Drafts whistled through holes in the cedar ceiling, stirring cobwebs and scattering dry pine needles across the stone flagstones. The scent of damp rot and old holy water basins mingled with the faint, sharp musk of dark feathers.

Raynare stood upon the steps of the raised altar, wrapped in a long mortal trench coat that barely concealed her dark leather attire. Her long black hair fell past her waist in raven silk, and from her shoulder blades sprouted a pair of midnight-black feathered wings that fluttered with restless, predatory energy. A cruel, sharp smile curved her pale lips, though her amber eyes repeatedly darted toward the high arched windows, monitoring the dark sky.

"The girl entered the woods ten minutes ago," Dohnaseek announced, stepping out from the shadow of the confessional booth. He adjusted the brim of his fedora, a slender javelin of violet light crackling idly between his gloved knuckles. "She was clutching her Bible like a shield, asking every tree trunk for directions in broken Japanese. Truly, mortal cattle are pathetic creatures."

Kalawarner sat on the edge of a broken oak pew, testing the tension of a short light-bow with her slender thumb. Her long blue hair fell across her shoulder in a thick braid, her sharp blue eyes cold and analytical. "Don't get careless, Dohnaseek. If Sona Sitri or Rias Gremory detect our light aura, they'll surround this clearing before we finish the extraction. Azazel explicitly commanded all Grigori cadres to avoid open confrontation with the High Houses while the peace talks are being arranged."

"Azazel is hundreds of miles away in Grigori, drinking vintage wine and tinkering with useless toys," Raynare sneered, her voice dripping with sharp, ambitious venom. "When Lord Kokabiel sees the Twilight Healing in our possession, he will reward us with command of the forward shock division. Think of it—a portable divine battery that can mend any lethal wound sustained on the frontline. The Great War will resume, and we will not be forgotten foot soldiers living in the dirt anymore."

"And what of the Phenex heir?" Kalawarner asked, her brow furrowing slightly. "The scouts in town confirmed Riser Phenex arrived two days ago with his personal retinue. He wiped out a second-tier stray devil near the rail yard in under three minutes."

"A pampered peacock showing off for his bride," Raynare dismissed with a flick of her hand. "The high nobility only cares about their incestuous bloodline games and Rating Game ranks. He won't lift a finger for an exiled human nun. By the time anyone realizes what happened here, the gear will be inside my chest, and Kuoh will be an ash heap."

Mittelt giggled from the choir loft, swinging her frilled gothic boots over the rotten railing. "Here she comes! The little lamb is at the gate. Shall I pierce her ankles with light arrows so she doesn't try to run away?"

"Keep your weapons sheathed, you idiot," Raynare hissed, quickly folding her black wings behind her back and smoothing her mortal trench coat. "If she senses hostile intent, the Sacred Gear might retreat into her spirit core. We need her cooperative until she stands on the focal circle."

Outside, the rusted iron gate gave a long, mournful groan.

Soft, hesitating footsteps echoed across the stone courtyard. Asia Argento stepped through the broken doorway into the nave, clutching her battered leather Bible against her chest with both arms. Her white habit was damp from the night mist, and her breath formed pale plumes in the cold air.

She looked around the cavernous, shadowy room with timid, hopeful green eyes.

"H-Hello?" Asia called out softly, her voice trembling in the dark. "Is anyone here? I was told... Sister Yuuma said there would be an evening prayer service..."

Raynare stepped down from the altar, softening her features into a warm, gentle smile that oozed false sisterly warmth. "Welcome, Sister Asia. We have been waiting for you."

Asia gasped, relief washing over her pale face as she hurried down the central aisle between the broken pews. "Sister Yuuma! Oh, thank heaven. The forest was so dark, and I thought I had lost my way. I brought my Bible and my baptismal certificate... I'm ready to serve."

She stopped dead five paces from the altar.

Her innocent eyes widened as the shadows shifted. From behind the stone pillars, Dohnaseek and Kalawarner emerged, blocking the side exits. Above in the choir loft, Mittelt was grinning down at her with a cruel, mocking sneer.

And on the wall above the marble altar, the wooden crucifix had not been placed with reverence. It was nailed upside down, surrounded by dark, jagged runes painted in sulfur and animal blood.

"Sister... Yuuma?" Asia's voice dropped to a frightened whisper. "Why is the holy cross turned upside down? What... what is this place?"

Raynare threw her head back and laughed—a harsh, screeching laugh that shattered the quiet sanctuary into jagged fragments.

"Oh, you sweet, brainless little virgin!" Raynare mocked, spreading her arms wide. 

With a sickening rustle of feathers, two midnight-black wings erupted from her back, blowing the dry leaves across the altar steps. Cold, pale violet light flickered in her palms, condensing into a razor-sharp spear of concentrated holy radiance.

"You really believed someone wanted you here to pray?" Raynare sneered, stepping toward the petrified girl. "The Church discarded you like trash because you healed a devil. And now, you walked straight into our parlor. God isn't listening, Asia. But your Sacred Gear will serve a glorious purpose in our new war."

Asia stumbled backward, her boots catching on the cracked flagstones. She fell onto her back, her Bible slipping from her fingers and thudding against the floor. Terror gripped her throat, making it impossible to scream.

"Please..." Asia sobbed, tears spilling down her cheeks as she crawled backward toward the door. "Please, God... Lord Riser..."

Raynare raised her light spear, aiming it straight at Asia's chest. "Cry all you want, little saint. No one is coming to save you."

She lunged forward to pin the girl to the altar.

Suddenly, a blinding, golden radiance flared from the inner pocket of Asia's habit.

The wooden cedar talisman Riser had gifted her erupted with a brilliant, roaring vortex of golden Phenex fire, expanding into an impenetrable sphere of solar heat that slammed into Raynare's chest like an iron battering ram, launching the fallen angel twenty feet through the air into the wooden pews.""")

chapters[34] = ("The Broken Chapel at Midnight", """# Chapter 34: The Broken Chapel at Midnight

The impact splintered two rows of heavy oak pews into jagged kindling.

Raynare crashed to the stone floor, spitting black blood and coughing violently as the golden fire scorched her black feathers into smoldering quills. Her eyes were wide with uncomprehending rage and shock. The sacred runes she had painstakingly carved into the altar floor flared erratically, overwhelmed by the sudden eruption of ancient demonic resonance.

"What was that?!" she shrieked, clutching her scorched ribs, her breath coming in ragged gasps. "Demonic fire?! How can a human nun carry devil flames?! Who gave her that?!"

Dohnaseek and Kalawarner instantly summoned light javelins, their dark wings snapping open as they backed away from the altar in defensive shock. Mittelt dropped down from the choir loft, hovering ten feet above the floor with twin daggers of pale yellow light held in a rigid guard. The sudden influx of holy light filled the nave with a sharp, crackling buzz, but the air remained stifled by the thick, sweet scent of burning cedar and aristocratic ash.

At the center of the altar steps, Asia Argento sat unharmed within a radiant hemisphere of golden flame. The carved cedar feather floated in the air above her head, spinning slowly as it released a steady, humming pulse of pure, aristocratic warmth that nullified the cold drafts of the chapel. Asia held her breath, staring at the golden ring in awe, realizing the talisman Riser had placed in her palm was alive with conscious protective intent. The tears on her cheeks dried instantly in the gentle heat.

Then, the heavy oak double doors of the chapel entrance shattered outward with the force of an artillery shell.

*Boom!*

The iron hinges sheared off with a screech of tortured metal, sending thick wooden planks hurtling across the courtyard into the pine trees. Billowing clouds of amber heat rolled through the doorway, washing away the shadows and filling the chapel with the deep, regal resonance of House Phenex. 

Through the drifting smoke strode Riser Phenex.

He wore his tailored black uniform coat, the silver buttons gleaming in the firelight, his posture relaxed and upright. His hands were clasped loosely behind his back, his amber eyes burning with calm, aristocratic certainty. Flanking him on the left was Karlamine, her dark basalt rapier already drawn and gleaming with volcanic crimson runes along its dark fuller. On his right stood Siris, her broad meteoric iron greatsword resting easily across her shoulder plates. 

And guarding the threshold with a stack of containment ward scrolls was Ravel, her gold-rimmed spectacles reflecting the flames as she drove runic boundary pins into the stone jambs.

"Perimeter containment deployed," Ravel reported from the door, her clear voice carrying across the nave. "Acoustic and optical isolation fields are active. Not a single photon or decibel of this skirmish will register beyond this valley. Sona Sitri's sensors will read only calm wind."

"Grigori scavengers," Riser's voice resonated through the chapel, deep and commanding, silencing the drafts. "Hunting children on devil territory under the cover of night. You disgrace even the fallen name of Azazel."

Asia looked up from inside the golden fire, tears spilling over her lashes as she saw the tall, golden-haired figure approaching down the center aisle. "Lord... Lord Riser!"

Raynare scrambled to her feet, leaning heavily against a shattered pew, her face contorting into an ugly, venomous sneer. "Riser Phenex! The spoiled third son of the Phenex clan! What are you doing here?! Kuoh is Gremory territory! You have no authority to intervene in this town!"

"Where my retainers walk is Phenex territory," Riser replied evenly, taking slow, deliberate steps down the central aisle. "And that child sits under my personal protection. You laid hands on an asset of House Phenex, crow. The penalty is execution."

"Arrogant noble pig!" Dohnaseek roared, stepping forward and cocking his arm back with frantic rage. "You're just a pampered heir who plays games in the Underworld! You think because you regenerate you can lecture the soldiers of Grigori?! Die like the filthy demon you are!"

Dohnaseek hurled his violet light javelin with all his strength.

The spear tore through the air, leaving a blinding trail of crackling energy as it sped toward Riser's throat.

Karlamine took half a step forward to intercept it, but Riser raised his left hand, signaling her to hold. 

He didn't dodge. He didn't even shift his footing.

Riser raised his bare right palm. Within his spiritual core, the *Nirvana Crucible* roared to life. The second unlocked slot—Heat and Energy Absorption—surged through the meridians of his arm, coating his skin in a dense, invisible gravitational shear. 

Unlike ordinary devils whose flesh rotted when exposed to holy light, Riser's newly tempered pathways treated external radiation as mere thermal fuel. Energy was energy; whether born of demonic mana or heavenly blessing, at its core lay the fundamental vibration of heat. The Crucible's ancient law stripped away the divine polarity before the holy frequency could trigger a biological rejection in his cells.

*Thud.*

The light javelin struck Riser's open palm.

The expected explosion never came. The volatile holy light didn't detonate, nor did it burn through his demonic flesh. Instead, the blinding violet energy was forcibly pulled into Riser's palm, compressed, and sucked down into his spiritual circuits. The holy particles hissed as they were stripped of their divine polarity, converted into raw thermal fuel, and devoured by the Ancestral Flame burning within his chest.

Within two seconds, the deadly light javelin had vanished into thin air.

Dohnaseek stared at his empty hands, his jaw dropping in absolute horror. "My... my light spear... he ate it with his bare skin?! That's impossible! Devils are incinerated by holy light!"

"Crude," Riser murmured, flexing his fingers as faint golden embers drifted from his knuckles. "Your mana density is sloppy, and your light lacks structural cohesion. You rely on holy poison to frighten lesser devils, but against pure thermal authority, you are nothing more than firewood."

He looked toward his Knight and Pawn.

"Karlamine. Siris. Clear the chaff."

"With pleasure, Lord Riser," Karlamine replied, her basalt blade screaming with volcanic heat as she vanished into a blur of speed.""")

chapters[35] = ("Golden Flame Against Stray Light", """# Chapter 35: Golden Flame Against Stray Light

The abandoned chapel exploded into a battlefield of fire and steel.

Karlamine moved with blinding, predatory efficiency. Her silver boots barely touched the flagstones before she closed the thirty-foot gap between herself and Kalawarner. The air shrieked as her dark basalt rapier carved an upward crescent toward the blue-haired fallen angel's throat.

Kalawarner barely reacted in time, raising her slender light rapier to parry the blow.

*Clang!*

The collision produced an ear-splitting ring of tortured metal. Kalawarner expected her holy light to corrode the devil's steel, but the moment the blades made contact, the crimson veins along Karlamine's basalt blade flared with ravenous heat. The volcanic alloy did not repel the holy energy; it absorbed the impact, channeling the shockwave directly into Kalawarner's wrist. The sheer thermal density of the Underworld basalt nullified the light's corrosive properties, turning the exchange into a brutal test of leverage and raw muscle.

"What kind of blade is this?!" Kalawarner gasped, her arm going numb as bone cracked beneath the sheer pressure.

Karlamine didn't waste breath on an answer. Her fencing technique was clean, linear, and devoid of the theatrical flourishes common among young nobles. She pivoted on her heel, driving her left elbow into Kalawarner's jaw, sending teeth and blood spraying into the air. Before the fallen angel could recover her balance, Karlamine's rapier reversed direction in a surgical downward slash.

*Rip!*

The dark steel sheared cleanly through the joint of Kalawarner's left wing. Black feathers drifted down in a smoking cloud as the severed wing tumbled to the flagstones, boiling in holy blood. Kalawarner shrieked in agony, collapsing against a stone pillar, clutching her bleeding shoulder with a trembling, useless hand. Her breath came in ragged wheezes as she slid into the rubble, unable to stand or conjure another weapon.

Karlamine flicked her blade with a sharp snap of her wrist, dispersing the boiling holy blood before it could singe her leather coat. She settled back into an effortless guard, her grey eyes already assessing the choir loft.

Meanwhile, Siris engaged Mittelt and the rogue human exorcists stationed near the broken confessionals.

Mittelt darted through the rafters, shrieking with hysterical rage as she rained down dozens of yellow light daggers. "Die, die, die! Filthy demon whores! You won't ruin Lord Kokabiel's plans!"

Siris planted her iron-shod boots into the stone, raising her broad meteoric iron greatsword with both hands. She didn't bother dodging the light daggers. As a mutated Pawn reinforced by Riser's volcanic alchemy, her heavy steel armor had been infused with heat-tempered warding runes during their training in the underground caldera. The light daggers struck her chestplate and pauldron, ricocheting harmlessly off the dark metal in bright showers of sparks.

"Annoying mosquito," Siris grunted, her muscles coiling beneath her armor.

She swung the greatsword in a wide, horizontal arc. The sheer displacement of air created a thunderous pressure wave that smashed through the rotten wooden pillars supporting the choir loft.

*Crack-boom!*

The entire wooden balcony collapsed in an avalanche of splintered beams and plaster dust. Mittelt screamed as the shockwave knocked her out of the air, sending her crashing into the rubble below, her small wings pinned beneath a six-hundred-pound cedar timber. 

Three rogue human exorcists lunged from the shadows, their jagged silver trench daggers aimed at Siris's unarmored throat. Siris didn't even turn her head; she drove the butt of her greatsword into the lead exorcist's solar plexus, cracking his sternum and pitching him into the wall, then swept her armored boot across the remaining two, dislocating their knees in a single fluid rotation. The rogue humans lay groaning in the dirt, their enchanted weapons shattered into useless scrap.

Siris rested the flat of her heavy blade against the stone, her gaze sweeping over the groaning cultists with stony indifference. "Mortal traitors clinging to fallen daggers. Pathetic."

At the center of the nave, Dohnaseek was backing away in sheer panic, conjuring three light javelins simultaneously between his trembling fingers.

"Stay back! Stay away from me, you monster!" the trench-coated fallen angel howled, hurling all three spears in a desperate spread toward Riser.

Riser didn't flinch. He didn't even draw a weapon.

With a soft step forward, Riser flickered into flame dispersion. His physical body dissolved into a shower of golden embers, reappearing instantaneously three inches in front of Dohnaseek's face. The three light spears whistled harmlessly through the empty air behind him, blowing apart the stone altar in a spray of white marble chips.

Dohnaseek froze, his pupils shrinking to pinpricks as he stared directly into Riser's glowing amber eyes. The ambient temperature around them skyrocketed, turning the damp chapel air into a scalding furnace that singed the brim of his fedora and charred his lapels.

"I told you," Riser whispered, his voice smooth and terrifyingly quiet. "Your fire is too cold to exist."

Riser's right hand shot out like an iron clamp, seizing Dohnaseek by the throat.

The fallen angel choked, clawing frantically at Riser's wrist with both hands. But his fingers couldn't find purchase; Riser's forearm was as solid as forged steel, radiating a steady, crushing heat that burned Dohnaseek's palms to raw blisters.

"Kokabiel... will... kill you all..." Dohnaseek wheezed through his crushed windpipe.

"Kokabiel is welcome to try," Riser answered.

He closed his fist. A brilliant pulse of golden Phenex fire erupted from his knuckles, coursing down into Dohnaseek's chest cavity. The fallen angel didn't even have time to scream. The intense heat incinerated his heart, lungs, and spinal column in less than a second, reducing his body to a lifeless husk of smoldering ash that crumbled through Riser's fingers into the dirt.

Across the room, Raynare watched the total slaughter of her vanguard with wide, terror-stricken eyes. Her mouth hung open, her wings trembling violently as she realized she had not cornered an easy victim—she had invited an immortal predator into her execution ground.

Desperation seized her mind. She turned toward the altar, lunging with her remaining light dagger toward Asia Argento.

"If I die, the saint dies with me!" Raynare shrieked.""")

chapters[36] = ("Extracting the First Fallen Ash", """# Chapter 36: Extracting the First Fallen Ash

Raynare's desperate lunge was pathetic in its sloppiness.

Fear had completely shattered her balance. Her black wings flapped erratically, kicking up clouds of stone dust as she dove toward the protective flame barrier surrounding Asia. In her right hand, her light dagger flared with unstable, flickering yellow energy, aimed directly at the weeping girl's throat.

She never reached the barrier.

*Snap.*

Riser appeared between Raynare and Asia as if he had always been standing there. He didn't use a blade or a shield; he simply extended his left hand and caught the blade of the light dagger directly in his bare palm.

*Crrrk!*

The concentrated holy energy strained against his skin, hissing and spitting violet sparks. But Riser's grip was absolute. He squeezed his fingers, and with a sound like shattering crystal, the light dagger fractured into thousands of harmless, sparkling motes that dissolved into the air.

Raynare froze in mid-air, her momentum halted completely. 

Before she could pull back, Riser's right hand closed around her slender neck like a vice of cold iron. He lifted the black-winged fallen angel off the ground with effortless ease, suspending her four feet above the flagstones. Her black trench coat hung open, her slender legs thrashing in the empty air as she clawed desperately at his wrist.

"Let... let me go!" Raynare gagged, her face turning purple, her black wings thrashing against Riser's chest. "Do you know who I am?! Lord Kokabiel has stolen the holy swords from the Church! He is preparing a weapon that will destroy the Underworld! If you kill me, you will die without knowing what's coming!"

"A stolen sword is only as sharp as the hand holding it," Riser said, his voice as cold and unchanging as a mountain peak. "And Kokabiel's hands are clumsy."

Behind him within the circle of fire, Asia watched with trembling lips, clutching her hands against her chest. "Lord Riser... please... don't..."

Riser did not look back. He understood what the girl felt—her gentle heart abhorred death, even the death of the monster who had plotted to butcher her. But Riser was a King. He knew that true mercy toward predators was cruelty toward the innocent. If Raynare lived, she would return with more daggers, more fallen angels, and more stolen lives. She had already executed dozens of humans across Europe in her pursuit of rank; she was beyond redemption.

"Watch closely, Raynare," Riser murmured, leaning close to her ear. "You believed holy light was the supreme antithesis to devilkind. Let me show you what happens when holy light meets the forge of the Phenex."

Within Riser's chest, the *Nirvana Crucible* spun with terrifying velocity.

The internal furnace flared to a brilliant, searing golden-white. The third slot, dormant since his reincarnation, unlocked with a profound metaphysical shudder.

*Ash Extraction.*

Riser channeled the Ancestral Flame outward through his right arm, flooding Raynare's meridians. The fallen angel threw her head back, emitting a piercing, agonized shriek as golden fire poured into her veins. 

The fire did not simply burn her flesh. It operated on the fundamental alchemical principles of purification and reduction. It consumed her malice, burned away her corrupted Grigori mana, and distilled the holy essence residing within her soul down to its absolute, uncorrupted base. The dark light that had once powered her wings was stripped of its fallen taint, realigning with the pure frequency of celestial luminescence.

Her black wings began to flake away, not into smoke, but into shimmering, silver-white powder.

"No... no! My wings! My power!" Raynare screamed, her voice weakening as her spiritual core dissolved. "What are you... what are you doing to me?!"

"I am recycling you," Riser answered softly.

With a final flash of golden radiance, Raynare's physical form collapsed into a cascade of luminous, pearlescent ash. 

Riser released his grip. The glowing silver powder swirled into the air, caught in the gravitational vortex of his extended palm. It did not scatter into the wind. Guided by the Crucible's magnetic authority, the entire cloud of silver-white ash funneled into a polished crystal vial that Ravel held ready beside him.

Ravel snapped the brass stopper shut, holding the vial up to the firelight with professional reverence. The ash inside glowed with a faint, dual radiance—both holy and warm, an impossible fusion of light and flame.

"Fallen Ash, first harvest," Ravel reported, her voice hushed with deep administrative satisfaction. "The purity exceeds ninety-eight percent. It contains sufficient divine resonance to temper Karlamine's blade and stabilize our fire-absorption seals for the entire retinue. This single vial will allow us to forge weapons capable of cleaving holy barriers."

Across the broken nave, Kalawarner and Mittelt watched the total dissolution of their leader with absolute, paralyzing horror. Blood dripped from Kalawarner's severed wing, while Mittelt struggled to drag herself from beneath the collapsed timber.

Riser turned his gaze toward them. His amber eyes were flat, devoid of anger or triumph.

"Take your wounded and leave," Riser told them, his voice cutting through the ruins. "Fly back to Kokabiel. Tell him that House Phenex holds Kuoh. If he desires a war, let him come in person. If he sends more scouts, they will end up as fertilizer in my vault."

Mittelt didn't hesitate. She threw off the broken timber with a desperate burst of mana, scrambled over to Kalawarner, and hauled the bleeding woman onto her shoulders. With a frantic flurry of black feathers, the two surviving fallen angels launched themselves through the shattered roof, fleeing into the stormy night sky.

Karlamine lowered her rapier, stepping up beside Riser. "My lord, why let them escape? They will report our presence to Kokabiel."

"That is precisely what I want," Riser replied, dusting a speck of ash from his cuff. "Let Kokabiel think we are merely preparing for a Rating Game. Let him overextend his vanguard. When he strikes, we will be ready to harvest his cadre whole."

He turned back toward the altar. The golden fire barrier gently receded, revealing Asia Argento sitting alone on the cold stones, clutching her Bible to her chest, her emerald eyes wide with unshed tears.""")

chapters[37] = ("The Twilight Healer's Sanctuary", """# Chapter 37: The Twilight Healer's Sanctuary

The chapel fell into a heavy, lingering stillness.

Smoke curled lazily from charred timbers, and the smell of sulfur and rain drifted through the shattered roof. On the floorboards, dark puddles of fallen angel blood sizzled where embers of the Ancestral Flame had settled into the stone cracks. Outside, the night wind howled through the pines, blowing away the lingering traces of Grigori presence.

Asia Argento sat curled on the cold marble of the altar, her small shoulders shaking with quiet, exhausted sobs. Her veil was torn, revealing strands of damp blonde hair plastered against her pale cheeks. She had witnessed violence beyond anything her sheltered convent life had ever prepared her for: blades of fire, severed wings, and the terrifying power of an ancient high noble who commanded life and death with a single word.

Riser walked slowly up the altar steps. His footsteps were unhurried, making no sound upon the fractured stone.

He stopped two paces before the weeping girl. He did not reprimand her for crying, nor did he offer patronizing platitudes. He reached down, unbuttoning his heavy camel-wool coat, and draped it gently over her trembling shoulders. The coat was thick and warm, carrying the clean, comforting scent of cedar and dried mountain herbs.

Asia pulled the coat around her small frame, feeling its deep, soothing warmth seep into her chilled skin. She looked up through her tears, her large green eyes searching his handsome, calm face.

"Lord Riser..." she whispered, her voice cracking with grief. "Why... why did they want to kill me? I only wanted to heal people. I only wanted to serve God... why is there so much hatred in the world?"

Riser knelt on one knee before her, so that his amber eyes were level with hers.

"Because the world is broken, Asia," Riser answered, his voice soft and grounded in absolute honesty. "The God you pray to in your chapel died during the Great War three thousand years ago. The Satans died with Him. The church elders who condemned you, and the fallen angels who tried to butcher you tonight, are all clinging to the rotting corpses of ancient hatreds."

Asia's breath hitched, her eyes widening in profound shock at his words. To a devout Catholic nun, hearing that God was dead was like hearing the sun had fallen from the sky. Yet looking into Riser's steady, unblinking eyes, she sensed no malice or mockery—only the cold, compassionate weight of a hard truth.

"You possess a miracle, little sister," Riser continued, resting his hand gently upon her head. "The *Twilight Healing* is a gift of unconditional mercy. But in a world ruled by wolves, an unarmed saint with a healing miracle is only prey. If you walk these streets alone, another pack of wolves will find you tomorrow."

"Then... where should I go?" Asia sobbed, clutching the lapels of his coat. "The Church cast me out. The angels tried to murder me. I have no home, no family... no place where I belong."

"You belong where your hands can heal those who deserve it," Riser said softly. "Come with me to the Phenex estate. I will give you a sanctuary. You will have a warm bed, good food, and the full protection of my clan. No church inquisitor or Grigori assassin will ever lay a finger on you again."

Asia looked into his golden eyes, feeling an extraordinary, overwhelming wave of peace wash over her heart. For weeks, she had known only fear, exile, and loneliness. And here, in the ruins of a desecrated chapel, a devil prince was offering her the warmth of a true home.

"I will go with you, Lord Riser," she whispered, bowing her head and clutching his sleeve. "I will dedicate my life to serving your family."

Before Riser could help her to her feet, the roar of sprinting boots and shouting voices echoed from the courtyard outside.

*Crash!*

The remnants of the broken doorway were shoved aside as Rias Gremory, Issei Hyoudou, Kiba, and Koneko burst into the chapel, weapons drawn and eyes blazing with crimson demonic aura.

"Hold it right there!" Issei bellowed, his left arm enveloped in the crimson gauntlet of the Boosted Gear, its green jewel pulsing with erratic, unrefined power. "Asia! Where are you?!"

He skidded to a halt in the center of the ruined nave, his jaw dropping in utter bewilderment.

The fallen angels were gone. The room was charred with golden fire, littered with broken timbers and shattered stone. And there on the raised altar sat Asia Argento, wrapped snugly in Riser Phenex's expensive camel coat, holding Riser's hand with complete trust and devotion.

"A-Asia?" Issei stammered, his eyes darting between the girl and Riser. "What... what happened here?! Phenex, what did you do to her?!"

Rias stepped forward, her crimson hair whipping around her shoulders, her blue-green eyes narrowing in sharp, aristocratic fury. "Riser! What is the meaning of this?! This chapel is on Gremory territory! Why did you engage rogue fallen angels without consulting the local administration?!"

Riser stood up smoothly, helping Asia rise to her feet beside him. He turned to face the Gremory King with cold, dismissive contempt.

"While you were busy playing schoolgirl in your clubhouse, Rias, a Grigori death squad was preparing to vivisect an innocent human nun on your soil," Riser said, his baritone voice echoing through the nave with biting authority. "If I had waited for your permission, her corpse would already be buried in the forest."

"That doesn't give you the right to seize her!" Rias argued, her voice tightening with defensive pride. "She is a Sacred Gear bearer within Kuoh! Protocol dictates she must be processed by House Gremory!"

"Protocol?" Riser scoffed, taking Asia's small suitcase in his hand and gently guiding the girl down the altar steps. "You failed to detect a four-man fallen angel cell operating within two miles of your academy. You failed to protect the borders assigned to you by the Underworld Council. You have no authority here, princess."

Issei stepped forward, his fists trembling with helpless rage, the green jewel of his gauntlet flaring. "Hey! Don't you talk to the President like that, you arrogant bastard! Asia, don't go with him! He's an evil devil who only cares about forced marriages!"

Asia paused, turning back toward Issei. Her gentle green eyes were calm, but filled with quiet resolve.

"Issei... thank you for coming," Asia said softly, bowing with graceful humility. "You were very kind to me in town. But Lord Riser saved my life tonight. He protected me when the darkness tried to consume me. I am going with House Phenex of my own free will."

Issei froze, as if a dagger had been driven through his chest. "Asia... but..."

Karlamine and Siris stepped into formation beside Riser, their weapons sheathed, radiating a wall of disciplined, impenetrable authority that forced the Gremory peerage to part ways.

Riser walked past Rias without sparing her a second glance. "Train your Pawn, Rias. In fifty-nine days, excuses will not save you in the arena."

He led Asia out into the cool midnight air, leaving the Gremory peerage standing in the smoking ruins of their own incompetence.""")

print("Writing chapters 33 to 37...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    words = len(content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

# Audit
print("\nAuditing chapters 33 to 37...")
audit_failed = False
for num in range(33, 38):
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
    print("\nSUCCESS: All chapters 33 to 37 meet strict word count and quality requirements!")
