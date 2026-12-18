# full_build_part1_arc4.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS

chapters = {}

# -----------------------------------------------------------------------------
# CHAPTER 121: Meeting Rayleigh Beneath the Mangroves
# -----------------------------------------------------------------------------
chapters[121] = """
The saltwater tasted of sweet resin and ancient cedar as the Thousand Sunny breached the surface of Grove 13.

The giant Yarukiman Mangrove roots arched over the secluded inlet like the ribbed vaulting of a drowned cathedral, weeping iridescent soap bubbles that floated upward through the sea mist. Tucked beneath the overhanging roots was a crooked wooden shack with a hand-painted wooden sign reading *Shakky's Rip-Off Bar*.

Silvers Rayleigh sat on an overturned sake cask on the porch, wearing his round spectacles and open-collared linen shirt, a silver hip flask dangling loosely between his weathered fingers. He took a slow swig, wiping his grey beard with the back of his hand as his sharp, observant eyes took in the arrival of the galleon.

"You took your sweet time, Straw Hat," Rayleigh said, his gravelly voice carrying easily over the lapping waves. "I finished coating your hull with the resin three days ago. Then the birds dropped that extra-thick dispatch with your fresh bounties."

Luffy vaulted over the bulwark, his sandals slapping onto the wooden boardwalk with a broad grin. "Rayleigh! We brought friends from across the dimensional gate! And look—I'm worth one point five billion now!"

Behind Luffy, the Gremory peerage stepped onto the planks. Issei walked at Rias's side, his amber eyes immediately locking onto the Dark King. The aura rolling off the former first mate of the Roger Pirates was unlike anything Issei had encountered in Kuoh—an immovable, calm presence like a granite mountain weathered by fifty years of storms.

Rayleigh lowered his flask, his spectacles glinting in the afternoon light. He stood up slowly, and without warning, an invisible wave of Conqueror's Haki rolled off his shoulders like a sudden gust of wind.

The wooden planks beneath their feet creaked under the spiritual pressure. Kiba instinctively shifted his weight, his hand going to his rapier, while Xenovia tensed, her jaw tightening.

Issei didn't flinch. He took a single step forward, planting his boots firmly between Rayleigh and the peerage. A faint, golden halo of Conqueror's lightning flickered around Issei's brow, and the dragonic presence of the Red Dragon Emperor surged outward, meeting Rayleigh's Haki in midair. A dull, low thrum echoed through the grove, popping half a dozen floating resin bubbles without disturbing a single leaf on the branches above.

Rayleigh blinked, then threw his head back and let out a hearty, rumbling chuckle.

"Well, well," Rayleigh said, capping his flask and slipping it into his pocket. "The newspapers didn't exaggerate for once. An Azure Dragon with the spirit of an unyielding sovereign. It's been twenty years since I felt Haki that clean."

"He's Hyoudou Issei, our Queen," Rias said proudly, stepping forward with royal poise, her crimson hair catching the light filtering through the mangrove leaves. "And we are House Gremory. We have come to help Luffy retrieve his brother."

Shakky stepped out from behind the bead curtain of the bar, a long cigarette between her slim fingers, exhaling a thin ribbon of blue smoke. "You're cutting it close, children. The execution is in forty-eight hours. Fleet Admiral Sakazuki has concentrated fifty battleships in the Marineford crescent, and the Tarai Current whirlpool gates are sealed to civilian traffic. If you try to sail above water through the Government canal, you'll be blown apart by coastal batteries before you reach the front gates."

"We aren't sailing through the front," Robin said, walking up the wooden steps with a warm, knowing smile. "Good to see you again, Shakky-san. We intend to use the deep-sea Cocytus fault line to slip beneath the Calm Belt and breach Impel Down's subterranean drainage intake."

Rayleigh raised an eyebrow, genuinely impressed. "Underneath the ocean bedrock? That's mad enough that it just might work. Chief Warden Magellan will be expecting a surface raid or an aerial assault from Whitebeard. If you hit Level Six from the seabed, you can break the chains before the Navy even knows the floor is missing."

Inside the small tavern, Shakky poured bowls of cool spring water and fruit wine, while Sanji unpacked a basket of fresh melon and cured ham for the table. Rayleigh sat beside Luffy, listening intently as Robin laid out the nautical rubbings of the Cocytus trench.

"Drink your fill, boys," Rayleigh said, raising his cup with a solemn grin. "The storm waiting for you at the other end of this trench will swallow the era whole. Make sure you don't leave any regrets on the execution scaffold."
"""

