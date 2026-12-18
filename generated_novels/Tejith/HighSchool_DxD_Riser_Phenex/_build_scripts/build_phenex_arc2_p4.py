# build_phenex_arc2_p4.py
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

chapters[38] = ("Rias Gremory's Bitter Pride", """# Chapter 38: Rias Gremory's Bitter Pride

The morning sun rose over Kuoh Academy, casting long, sharp shadows across the dew-soaked courtyard.

Inside the third-floor clubroom of the Old Schoolhouse, the mood was as dark as a tomb. Dust motes drifted through the shafts of pale autumn light, settling upon the worn velvet upholstery and stacks of unread occult manuscripts. The mahogany conference table was bare, save for an unfinished pot of cold black tea and a crumpled map of Kuoh's municipal boundary lines. On the mantelpiece, the grandfather clock ticked with loud, mocking precision, each strike marking the relentless erosion of the sixty-day grace period.

Rias Gremory sat at the head of the table, her hands clenched tightly in her lap. Her crimson hair, usually cascading with haughty perfection, hung somewhat disheveled over her shoulders. Dark circles bruised the pale skin beneath her blue-green eyes, betraying a sleepless night spent pacing the floorboards.

Standing across from her was Sona Sitri, flanked by her Queen, Tsubaki Shinra.

Sona wore her immaculate student council uniform, her arms folded across her chest, her dark violet eyes peering through her silver-rimmed spectacles with cold, unyielding scrutiny. She did not raise her voice; her tone was measured, sharp, and laden with the bureaucratic weight of House Sitri.

"The incident at the southern chapel has already been logged by the Underworld boundary observers," Sona stated, tapping a leather-bound administrative ledger against the table. "A four-member Grigori infiltration unit led by Raynare was operating less than three miles from our school gates for nearly a week. They lured an exiled human nun holding a high-tier Sacred Gear, constructed a desecrated ritual circle, and were preparing to extract it on our soil."

Rias flinched, her jaw tightening. "We responded as soon as the tracking wards registered the mana disturbance, Sona. My peerage arrived at the chapel—"

"You arrived forty minutes late, Rias," Sona interrupted, her voice cutting through the excuse like a razor. "By the time your boots crossed the threshold, the ringleader was dead, Dohnaseek was reduced to ash, the remaining two fallen angels were routed, and the human girl was in Riser Phenex's custody. If Riser had not intervened, Raynare would have executed the girl, taken the Twilight Healing, and escaped into the mountains."

"He acted without authorization!" Rias protested, her face flushing with indignant color as she slammed a palm onto the table. "Kuoh is Gremory territory! He bypassed our chain of command, violated boundary protocols, and humiliated us in front of a stray human!"

"He cleaned up your failure," Sona replied coldly, her gaze unflinching. "The Underworld Council does not award territory to spoiled children who pout about jurisdictional etiquette while foreign spies butcher mortals in their backyards. Riser acted within the ancient Right of Noble Defense. He detected a lethal threat to his household and eliminated it with surgical efficiency. Sairorg Bael or Seekvaira Agares would have done the exact same thing."

Tsubaki Shinra stepped forward, placing a set of photographs on the table. They depicted the charred nave of the chapel, the cleanly severed wing of Kalawarner, and the circular burn pattern on the altar where Raynare had been turned to ash.

"Our reconnaissance familiars analyzed the residue," Tsubaki reported, her voice clinical and detached. "There was no uncontrolled mana leakage. The heat was contained to within three inches of each target. The weapon that severed the fallen angel's wing was a high-density basalt alloy capable of nullifying holy radiation. And Dohnaseek's light javelin was absorbed directly into Lord Riser's body without causing cellular breakdown."

Koneko Toujou, sitting on the windowsill nibbling a chocolate bar, looked up with narrowed golden eyes. "He didn't smell like a normal devil. The heat was dense... like the core of an active volcano."

Sona adjusted her glasses, her gaze softening slightly with genuine, pragmatic concern for her childhood friend.

"Rias... look at your situation objectively. Riser Phenex is not the arrogant, drunken playboy you remember from the family banquets. In the three weeks since he arrived in Kuoh, he has established four fortified supply houses, trained his retainers in volcanic combat, eliminated two high-tier threats without taking a scratch, and secured a world-class healer for his household. What has your peerage accomplished?"

Rias opened her mouth to argue, but no words came out. The bitter truth choked her throat. She had spent the last two weeks complaining about forced marriages, running minor errands for mortal clients, and letting Issei fumble through basic physical conditioning.

Behind her, Akeno stood in silence, her violet eyes lowered toward the floorboards. In her pocket, her fingers lightly brushed the fabric of her skirt where she had felt the warmth of Riser's diagnostic words days earlier. She remembered what Riser had told her: *Accept both halves of your soul, or remain a broken priestess playing dress-up in an old schoolhouse.* 

Akeno knew Sona was right. While House Gremory had been bickering over school clubs and romantic grievances, House Phenex had been operating like an elite military legion preparing for war.

"The sixty-day grace period is nearing its end," Sona said, turning toward the doorway. "In less than three weeks, you will enter the arena. If you step onto that battlefield relying on Issei's raw dragon tantrums and Kiba's pride, Riser will dismantle your peerage in ten minutes. Fix your discipline, Rias. Because your fiancé is no longer playing games."

Sona walked out, her boots clicking in steady cadence down the wooden stairs, followed closely by Tsubaki.

Rias remained seated at the table, staring at the closed door. She stood up and walked slowly to the bay window, looking out over the autumn trees toward the eastern ridge where the Phenex estate sat perched.

"Akeno," Rias whispered, her voice cracking with suppressed tears. "Is he really that strong now? When we were children, he could barely maintain his wings for ten minutes without panting."

Akeno stepped up beside her King, setting a fresh cup of hot chamomile tea on the windowsill. Her violet eyes were grave. "He didn't use his wings at the chapel, Rias. He caught a holy spear with his bare skin and compressed it into fuel. If we stay in this schoolroom doing basic drills, we will lose. We need to take Issei and Kiba to the mountains. We need to push them until they bleed."

Rias gripped the windowsill until the old painted wood creaked beneath her fingers. "Pack the gear, Akeno. We move to the Gremory mountain retreat tonight. I will not kneel to him in the arena."

The resolve was fierce, but in the quiet corners of her heart, the shadow of Riser's calm amber eyes refused to fade.""")