# -----------------------------------------------------------------------------
# CHAPTER 122: The Subterranean Shaft to Cocytus
# -----------------------------------------------------------------------------
chapters[122] = """
The transition from the sunlit mangroves of Sabaody to the cold blackness of the ocean trenches happened in utter silence.

Beneath the protective dome of Yarukiman resin, the Thousand Sunny glided through the twilight waters of the deep sea. Schools of bioluminescent anglerfish drifted past the port windows, their pale blue lanterns casting eerie, shifting patterns across the polished grass deck. Ten thousand meters beneath the surface, the weight of the sea pressed down upon the resin sphere, but Franky's precision engineering and the sacred golden runes bestowed by Archangel Michael kept the atmosphere dry and comfortable.

Along the descending slope of the oceanic trench, ancient shipwrecks from centuries of naval warfare lay half-buried in black volcanic silt. Giant spectral crabs crawled across rusted cannon barrels, while luminous jellyfish the size of carriages drifted past the rigging like wandering ghosts.

Zoro sat cross-legged near the capstan, his thumbs resting on the scabbards of his three swords. His closed eyes twitched slightly as he felt the intense pressure of the deep sea, his Observation Haki reaching outward into the dark currents.

"There's something resting in the bedrock down here," Zoro muttered in a low rasp. "Not sea beasts. Ancient stone foundations."

Jinbe stood at the helm, his thick, webbed fingers feeling the faint vibrations of the subterranean current through the oak wheel. Beside him, Franky checked the resin pressure gauges with a small brass wrench, whistling a jaunty sea tune.

"We are entering the Cocytus rift," Jinbe announced, his deep voice carrying a quiet reverence. "Beneath these tectonic plates lies the boundary between the Grand Line and the Underworld. The water pressure here would crush steel plates like paper, but the Seraph's runes and the coating are holding firm."

Issei stood at the bow railing with Rias and Akeno. Looking down through the transparent floor of the forward cabin, they could see the jagged basalt canyons of the oceanic trench. Steam vents belched boiling mineral water into the black depths, surrounded by colonies of pale, blind crabs that scurried across the volcanic silt. Deep undersea thermal currents swirled around the keel, carrying the distinct sulfuric scent of subterranean lava channels.

"It feels strange," Akeno murmured softly, resting her chin on Issei's shoulder, her raven hair brushing against his cheek. "This trench runs directly beneath the Underworld's fourth territory. If my father's fallen angel scouts had known of this passage centuries ago, the Great War might have had entirely different battlefields."

"The ancient kings sealed it for a reason," Rias said, her turquoise eyes reflecting the faint green glow of the navigational monitors. "Robin's translations were clear. The World Government built the undersea fortress of Impel Down directly over an ancient dimensional anchor point. The prisoners in Level Six aren't just buried under the sea; they are resting on the seal that prevents the Underworld's magma reservoirs from flooding the Grand Line."

Robin walked over, holding an open leather-bound journal filled with sketches of ancient architecture. "Precisely, Rias. That is why Magellan's prison has never had an external breach from the ocean. The bedrock is reinforced with pure Seastone alloy, layered three hundred feet thick. However, every fortress requires cooling pipes to prevent the lower levels from boiling in the hydrothermal heat."

She pointed to a faint, pulsing blue dot on Nami's specialized log pose. "Three hundred yards ahead, behind that basalt pillar, is the primary seawater intake shaft for Level Six. It is barred with heavy Seastone grates, but the current flows upward at twelve knots."

"Seastone bars?" Zoro muttered from the bench, leaning forward with his elbows on his knees, a wicked smirk playing on his lips. "Sounds like something that needs cutting."

"Hold your horses, moss-head," Sanji countered, tossing an apple core into the waste barrel. "If you chop the intake grate in half with three swords, the emergency pressure alarms will ring through the warden's office before we even get our boots wet."

"Leave the grates to me and Robin," Issei said calmly, his amber eyes glowing with steady confidence. "With internal destruction Ryuo, I can shatter the internal latch mechanisms without cutting the outer bars. We slip in through the drain, secure Ace, and open the cell doors before the warden finishes his lunch."

Franky grinned, pulling the lever that engaged the auxiliary electric thrusters. "SUBMERSIBLE STEALTH MODE... ENGAGE! Taking her right into the pipe, boys! Keep your heads low!"

The Thousand Sunny angled downward, slipping smoothly into the shadow of the giant basalt intake pipe. The ocean fell away, replaced by the dark, echoing cylinder of the drainage shaft as the allied strike force penetrated the deepest, most secure prison in human history.
"""

# -----------------------------------------------------------------------------
# CHAPTER 123: Venom in Level Six of the Great Prison
# -----------------------------------------------------------------------------
chapters[123] = """
The air inside Level Six of Impel Down tasted of stagnant seawater, copper, and rotting iron.

Known throughout the world as the Eternal Hell, the lowest floor of the undersea penitentiary was an endless labyrinth of dripping stone vaults, where the World Government buried criminals whose very names had been erased from historical records. Torches burned with sickly green sulfur flames in rusted iron sconces, casting elongated shadows across rows of reinforced Seastone cages. In the damp cells, legendary outlaws of the old era sat in rags, their hollow eyes staring blankly into the perpetual gloom.

In the center cell, Portgas D. Ace hung suspended by heavy chains anchored to the stone ceiling. His bare torso was covered in drying whip welts and burn marks, his head slumped forward on his chest, dark hair matted with sweat and dried blood.

Every breath was agony, but his mind remained sharp. In the silence of his dark cage, memories of Mt. Colubo kept the cold from freezing his spirit. He remembered stealing sake from Dadan's cupboards, chasing wild boars through the forests with Sabo, and pulling a tearful, bruised seven-year-old Luffy out of tiger pits. He had sworn to protect his little brother no matter the cost, yet here he hung, awaiting the executioner's blade while Luffy sailed free on the surface.

In the neighboring cell, Crocodile sat on a stone slab, a cigar glowing between his lips as he rested his golden hook against his knee. "Looks like your execution escort has arrived, Fire Fist. The big warden himself came down to see you off. Quite the honor for Roger's orphan."

Ace didn't answer. He breathed slowly, saving his remaining strength, refusing to give the former Warlord the satisfaction of a response. Beside Crocodile's cell, Jinbe sat bound in Seastone shackles, his head bowed in quiet prayer for the young commander.

Heavy, wet footsteps echoed down the stone corridor, accompanied by the foul, pungent stench of bubbling acid.

Chief Warden Magellan strode through the iron gateway, his towering horned frame silhouetted against the sulfur lamps. Thick drops of dark purple venom dripped from his shoulders and clawed fingertips, sizzling as they hit the wet stone pavers, dissolving the granite into smoking slag. Behind him marched twenty elite jailers armed with Seastone tridents and repeating rifles.

"Quiet down, Crocodile," Magellan rumbled, his deep, phlegm-heavy voice vibrating through the damp dungeon. "The execution of Portgas D. Ace is a matter of absolute military priority. His escort fleet is waiting at the surface docks. Unlock the cell doors."

A jailer nervously stepped forward with a heavy brass key, his hands trembling as he approached Ace's cell.

Before the key could touch the lock, the heavy iron drainage grate in the center of the corridor floor detonated upward with a sharp, ringing snap.

Iron bolts sheared in half with the sound of cracking bone. The four-ton grate flipped through the air, splashing into the sewer channel, and sixteen figures vaulted out of the steam into the center of the corridor with breathtaking precision.

Luffy's straw hat was pulled low over his eyes, his red vest soaked in sea spray, his boots planting firmly onto the flagstones. Beside him, Zoro, Sanji, Kiba, and Xenovia fanned out in a battle wedge, while Rias and Akeno took up position at the rear to cover the escape route.

"ACE!" Luffy bellowed, his voice echoing off the stone vaults with the force of a thunderclap.

Ace's head snapped up. His bruised, swollen eyes widened in utter disbelief, his jaw dropping as he stared through the iron bars at his little brother. "L-Luffy?! What are you... how did you get down here?!"

Sanji immediately unclipped a brass canteen of fresh spring water from his belt, tossing it through the bars into Ace's lap. "Drink up, Fire Fist. Your little brother hasn't slept in three days just to kick down these doors."

Kiba and Xenovia rested their hands on their hilts, their sharp gazes locking onto the twenty armed jailers. "No one touches the prisoner," Xenovia stated with icy military resolve. "Under the standard of House Gremory, this tribunal is concluded."

Magellan's yellow eyes narrowed with murderous fury. Thick purple slime began boiling along his forearms, bubbling violently in the dim light. "Straw Hat Luffy... And the Gremory peerage from the Kuoh incident. You dared breach the Eternal Hell through the drainage lines?!"

"We aren't just breaching it, warden," Issei said, stepping forward alongside Luffy, his fists coated in the invisible, flowing armor of Advanced Ryuo. "We're taking Ace home."
"""

# -----------------------------------------------------------------------------
# CHAPTER 124: Azure Scales Repel the Hydra's Poison
# -----------------------------------------------------------------------------
chapters[124] = """
Magellan did not waste breath on interrogations. To the Chief Warden of Impel Down, any intruder within the walls of Level Six was already dead under the mandate of Absolute Justice.

"HYDRA!" Magellan roared.

From his back and shoulders, three towering dragons of bubbling purple liquid erupted into the corridor. The acidic venom hissed like a nest of vipers, sending thick fumes of neurotoxic vapor rolling across the floor, melting the stone pavers into bubbling, purple sludge on contact. The three hydra heads lunged simultaneously, jaws gaping wide to engulf the entire allied vanguard in a tidal wave of lethal poison.

"GET BACK!" Ace screamed through his chains, straining against the wall until his wrists bled. "Don't touch it! That venom dissolves flesh in seconds! Even a drop will paralyze your lungs!"

"Stay behind me!" Issei commanded.

Instead of retreating, Issei stepped straight into the path of the center dragon. He planted his right foot into the stone, his eyes turning blazing amber with draconic authority.

*BOOST! BOOST! BOOST!*

The crimson gauntlet on his left arm roared with the ancient voice of Ddraig. *[Partner! Channel the Azure Dragon's celestial breath! A true dragon fears no mortal poison!]*

Inside Issei's spiritual core, the crimson dragon's mana surged into the circulatory channels of his Azure Dragon bloodline. Shimmering, iridescent scales of celestial azure rippled across Issei's skin, coating his chest, arms, throat, and jaw in an impenetrable sheath of dragon-hide. Around the scales, a three-inch barrier of Advanced Ryuo flared into existence—a translucent aura of repelling Haki that pushed the air outward with immovable force.

The three hydra heads struck Issei simultaneously.

A deafening hiss of boiling acid echoed through the vault. The purple poison splashed outward, coating the floor, the walls, and the ceiling, but where it met Issei's body, the venom could not touch his skin. The external Ryuo barrier repelled the liquid like oil on water, while the supernatural elemental resistance of the Azure Dragon neutralized the acidic heat before it could burn a single hair.

Kiba moved swiftly to the left flank, creating a barrier of sacred Ice Swords with Holy Eraser properties that froze the splashing venom pools into harmless violet crystals. Xenovia swung Durandal with two hands, unleashing a gale-force vacuum slash that blew the toxic vapors toward the ventilation shafts, keeping the air breathable for the prisoners.

From behind the ranks, Chopper's jaw hit the floor, his eyes sparkling with absolute medical delirium. "H-He deflected Magellan's neurotoxin with his skin?! That's impossible! That venom has thirty different corrosive enzymes!"

Issei stood completely unharmed in the center of the smoking pool, his amber eyes glowing through the purple steam.

"What?!" Magellan gasped, his yellow eyes bulging in sheer, horrified disbelief. "He... he stood inside the Hydra without burning?! Impossible! No human or devil can survive that concentration of poison!"

"Your venom is dangerous to mortals, warden," Issei said in a calm, cold voice that resonated through the stone corridors. "You rely on fear and biological decay. But dragon scales do not rot from swamp water."

Magellan's face contorted with rage. He dropped to all fours, attempting to merge with the corrosive pool to trigger a secondary wave of venomous tendrils.

Issei took a single, explosive step forward, his boots shattering the stone floor. He closed the twenty-yard distance in an instant, his right fist coated in concentrated Ryuo and crimson dragonic mana.

"DRAGONIC IMPACT!"

Issei drove his palm squarely into Magellan's sternum.

He did not rely on raw brute force. Instead, the flowing Ryuo bypassed Magellan's thick layer of venomous outer slime, transmitting the entire force of the strike directly into the warden's internal organs.

*CRACK!*

A shockwave of expelled air blasted out from Magellan's back, tearing through his black warden coat and blowing the iron doors behind him off their hinges. The seven-foot-tall warden vomited a spray of bile, his eyes rolling back as his towering frame was launched fifty yards down the hallway, skipping across the flagstones like a thrown pebble before crashing into the reinforced bulkheads of the elevator shaft.

Silence descended upon Level Six, broken only by the sound of dripping venom and Crocodile's dry, amused chuckle from his cage.
"""