chapters[39] = ("Issei Hyoudou's Clenched Fist", """# Chapter 39: Issei Hyoudou's Clenched Fist

Dawn broke over the riverside park in Kuoh, painting the muddy waters of the river in shades of dull orange and grey.

A lone figure sprinted along the gravel embankment, his sneakers kicking up wet pebbles with frantic, uneven rhythm. Issei Hyoudou was soaked in sweat, his academy gym shirt clinging to his chest, his breath coming in ragged, burning wheezes. He had been running since five in the morning, pushing his mortal muscles until his calves cramped and his lungs felt as though they were filled with crushed glass.

"Damn it! Damn it all!" he roared, skidding to a halt on the grassy riverbank.

He drove his left fist into the trunk of a broad willow tree. 

*Thud.*

The impact tore the bark, but the shockwave traveled up his forearm, sending a sharp jolt of pain through his elbow. He fell to his knees in the mud, panting, staring down at his bruised, bleeding knuckles.

"Why am I so weak?!" Issei yelled at the murky water, tears of bitter frustration stinging his eyes. "I'm the Red Dragon Emperor! I'm supposed to be a hero... but when it mattered, I couldn't do a damn thing!"

Within the depths of his soul, a deep, rumbling draconic voice echoed—Ddraig, the Welsh Dragon, stirring from his slumber within the Sacred Gear.

*You rely on emotion instead of foundation, partner,* Ddraig spoke, his tone heavy with ancient, weary disappointment. *You scream like a spoiled hatchling, yet your body cannot even endure two consecutive multipliers. A dragon's strength is not a magic trick; it is an anvil. If the vessel is made of cracked clay, the fire will simply shatter it.*

"Shut up!" Issei choked out, slamming his palms into the mud. "You think I don't know that?! I saw her! I saw Asia!"

Every time he closed his eyes, the memory of last night tore through his pride like a serrated knife. He had sprinted across the city, desperate to rescue Asia Argento from the fallen angels, dreaming of being her savior and carrying her home to the clubhouse. 

Instead, he had arrived to find Asia wrapped comfortably in Riser's warm camel coat, holding the blonde nobleman's hand with complete, unshakeable trust. And when Issei had shouted at Riser, Asia herself had gently defended the Phenex King, choosing to leave with House Phenex of her own free will. The look in her green eyes hadn't been fear; it had been peace.

"You're punching the bark with your wrist bent, Issei. That's a good way to break your carpals."

Issei snapped his head around.

Kiba Yuuto stood ten paces away on the gravel path, dressed in a grey training sweater, a wooden bokken resting easily across his shoulders. His blond hair was ruffled by the morning breeze, his handsome face calm but unusually somber.

"Kiba..." Issei muttered, wiping the sweat and mud from his brow with his dirty sleeve. "Did the President send you to drag me back to class?"

"No," Kiba replied softly, walking over and leaning against the willow trunk. "I saw you leave the estate before sunrise. I figured you'd be here."

Issei looked down at his left hand. With a surge of unfocused willpower, he summoned the *Boosted Gear*. The crimson dragon gauntlet manifested over his forearm, the green jewel at its center pulsing with a dull, erratic emerald light.

*Boost!*

The mechanical dragon voice echoed across the riverbank, doubling his muscular output. But within ten seconds, Issei's arm began to tremble under the strain. The foreign dragon mana flooded his mortal meridians unevenly, sending sharp, burning cramps through his bicep.

"I can barely hold two boosts before my arm feels like it's going to tear off," Issei muttered, clenching his gauntleted fist until the metal groaned. "And Riser... that bastard caught a holy light spear with his bare hand and ate it like breakfast. He didn't even use a weapon! How are we supposed to beat someone like that in twenty days?!"

Kiba looked out across the river, his blue eyes growing distant and cold. 

"Riser Phenex is a pure-blooded high noble from one of the oldest Pillar clans," Kiba said quietly. "He was born with regenerative immortality, centuries of clan combat archives, and retainers who have trained together since childhood. But that's not why he's terrifying right now."

Kiba reached down, drawing a silver training blade from his hip scabbard, inspecting the edge.

"What makes him terrifying is that he isn't relying on his bloodline anymore. Karlamine's rapier cut through a second-tier stray's carapace and severed a fallen angel's wing in single strokes. That wasn't just noble arrogance; that was brutal, disciplined swordsmanship honed through hundreds of hours of ruthless drilling. In my past... during the Holy Sword Project... I saw many men who thought their birthright made them invincible. They all died. The only ones who survived were the ones who turned their bodies into iron."

Kiba swung his sword in three crisp, whistling arcs that split the morning mist.

"Karlamine's new rapier carries holy ash. She can cut through holy barriers, and she can cut through dragon scales. If you rush in blindly, she will take your head before you can shout a third boost."

Kiba turned his gaze back to Issei, his voice firm and steady.

"In the supernatural world, Issei, wishes and righteous anger mean nothing without the strength to enforce them. If you want to protect Rias's freedom, and if you ever want Asia to look at you with respect, you have to stop fighting like an angry street brawler. Drop and give me five hundred pushups. We hold the first boost for every single repetition. If your muscles tear, let them heal stronger."

Issei stared at his crimson gauntlet. The green jewel pulsed once more, echoing Ddraig's approving growl within his spirit.

He dropped onto the damp grass, planted his palms into the gravel, and looked up at Kiba with raw, unyielding grit.

"One!" Issei bellowed, lowering his chest to the earth as the green jewel flared bright emerald. "Two! Three! I will not lose to that peacock! I'm going to tear his wings off!""")

chapters[40] = ("A Blade Forged in Holy Ash", """# Chapter 40: A Blade Forged in Holy Ash

Deep beneath the Phenex estate on Kuoh's eastern ridge, the subterranean vault hummed with intense, rhythmic heat.

The chamber had been hollowed out from solid granite bedrock, thirty feet below the foundation. The walls were lined with interlocking slabs of dark Underworld basalt, inscribed with complex thermal-containment runes that glowed with a dull, steady orange luminescence. At the center of the room stood an ancient anvil carved from a single block of volcanic meteoric iron, surrounded by ceramic crucibles, quenching vats of mountain spring water, and racks of specialized blacksmithing hammers.

At the forge hearth stood Riser Phenex.

He had stripped off his tailored coat, wearing only a sleeveless black training tunic and heavy leather smithing trousers. His broad shoulders and muscular arms glistened with light perspiration, the golden veins of his mana circuits pulsing beneath his fair skin like molten gold.

Beside him stood Ravel, holding a brass tray containing the crystal vial of purified *Fallen Ash* harvested from Raynare's dissolved soul, along with three ingots of refined Underworld basalt. She held a bound parchment journal, recording the furnace temperatures and alchemical proportions with scholarly precision.

"Temperature of the hearth has reached two thousand eight hundred degrees," Ravel reported, her voice precise and focused as she monitored an alchemical thermometer. "The basalt ingots have entered the plastic phase. The lattice structure is ready for alloy impregnation. Brother, are you certain the holy particles won't destabilize the demonic core?"

"They would destabilize a conventional forge," Riser replied, his eyes never leaving the glowing hearth. "Traditional devils view holy energy as a poison to be avoided. But in the grand scheme of creation, holy light and demonic fire are merely different octaves of the same cosmic vibration. The Nirvana Crucible does not fear polarity; it consumes it."

Riser nodded. "Unseal the ash, Ravel."

Ravel carefully unscrewed the brass stopper. The silver-white powder inside shimmered with a soft, dual luminescence—faint holy light intertwined with the residual heat of the Ancestral Flame.

Within Riser's chest, the *Nirvana Crucible* began its rhythmic, deliberate rotation.

Riser raised his right hand over the crucible. He did not use mundane fire; he summoned the pure, golden flame of the Ancestral Phenex, channeling it through his palm into the glowing molten basalt. The liquid stone bubbled and churned, glowing with an intense orange-red radiance.

With his left hand, Riser took the vial and poured the glowing silver ash directly into the molten pool.

*Hiss!*

A blinding flash of silver-gold radiance illuminated the vault walls. Normally, introducing holy particles to demonic stone would cause a violent, volatile detonation—the opposing spiritual polarities would tear the material apart at the atomic level. 

But Riser's Nirvana Crucible acted as the supreme metaphysical harmonizer. Channeling the second slot—Energy and Heat Absorption—Riser compressed the conflicting frequencies, stripping away the hostile polarity and forcing the divine silver light to bind directly into the basalt's crystalline matrix. The silver ash dissolved into the liquid stone, turning the bubbling pool into a mesmerizing, iridescent alloy of dark charcoal and radiant gold.

*Solar Basalt.* An impossible composite metal that carried both the thermal density of the Underworld and the piercing resonance of holy light.

Riser seized a long pair of forged iron tongs, lifting the glowing ingot from the hearth and placing it squarely upon the meteoric anvil.

He raised a heavy, four-pound forging hammer in his right hand.

*Clang!*

The hammer struck the glowing metal with ringing authority. A shower of golden sparks cascaded across the stone floor, hissing as they met the basalt paving.

*Clang! Clang! Clang!*

Riser worked with steady, rhythmic perfection. He was not merely shaping metal; he was hammering his own spiritual intent into the blade. With every strike, he channeled thin pulses of Phenex mana into the core of the steel, aligning the crystalline grains, driving out air pockets, and drawing the slender profile of a noble dueling rapier from the raw billet.

Karlamine stood near the doorway, watching the forging with breathless, reverent stillness. Her grey eyes were fixed upon Riser's powerful, rhythmic movements, her heart beating in unison with the strike of the hammer. She knew what he was creating—not a decorative showpiece for an aristocrat's wall, but a lethal, balanced instrument of war designed specifically for her hands.

Beside her, Siris leaned against the doorframe, crossing her thick arms with an appreciative nod. "The King has the arms of a master armorer. In my old clan, only the senior dwarf elders could hammer meteoric iron without cracking the fuller. Look at that bevel—it's straight as a laser."

For three continuous hours, the rhythmic chime of hammer against anvil echoed through the underground chamber.

As the sun reached its zenith above the earth, Riser delivered the final tapering strike along the blade's fuller. He lifted the glowing rapier with his tongs, inspecting its straightness against the firelight.

"The geometry is flawless," Riser murmured. "Karlamine. Step forward."

Karlamine crossed the chamber with disciplined steps, coming to a halt beside the quenching vat.

"Take the tongs," Riser commanded softly, handing the forged grip to his Knight. "The blade was forged in your King's flame. Now quench it with your own breath."

Karlamine took the tongs, her hands steady, and plunged the red-hot rapier into the cool mountain spring water.

*Sssssssss!*

A thick, aromatic cloud of white steam erupted from the vat, carrying the sweet scent of cedar, pine, and purified light. The water churned and boiled, and when Karlamine drew the blade out into the air, the dark steel hummed with a quiet, terrifying beauty.

The rapier was sleek, dark charcoal-grey like volcanic glass, but running down the center of its blade was a hairline fracture of pure, luminous silver-gold that pulsed with soft, rhythmic life.

"The Solar Edge," Riser said, his amber eyes glowing with satisfaction. "A blade born to cut through holy shields and dragon scales alike."

Ravel finished dipping her silver quill into the inkwell, recording the final quenching temperature in the leather-bound Phenex grimoire. Her blue eyes sparkled behind her spectacles with profound intellectual satisfaction. "The crystallization is permanent, Brother. By harmonizing holy ash with volcanic basalt through the Crucible's second slot, you have effectively solved the ancient thermal degradation problem of Underworld metallurgy. If this technique were presented to the Council of Elders, it would rewrite four thousand years of demonic craft archives."

"The Council would spend three decades debating protocol and patent taxes," Riser replied calmly, taking a clean linen cloth to wipe the forge dust from his forearms. "For now, the Solar Edge belongs exclusively to House Phenex. Let our enemies wonder how cold volcanic stone can cut through light."

Karlamine sheathed the rapier in its polished leather scabbard, pressing the weapon against her chest as if it were a sacred relic. "I will not fail you, my King."

"I know you won't," Riser murmured. "Rest now. Tomorrow, the crucible opens for the entire Underworld.""")