# -----------------------------------------------------------------------------
# CHAPTER 125: The Empress in the Shadowed Cell
# -----------------------------------------------------------------------------
chapters[125] = """
The smoke from the elevator bulkhead had barely begun to clear when the heavy iron grille of the upper lift ground open with a metallic groan.

Escorted by two vice wardens who were trembling so violently their rifles clattered against their breastplates, a woman stepped out into the dim sulfur light of Level Six. She was draped in a regal purple cheongsam embroidered with golden serpents, her raven-black hair falling past her waist like liquid silk, her face possessing a breathtaking, ethereal beauty that made the hardened pirates in the surrounding cells hold their breath in stunned adoration.

Coiled beside her ankles was Salome, the giant red-and-white sea serpent, its skull resting alertly against her thigh.

Boa Hancock, the Pirate Empress of Amazon Lily and Warlord of the Sea, had arrived.

Her dark eyes swept over the shattered corridor, taking in the unconscious, smoking form of Chief Warden Magellan, the twenty disarmed jailers tied up against the wall, and the group of sixteen intruders standing in front of Ace's cell. In the surrounding cages, old-era pirates were already gripping the bars, drooling uncontrollably and shouting lewd declarations of love at her bare presence.

Across the landing, Sanji's eyes turned into giant red hearts. His cigarette dropped from his slackened jaw, and within two seconds, his entire body began turning to solid grey stone from the waist down purely from catching a glimpse of her profile. "A-A goddess... An angel in silk... My heart belongs to her forever!"

Chopper hurriedly grabbed a bottle of medicinal liniment, rubbing Sanji's petrified knees while yelling at him to breathe. "Sanji! Snap out of it! Don't turn into a garden gnome down here!"

Nico Robin stepped up beside Rias, her reading glasses catching the sulfur torchlight as she calmly inspected the ancient architecture, completely immune to the Warlord's beauty. "Those who construct the thickest walls around themselves often hide the deepest scars, Rias. She carries herself like a cornered monarch who trusts no living soul."

Hancock ignored the lovesick cook and the whispered comments. Her porcelain brow furrowed in haughty, regal displeasure as she surveyed the scene.

"What is the meaning of this vulgar commotion?" Hancock spoke, her voice melodious yet dripping with icy contempt. "I granted the World Government the courtesy of my presence to inspect the prisoner before his execution. Yet I find the floor coated in foul slime and insolent men wandering freely."

She lifted her chin, bending backward so far that she was practically looking at the ceiling, pointing a slender, manicured finger at Issei and Luffy with absolute disdain.

"It matters not who you are," Hancock declared coldly. "Whether you are pirates, rebels, or filthy demons, your existence offends my sight. Men are nothing more than beasts driven by base instincts. And because I am beautiful... the world will forgive whatever I do to you!"

Her hands came together, forming the shape of a heart between her thumbs and index fingers. A radiant beam of pink light gathered between her palms.

"MERO MERO MELLOW!"

A broad beam of heart-shaped pink energy surged down the corridor, washing over the entire allied strike force. The remaining jailers and several chained pirates in the nearby cells immediately gasped in lustful delirium, their bodies hardening instantly into solid grey stone statues.

The pink beam struck Issei directly in the chest.

Issei didn't turn to stone. He didn't even blink.

The dragonic sovereignty of the Azure Dragon and the pure, unwavering devotion he held for Rias Gremory rendered Hancock's charm power completely inert. To Issei, beauty was not an hypnotic weapon to be feared; it was something to be respected with honor and restraint. The pink light washed over his shoulders, dissipating into harmless pink sparks against his azure scales.

Hancock froze. Her arms remained locked in the heart shape, her jaw slowly dropping as she stared at the brown-haired young man who stood completely unaffected by her ultimate technique.

"H-He... he did not turn to stone?!" Hancock whispered, a look of genuine panic breaking through her haughty mask for the first time in her life. "Impossible! No man has ever resisted the Mero Mero beam! Not an admiral, not a king!"

Beside Issei, Rias stepped forward, her arms crossed beneath her chest, her turquoise eyes gleaming with sharp, amused superiority. "My Queen does not fall for cheap parlor tricks, Warlord. You are in the presence of a sovereign dragon whose loyalty cannot be bought or bewitched."
"""

# -----------------------------------------------------------------------------
# CHAPTER 126: Conqueror's Thunder Stuns Five Hundred Guards
# -----------------------------------------------------------------------------
chapters[126] = """
The siren in the upper ceiling began to howl—a frantic, high-pitched mechanical wail that echoed throughout all six levels of Impel Down.

From the northern stairwell, the sound of marching boots grew into a deafening roar. Five hundred elite guards in riot armor, armed with automatic Seastone net launchers and high-caliber rifles, poured onto the landing of Level Six like a grey army. At their head was Vice Warden Hannyabal, swinging his naginata wildly with sweat pouring down his face.

"INTRUDERS! SAVE THE PRISON!" Hannyabal screamed, his voice cracking. "If Magellan dies, I become Chief Warden! But if the prisoners escape, I get sent to the execution block! FIRE THE NETS! TEAR THEM APART!"

In the surrounding cells, the notorious Level Six prisoners watched with hungry grins. Shiliew of the Rain leaned against his cell bars, blowing a ring of dark cigar smoke with a low, appreciative whistle. "Look at those fools charging in blind. They have no idea what kind of monsters just walked through the sewer."

"What an annoying swarm of flies," Zoro muttered, resting his thumbs on the guards of his three blades.

"Wait, Zoro," Issei said calmly, holding up a hand. "Luffy and I will handle this. We don't have time to fight through five hundred men with steel. Ace needs us to clear the path now."

Luffy stepped up beside Issei, his straw hat tilted back, his grin vanishing into an expression of pure, unyielding dominance. Both young men drew in a deep breath in perfect unison, letting their spirits expand across the vaulted chamber.

*THRRRRR-BOOM!*

Two distinct, world-shaking waves of Conqueror's Haki detonated simultaneously into the damp subterranean vault.

From Luffy, the Haki was a fierce, roaring tempest of crimson willpower, crackling with the raw, untamed spirit of the Dawn. From Issei, the Haki was a crushing, golden-blue sovereign pressure, carrying the ancient roar of two Heavenly Dragons that shook the very tectonic plates beneath the ocean floor.

The two Haki waves intertwined, forming thick arcs of black and crimson lightning that tore across the ceiling, shattering every sulfur lamp and cracking the granite arches. The spiritual density was so profound that even the Seastone coating on the cell bars vibrated with high-frequency hums.

The five hundred elite guards never even fired their weapons.

Their eyes rolled white in their sockets simultaneously. Rifles clattered to the floor, nets dropped from limp hands, and all five hundred men collapsed face-first onto the stone flagstones like felled trees. Hannyabal let out a pathetic squeak before his knees buckled, his naginata clattering on the floor as he slumped unconscious over his own weapon.

Within three seconds, the entire northern wing was silent, save for the hum of the dying siren.

In the southern cell, Crocodile exhaled a long stream of smoke, watching the black lightning dissipate with a look of genuine shock on his scarred face. "Conqueror's Haki... Both of them possess it at that density?! This era has gone completely mad."

"Shishishi!" Luffy laughed, stretching his arms. "That saved us some time! Now let's get Ace out of there!"

Jinbe watched in deep, emotional awe from his cell. Issei stepped forward, placing his palm directly against the heavy Seastone lock of Jinbe's chains. A soft pulse of internal Ryuo flowed from Issei's fingertips, shattering the internal tumblers without damaging Jinbe's wrists.

*CLANG.*

The heavy chains fell to the floor. Jinbe stood up to his full height, rubbing his broad webbed wrists, tears welling in the corners of his dark eyes as he bowed low before Issei and Luffy. "Thank you, young sovereigns. Edward Newgate and Portgas D. Ace are brothers to my people. I swear my water and my fists to your cause."

Crocodile dusted the grit from his velvet sleeve, eyeing Issei's hands with cold respect. "Internal destruction... You bypassed the Seastone's exterior density entirely. A handy trick, brat."

Inazuma stepped forward with his oversized steel shears, snipping through the iron cell grates with the effortless grace of tailoring silk. He sliced a broad slab of granite from the corridor floor, folding it upward into a smooth stone staircase that connected Level Six directly to the upper ventilation ducts.

From the shadows of the ventilation shaft, a giant purple afro poked through the ceiling. Emporio Ivankov dropped down with a flurry of winks and flying kicks, followed by fifty armed Newkama fighters. "HEEE-HAW! Straw Hat-boy! We felt that glorious dragon spirit all the way up in Level 5.5! The Newkama Kingdom is ready to break for the daylight! Follow the candy path, boys and girls!"
"""