chapters[41] = ("Karlamine's Solar Edge", """# Chapter 41: Karlamine's Solar Edge

The underground sparring vault was silent save for the quiet breathing of the Phenex vanguard.

Karlamine stood at the center of the basalt floor, holding the newly forged *Solar Edge* in a low, diagonal guard. The balance was sublime; the center of gravity sat precisely two finger-widths ahead of the circular silver guard, making the three-foot rapier feel as weightless as a feather in her gloved hand. The dark volcanic steel drank the ambient lantern light, while the hairline silver-gold vein along its fuller hummed with a soft, steady vibration that resonated directly with the Evil Piece inside her chest.

Across the room, Siris rolled her shoulders, adjusting the straps of her heavy plate armor before planting her broad meteoric iron greatsword into the flagstones.

"Don't hold back, Karlamine," Siris grunted, her gruff voice carrying a broad, eager grin. "Let's see if Lord Riser's fancy new metal can dent six hundred pounds of Underworld iron."

"Prepare yourself, Siris," Karlamine warned softly.

She didn't take a running start. With a sharp snap of her ankles, Karlamine vanished.

She moved with terrifying linear speed, closing the twenty-pace distance in less than half a heartbeat. Her silver boots glided over the basalt without making a sound, her body low and centered like an arrow released from a high-tension bow.

Siris's eyes widened. She reacted purely on warrior instinct, swinging her broad greatsword in an upward sweeping parry to intercept the thrust.

*Ting!*

The collision produced no deafening crash. Instead, a clean, harmonic chime resonated through the vault. 

The moment the *Solar Edge* contacted the heavy meteoric iron, the hairline vein of Fallen Ash flared with intense, compressed heat. The dark rapier didn't bounce off the heavier weapon; its sharp point slid smoothly along the greatsword's bevel, shaving a curling ribbon of cold iron from Siris's blade as if it were soft pine.

Before Siris could recover her leverage, Karlamine shifted her wrist three degrees.

The tip of the rapier bypassed Siris's guard, stopping with millimeter precision one millimeter away from the exposed leather collar at Siris's throat. The air around the blade's tip was so hot that Siris's blonde bangs singed instantly, curling into fragrant ash.

Silence settled over the vault.

Siris blinked, slowly lowering her greatsword, staring at the cleanly shaved groove in her weapon's edge with absolute, dumbfounded respect. "Holy Satans... it cut through meteoric iron like butter. If that had been my throat, my head would be on the floor."

"The blade's surface friction is near zero," Karlamine observed, inspecting the edge with clinical calm. "When demonic mana is channeled through the hilt, the silver-gold core creates a micro-frequency vibration that destabilizes dense matter on contact."

On the upper platform, Marion and Burent stepped forward with their long-range elemental cannons.

"Try our barrage, Karlamine!" Marion called out. "Incoming freeze round!"

Marion fired a high-density crystalline ice lance that shrieked across the vault. Simultaneously, Burent launched a compressed fireball. Karlamine didn't flinch. She pivoted on her heel, her rapier drawing a clean cross in the air. 

*Hiss! Crack!*

The ice lance shattered into warm steam upon touching the silver-gold fuller, while the fireball was absorbed directly into the blade's thermal channel and extinguished in a puff of grey ash. The retainers gasped in amazement; the weapon neutralized elemental attacks effortlessly.

Karlamine withdrew the blade with a fluid, backwards snap of her wrist, executing a crisp duelist's salute before sheathing the rapier in its black scabbard. 

She turned toward the raised dais where Riser sat observing the bout, flanked by Ravel and Asia Argento.

Asia stood quietly beside Ravel, wearing a modest, high-collared dress of dark green linen that Ravel had tailored for her. The exhausted, terrified look that had haunted the young nun's face had completely vanished, replaced by a calm, healthy glow. Over the past two days in the estate, she had found genuine peace, spending her mornings tending the estate's greenhouse and her afternoons learning the geography of the Underworld from Ravel.

Seeing the sparring conclude, Asia hurried down the stone steps carrying a silver tray with clean linen towels and cups of warm honey water.

"Lady Karlamine, Lady Siris, please drink," Asia said gently, bowing with sweet humility. "You worked so hard. Your muscles must be fatigued."

Siris laughed heartily, accepting a cup and draining it in one gulp. "Thank you, little sister. Your honey water tastes a hundred times better than the bitter rations we had in the caldera."

Karlamine accepted a towel, dabbing the light sheen of sweat from her neck. She turned toward Riser, dropping smoothly onto one knee, resting the hilt of the *Solar Edge* across both palms.

"My King," Karlamine spoke, her voice thick with unwavering devotion. "This blade is greater than any weapon forged by the master smiths of House Phenex. It absorbs holy resonance, amplifies my thrusts, and cuts through enchanted steel without resistance. With this sword, I will lay the heads of Rias Gremory's Knights at your feet."

Riser rose from his seat, walking down the steps to stand before his Knight. He looked down at her with calm, steady pride.

"Rise, Karlamine," Riser said, placing a hand on her armored shoulder. "The blade is merely a tool. It is your discipline, your unyielding heart, and your loyalty that make it lethal. When we enter the arena, you will not fight for cruelty or revenge. You will fight to demonstrate what a true peerage looks like."

"Yes, my lord!" Karlamine responded, rising to her feet, her grey eyes burning with pure, resolute conviction.

Ravel stepped up beside Riser, holding a leather-bound communication crystal. "Brother. A priority message just arrived from the Underworld Game Commission."

Riser turned his amber eyes toward his sister. "Speak."

"The sixty-day grace period expires at midnight tomorrow," Ravel said, her voice sharp and formal. "The battlefield coordinates have been finalized. The arena will be a spatial replica of Kuoh Academy. And the Four Great Satans have officially accepted invitations to spectate."

Riser smiled—a cold, serene, and confident smile that illuminated his golden features.

"Splendid," Riser murmured, looking toward the ceiling of the vault. "Let the Satans watch. Tomorrow night, the world learns that House Phenex does not bow to destiny.""")