# -----------------------------------------------------------------------------
# CHAPTER 127: A Chivalrous Hand for the Pirate Empress
# -----------------------------------------------------------------------------
chapters[127] = """
The detonation of dual Conqueror's Haki had not only knocked out the five hundred guards; it had loosened the structural keystones of the centuries-old vaulting above.

A deep, groaning crack tore through the ceiling fifty feet above the landing. A five-ton slab of solid granite, jarred loose by the tectonic vibrations, broke free from the masonry and plunged straight toward the spot where Boa Hancock stood frozen in shock.

Salome let out a hiss of alarm, trying to coil around her mistress, but the falling boulder was too broad to deflect.

Hancock looked up, her violet eyes widening as the shadow of the falling stone engulfed her. For all her strength as a Warlord, she was caught off-balance on the slippery, venom-stained floor, her silk heels sliding on the granite.

In a blur of golden light, Issei crossed the landing.

He didn't draw a weapon. He simply stepped in front of Hancock, planted his feet into the cracked pavers, and threw a clean, rising right uppercut into the center of the falling boulder.

*CRACK-BOOM!*

His bare knuckles, reinforced with internal Ryuo, shattered the five-ton granite slab into millions of harmless pebbles that rained down around them like harmless gravel. Issei stood with his arm extended, his breathing steady, completely shielding the Pirate Empress from a single scratch.

The dust settled softly in the dim corridor.

Issei lowered his hand, turned toward Hancock, and extended his open palm with a warm, respectful smile. "Are you alright, Empress? That was a close call."

Hancock stared at his outstretched hand.

Her mind raced in absolute turmoil. Men had only ever looked upon her with two expressions in her entire life: the disgusting, drooling lust of men blinded by her beauty, or the cruel, sadistic arrogance of the Celestial Dragons who had branded her back with the Hoof of the Soaring Dragon during her childhood in Mary Geoise.

She remembered the dark holding cells of the holy land, weeping as chains bit into her twelve-year-old wrists while cruel masters laughed at her helplessness. She had sworn never to trust a man again—to look down upon the entire world from a pedestal of icy contempt.

Yet looking into Issei's clear, amber eyes, she saw no lust. She saw no arrogance.

Even more striking, as the wind blew past them, Issei deliberately shifted his shoulders, positioning his broad frame to block the line of sight behind her, ensuring that the torn seam along her upper dress did not expose the skin of her back to the gaze of the escaped prisoners. He reached into Chopper's spare medical satchel, pulled out a clean, dark wool cloak, and gently draped it over her shoulders.

"The air is damp down here, Empress," Issei said softly, his voice low and considerate. "Keep this wrapped around you. No one will look upon your back."

Hancock's breath caught in her throat. Her heart stopped, then resumed with the explosive force of a tidal wave. He knew. He had seen the edge of the brand, yet instead of exposing her, mocking her, or using it as leverage, he had shielded her shame with quiet, chivalrous grace.

"Y-You..." Hancock stammered, her voice trembling, a deep, burning heat rising from her chest into her cheeks. "You protected me... and you shielded my secret... without asking for anything?"

"Of course," Issei smiled gently, his voice honest and warm. "You are a queen who carries the burden of protecting your people on Amazon Lily. A warrior who bears that kind of weight deserves respect, not injury. Come on, let me help you up."

Hancock reached out with a trembling hand, her delicate fingers resting against his broad, warm palm. The moment their skin touched, a jolt of pure, sweet electricity surged through her entire body.

Her porcelain skin flushed bright crimson from her chest to the tips of her ears. Her heart began hammering against her ribs with the ferocity of a war drum. Her vision spun with dizzying, euphoric pink clouds, and her knees went completely weak.

Beside her, Salome slid forward along the flagstones, rubbing its scaly red-and-white skull gently against Issei's leather boots, letting out a soft, purring hiss of absolute submission. The giant serpent, known across the Grand Line for its vicious territorial instincts, recognized the scent of the Azure Dragon Emperor and lowered its head in unhesitating deference.

Issei smiled, gently patting Salome between its eyes before offering Hancock his arm. "Easy there, Empress. You're safe now. Let's get to the surface together."

"S-Sovereign..." Hancock whispered, leaning against his side as her haughty mask shattered into a million fragments of pure, helpless adoration. For the first time in sixteen years, the cold dread that had gripped her chest since the slave pits of Mary Geoise was completely gone, replaced by a radiant, all-consuming flame.
"""

# -----------------------------------------------------------------------------
# CHAPTER 128: Hancock's Heart Stolen Forever
# -----------------------------------------------------------------------------
chapters[128] = """
The legendary ailment of the Kuja tribe—the incurable Love Sickness that had claimed the lives of past empresses—struck Boa Hancock with the force of a falling comet.

Her haughty, contemptuous posture dissolved entirely. Her hands came up to clutch her burning cheeks, her long black hair swaying as she swayed on her feet, her dark eyes transforming into swirling pools of starry-eyed devotion.

"Is this... love?" Hancock whispered to the ceiling, tears of pure ecstasy welling in her lashes. "He called me a queen... He held my hand with such tender strength... He draped his cloak over my shoulders to protect my honor! Ah! Mother of Heaven, he must be my destined husband!"

She threw herself forward, wrapping her arms around Issei's waist, burying her face into his chest with a soft, purring sob of utter surrender. "Take me with you, my beloved! Wherever your dragon wings carry you, Hancock shall follow to the ends of the sea!"

Issei blinked, his arms hovering awkwardly in the air as the world's most beautiful woman clung to his shirt like a drowning kitten. "Uh... Empress? We're kind of in the middle of a prison break here..."

From ten feet away, Rias Gremory stood with her arms crossed, one crimson eyebrow arched in regal, razor-sharp amusement.

"My, my," Rias spoke, her voice smooth as silk but carrying a distinct, frosty chill that made Kiba and Sanji take a step backward. "It seems my Queen has an undeniable talent for collecting high-ranking monarchs wherever we travel. First a Phoenix heiress, and now the Pirate Empress of the Calm Belt."

Akeno walked up beside Rias, tapping her chin with a teasing, sultry giggle. "Ufufu... She is quite bold, isn't she, Rias? Clinging to our Issei-kun before we even finish breaking the chains. We may have to teach the lovely Warlord proper household etiquette once we reach the ship."

Hancock's head snapped up, her eyes narrowing as she glared at Rias and Akeno with fierce, possessive jealousy. "Who are you insolent women?! Unhand my husband's presence at once! I am the Empress of Amazon Lily, and his heart belongs to me!"

"Your husband?" Rias smiled, taking a step forward until she was inches from Hancock's face, her turquoise eyes blazing with the ancient authority of House Gremory. "He is the Sovereign of House Gremory, Warlord. I was the one who pulled him from the dirt, and I am the one whose crest he carries. If you wish to stand at his side, you will learn to share his burdens, not cling to him like a helpless child."

The two women locked gazes, an invisible crackle of crimson and pink aura sparking between them in the damp corridor.

Over by the wall, Xenovia and Koneko stood side by side, munching quietly on dry military biscuits from an emergency ration tin, watching the romantic confrontation with completely deadpan expressions.

"She has very high spiritual passion," Xenovia observed, chewing methodically.

"She is annoying," Koneko mumbled, taking another bite.

Meanwhile, Chopper threw a bucket of cold sewer water over Sanji's petrified head, finally causing the stone to crack and free the lovesick cook, who began weeping tears of blood as he saw Hancock hugging Issei. "DAMN YOU, DRAGON BOY! WHY DOES EVERY GORGEOUS WOMAN IN THE WORLD THROW THEMSELVES AT YOUR FEET?!"

Luffy, completely oblivious to the romantic warfare unfolding before him, was busy wrapping his arms around the Seastone locks of Ace's cell. "HEY! QUIT ARGUING OVER ISSEI! HELP ME BREAK THIS CHAIN! IT'S HARDER THAN STEEL!"

Issei gently patted Hancock's shoulder, stepping over to the cell. "Empress, if you truly wish to help, can you help us reach the surface docks? We need to commandeer a Marine battleship to catch the Tarai Current."

Hancock instantly melted, clutching her hands beneath her chin with stars in her eyes. "Anything for you, my beloved! Salome and I will guide you to the government docks and order the gatekeepers to open the Tarai Current!"

Robin stepped over to Issei's side, placing a gentle hand on his arm as she smiled at Hancock with cool, disarming grace. "Her knowledge of the fortress layout will save us at least twenty minutes of fighting, Issei. In exchange, we ensure the World Government never connects her to this rebellion."

Rias exhaled a quiet breath, the tension leaving her shoulders as she nodded to Hancock with regal respect. "A sensible arrangement, Empress. We fight together for now. What happens between you and my Queen after the war... we shall discuss when our heads are still attached."

Hancock tossed her dark hair with a proud sniff, though the faintest trace of respect flickered in her violet eyes. "Agreed, devil woman. But do not think I will concede my husband's heart so easily!"
"""

# -----------------------------------------------------------------------------
# CHAPTER 129: The Commandeered Battleship in the Whirlpool
# -----------------------------------------------------------------------------
chapters[129] = """
The ascent from Level Six to the surface of Impel Down was a whirlwind of shattered gates and flying guards.

With Chief Warden Magellan unconscious and Hannyabal incapacitated, the remaining prison staff were powerless to halt the combined advance of the Straw Hats, the Gremory peerage, Crocodile, Jinbe, Ivankov, and the Pirate Empress. Inazuma's scissor blades cut stone staircases into smooth ramps, while Xenovia and Kiba cleared any lingering resistance with effortless, non-lethal strikes.

When the group reached the beast levels, the awakened Demon Guards—Minotaurus and Minorhinoceros—tried to block the gateway with spiked clubs. But Crocodile unleashed a sweeping desert storm that sucked the moisture from their hooves, while Ivankov blasted them through the iron grates with a roaring Death Wink. Behind them, two hundred escaped prisoners armed with looted clubs and flintlocks cheered wildly, chanting Luffy and Issei's names as they surged up the stone stairs.

When they burst through the grand surface gates onto the outdoor military docks, the bright sea wind and open grey sky hit them like a splash of cold water.

Anchored at the main wharf was a first-rate Marine dreadnought—a two-hundred-foot battleship armed with three tiers of heavy brass cannons, its white hull bearing the seagull crest of the World Government.

"THERE SHE IS!" Franky shouted, pointing his metal arm at the warship. "That beauty can carry three hundred men! And look—the Thousand Sunny is already secured right behind her in the dry dock slip!"

"All hands aboard!" Issei ordered.

The allied strike force swarmed up the gangplank, securing the helm and trimming the towering canvas sails. Jinbe took the giant wooden steering wheel with practiced mastery, while Crocodile leaned against the mainmast, his sand powers drying the salt spray off his velvet coat.

From the dock's control tower, the panicked Marine gatekeeper looked through his binoculars, trembling as he recognized Boa Hancock standing at the battleship's bow.

"L-Lady Hancock?!" the officer stammered through the loudspeaker. "Why are you aboard the captured vessel?! Step away from those criminals!"

Hancock leaned back, looking down her nose at the tower with utter disdain. "Silence, insect! These men are under my royal protection! Open the Gates of Justice to the Tarai Current immediately, or I shall turn your entire garrison into garden ornaments!"

Terrified of the Warlord's wrath and completely unaware of Magellan's defeat below, the gatekeeper pulled the heavy emergency levers.

A mile off the bow, the two-thousand-foot granite monoliths of the Tarai Current gates began to grind open with a deep, echoing rumble. The swirling, circular ocean current—the giant whirlpool highway connecting Impel Down, Enies Lobby, and Marineford—surged into view, pulling the battleship into its violent, rotating slipstream.

"CURRENT ENGAGED!" Jinbe bellowed, his muscles bulging as he held the wheel against the vortex. "The Tarai Current will carry us to Marineford in three hours! But hold tight—the whirlpool pulls with the force of a kraken!"

Franky locked the Sunny's tow cables to the battleship's stern cleats, using the paddle wheels to stabilize their drift against the spinning foam. He kicked open the secondary fuel line on the Sunny's deck, grinning wildly. "COUP DE BURST AIR STABILIZERS... READY! If the vortex tries to drag our stern into the rocks, I'll blow two hundred barrels of compressed air to kick us straight!"

Nami stood beside Jinbe on the bridge, her navigational logs fluttering in the sea spray. "Keep her at fifteen degrees starboard, Jinbe! The outer ring has three dangerous undertows, but if we ride the central crest, the speed will double!"

Usopp leaned over the starboard railing with his binoculars glued to his face, watching the surface mines bounce harmlessly off the battleship's reinforced prow. "Mines at two o'clock! Jinbe, we're clearing them by twenty inches! WAAAAH! MY HEART IS GOING TO JUMP OUT OF MY THROAT!"

Zoro walked up beside Usopp, resting a heavy hand on the sniper's shoulder, his three blades strapped securely to his hip. "Quit shrieking, coward. If a mine drifts close, I'll slice it into scrap before it touches the timber. Focus on keeping your goggles clean."

Beside the capstan, Kiba and Xenovia helped the Newkama sailors secure the spare rigging, tying off heavy hemp ropes with military precision. The entire ship moved as a single, coordinated battle unit.

Behind them, the stone monolith of Impel Down receded into the grey fog of the Calm Belt. The greatest prison break in world history was accomplished. Ahead, on the central hub of the current, lay the execution grounds of Marineford.
"""