chapters[42] = ("The Eve of Sixty Days", """# Chapter 42: The Eve of Sixty Days

Twilight descended upon the town of Kuoh like a curtain of deep indigo and gold.

On the manicured lawn of the Phenex estate atop the eastern ridge, the evening wind carried the crisp, cold scent of late autumn. Below in the valley, the streetlights of Kuoh Town flickered to life one by one, tracing glowing lines through the quiet neighborhoods. The distant hum of commuter trains resonated faintly against the hills, a peaceful reminder of the mortal world continuing its oblivious routines.

On the stone terrace overlooking the valley, the entire Phenex retinue was assembled in full battle readiness.

Karlamine stood at the front of the formation, wearing her silver-trimmed black officer's uniform, the *Solar Edge* resting securely at her left hip. Beside her stood Siris, her broad meteoric iron greatsword strapped across her back, her plate armor polished to a dark mirror finish. 

Behind them stood the twin Pawns, Ile and Nel, holding their refined spinning sawblades with calm, steady grips. Next to them stood Marion and Burent, their long-range elemental cannons slung across their shoulders, their ammunition belts checked and double-checked. The remaining retainers stood in immaculate rows, their posture rigid, their eyes focused with the quiet confidence of soldiers who had survived the fires of the caldera. Exactly fifteen retainers—the full, uncompromised complement of an ancient Pillar King: one Queen, two Rooks, two Knights, two Bishops (including Ravel holding the tactical seal), and eight Pawns.

At the side of the terrace stood Asia Argento, holding a small wooden prayer cross in her hands. She looked upon the gathered devils not with fear, but with profound affection. For sixty days, this household had sheltered her, fed her, and treated her with dignity when the Church had condemned her to die. 

She stepped toward Riser, bowing her head gently. "Lord Riser... I will pray for your safe return. May the light protect you and your family."

Riser looked down at the gentle blonde girl, a rare, soft smile touching his lips. "Devils do not need prayers, Asia. But your goodwill is an armor in itself. Stay inside the inner ward with the household staff until the broadcast ends."

"I will," Asia whispered, her emerald eyes bright with faith.

Riser turned to face his sister, Ravel, who stood at his right side holding the strategic deployment ledger.

"Status of the spatial anchor?" Riser asked.

"Fully synchronized with the Game Commission's trans-dimensional relay," Ravel answered crisply, adjusting her gold-rimmed spectacles. "The arena is an exact dimensional duplicate of Kuoh Academy, set during a cloudy night. Weather conditions are neutral. Environmental destructibility is rated at Class-A."

She glanced up at her brother, her sharp blue eyes shining with quiet anticipation.

"Lord Sirzechs Lucifer and Father have already entered the VIP observation box at the Underworld stadium. Lord Michael of Heaven has dispatched an archangel observer, and Governor Azazel of Grigori has reportedly tuned into the secure broadcast. The entire supernatural world is watching this match, Brother. They believe Rias Gremory will pull off a heroic upset with her Red Dragon Emperor."

"Let them watch," Riser said, his baritone voice smooth and untroubled as he adjusted the silver cufflinks of his tailored black combat coat. "A dragon without discipline is merely a lizard with loud lungs. Rias believed sixty days would grant her a miracle. Tomorrow, she learns that miracles are forged in iron, not wished for in schoolrooms."

Suddenly, the air in the center of the terrace grew cold.

A radiant silver magic circle, emblazoned with the crest of House Gremory and the seal of the Lucifer administration, expanded across the stone flagstones. 

From the pillar of silver light stepped Grayfia Lucifuge.

The silver-haired maid stood with immaculate grace, her dark-blue maid uniform pressed without a single wrinkle, her crimson eyes scanning the assembled Phenex peerage with cool, professional appraisal. When her gaze swept over Karlamine's dark rapier and the disciplined formation of the Pawns, a subtle, almost imperceptible flicker of surprise crossed her stoic features. She had expected an unruly harem of spoiled playthings; instead, she was looking at a battle-hardened vanguard.

She performed a formal, flawless curtsy before Riser.

"Lord Riser Phenex," Grayfia spoke, her voice clear, melodious, and carrying the absolute authority of the Underworld Leviathan. "The sixty-day grace period granted by the House of Gremory has reached its conclusion. Both Kings have fulfilled their preliminary territorial obligations."

She raised her right hand, holding a sealed parchment stamped with the wax seal of the Rating Game Commission.

"The Rating Game between the Gremory Peerage and the Phenex Peerage will commence in precisely thirty minutes within the isolated dimensional replica of Kuoh Academy. As the official arbiter appointed by the Four Great Satans, I have arrived to escort your household to the staging chamber."

Grayfia paused, her crimson eyes lingering on Riser with subtle respect. "The High King, your father, has placed a five-hundred-thousand devil-coin wager on a complete tactical sweep. Meanwhile, Lord Sirzechs has personally guaranteed that all spatial damage will be absorbed by the Leviathan field. The entire Underworld nobility is gathered in the stadium, expecting a spectacle of ancient bloodlines."

"Sirzechs loves his theatrics," Riser replied, his baritone voice smooth and untroubled. "He hopes his sister's newly awakened dragon will deliver an inspiring fairy tale. But war is not written in poems, Lady Grayfia. It is written in blood, steel, and discipline."

Riser turned to look at his fifteen retainers standing in absolute stillness behind him. Karlamine held her chin high, Siris rested her hands upon her greatsword hilt, Ravel adjusted her spectacles with a sharp smile, and the Pawns stood like an unmovable wall of iron.

"Retainers of House Phenex," Riser spoke, his voice carrying the deep, resonant authority of an immortal King. "For sixty days, you have bled in the caldera. You have remade your bodies, shattered your limits, and forged your weapons in ancestral ash. Tonight, you do not fight to defend an engagement contract. You fight to announce the rebirth of House Phenex to the Three Factions."

"For the Phenex!" the fifteen retainers answered in unison, their voices thundering across the autumn hills like a coordinated war chant.

Riser stepped forward, stopping three paces from the Queen of Queens. He held his head high, his amber eyes burning with the majestic, unyielding pride of the Ancestral Phenex.

"We are ready, Lady Grayfia," Riser answered, his voice ringing across the ridge like a bronze bell. "Open the gate."

Grayfia bowed once more, extending her hands outward. The silver magic circle beneath their feet expanded, engulfing the entire terrace in a blinding cascade of trans-dimensional light.

The sixty days of preparation were over. 

The arena awaited, and House Phenex stepped into the fire to claim their destiny.""")

print("Writing chapters 38 to 42...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    words = len(content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

# Audit
print("\nAuditing chapters 38 to 42...")
audit_failed = False
for num in range(38, 43):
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
    print("\nSUCCESS: All chapters 38 to 42 meet strict word count and quality requirements!")