# -----------------------------------------------------------------------------
# CHAPTER 130: Roast Meat and Possessive Glances on Deck
# -----------------------------------------------------------------------------
chapters[130] = """
The lower galley of the commandeered Marine warship smelled richly of roasted garlic, smoked pork ribs, and simmering onion stew.

Sanji had raided the Marine officers' cold storage within five minutes of boarding, firing up the six-burner iron stove with a lit cigarette dangling from his lips. Enormous platters of glazed roast ham, crusty sourdough loaves, and bowls of buttered potato mash were carried onto the main deck by Usopp and Chopper, setting off a feral roar of approval from the hungry fighters.

Luffy sat in the center of the quarterdeck, burying his face into a roasted rib the size of a baseball bat, tearing meat off the bone with happy, muffled cheers. "SANJI! THIS MEAT IS THE BEST! MY SOUL IS BACK IN MY RIBS!"

"Chew before you swallow, rubber-brain," Sanji called out, carrying a tray of iced fruit parfaits and delicate lemon tarts toward the quarterdeck lounge. "Here you are, Nami-san, Robin-chan, Rias-sama, Akeno-san! Specially prepared for the lovely ladies of our grand fleet!"

At the starboard table, however, the atmosphere was far more charged than a simple victory feast.

Boa Hancock sat directly beside Issei on the oak bench, leaning so close their shoulders were pressed together. She held a silver fork with a single peeled, crystal-clear grape, her dark eyes shimmering with starry-eyed reverence as she lifted it toward Issei's lips.

"Say 'ah,' my beloved," Hancock murmured softly, her porcelain cheeks glowing pink. "You expended so much sacred dragon strength saving me from the falling stones. Please let Hancock nourish your divine body."

Issei took the grape with an awkward, flustered cough, chewing quickly. "Th-Thanks, Hancock. You really don't have to wait on me like this..."

"Nonsense!" she gasped, clutching her hands against her chest in dramatic swooning ecstasy. "He accepted my fruit! We are practically sharing wedding vows!"

Across the table, Rias Gremory took a slow, deliberate sip of her black tea. Her turquoise eyes were half-lidded, studying the Pirate Empress with the cool, measured calm of a high-class devil queen who had ruled peerages for centuries. She set her porcelain cup down with a sharp, delicate clink that silenced the nearby table.

"You have quite the vivid imagination, Empress," Rias said smoothly, resting her chin on her palm. "In the Underworld, a sovereign's affection is not earned through peeled fruit. It is earned through standing shoulder to shoulder when the sky is falling."

Rias leaned over, casually reaching out to brush a stray crumb from Issei's cheek with her thumb, letting her hand linger against his jaw with possessive, intimate warmth. Issei smiled naturally at her touch, leaning into her palm with familiar, instinctive comfort.

Hancock's fork bent in half with a sharp snap under her grip, her violet eyes narrowing into venomous daggers as she glared at Rias's hand.

Akeno leaned back against the bulkhead, her lips curving into an amused, devilish smirk as she watched the silent battle of royalty. "My, my... The tension between our Crimson Ruin and the Snake Princess is quite breathtaking. Perhaps we should let them cross blades on the deck to settle who pours Issei-kun's tea."

"Akeno, please don't encourage them," Issei sighed, rubbing his temples while Luffy laughed around another mouthful of pork.

Over at the port railing, Zoro sat leaning against a water cask, sharing a bottle of stolen Marine rum with Jinbe. "You fought Whitebeard once, didn't you, fishman?"

"Aye," Jinbe rumbled, taking a long drink. "Five days and five nights on the shores of Fishman Island. His Haki is like the ocean floor during an earthquake. But his body is failing him, Zoro-kun. The illness has eaten away his stamina. That is why the Navy chose this moment to strike."

Over at the bow railing, Robin and Crocodile stood side by side, their eyes locked on the horizon. The grey sky ahead was beginning to darken with thick pillars of black smoke, and the distant, rhythmic boom of heavy naval artillery vibrated through the hull like the heartbeat of an approaching beast.

"Whitebeard has arrived in the bay," Jinbe whispered, his voice trembling with profound emotion. "The tremor in the water... Pops is already striking the waves."

Luffy stood up, wiping the sauce from his chin, his hand going to the Vivre Card in his pocket. The paper was burning brighter now, pulling violently toward the center of the crescent bay.

The current was carrying them into the maw of the crescent bay. In less than an hour, the battle for the era would begin.
"""

if __name__ == '__main__':
    for ch in range(121, 131):
        text = chapters[ch].strip()
        write_chapter(ch, text)
    print("Arc 4 Part 1 (Chapters 121-130) written successfully!")
