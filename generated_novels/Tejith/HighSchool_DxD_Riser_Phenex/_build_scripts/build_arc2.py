# build_arc2.py
import os, sys
sys.path.insert(0, r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex")
from engine_phenex import write_chapter

ch = {}

ch[21] = """
The western estate in Kuoh sat high above the town, surrounded by tall stone walls and a screen of dense evergreens.

Inside the two-story salon, the scent of fresh tatami blended with polished oak floorboards. High arched glass windows faced eastward, framing the morning skyline of Kuoh Town and the commuter train winding through the valley below.

Yubelluna stood by the stone fireplace, adjusting the defensive array that anchored the estate's boundary wards. Her silver-needled hair caught the pale morning light as she drew a rune of suppression in the air with her staff.

"The perimeter is sealed, Lord Riser," she reported, turning to face him. "The local ley lines are tied into the cellar hearth. Any supernatural entity crossing within fifty paces of the outer wall will trigger an alarm."

Riser sat in an armchair of dark green leather, reviewing a town map spread across a low tea table. "Keep the detection field passive. We do not want Sona Sitri thinking we are fortifying an invasion post."

Karlamine stepped into the room, wearing a tailored black skirt and white collared shirt that conformed to local high school dress codes, though her posture remained stiff as a drawn blade. "The vehicle is ready, my lord. The Sitri council office expects us in twenty minutes."

Riser stood up, fastening the top button of his tailored blazer. The black and gold crest of Kuoh Academy rested over his left breast. He looked out the window toward the academy towers, his amber eyes calm and unhurried.

"Let us see how the Student Council President runs her territory," Riser said.
"""

ch[22] = """
The Student Council room in Kuoh Academy was quiet, smelling of green tea, freshly printed paper, and cedar bookshelves.

Behind a wide mahogany desk sat Sona Sitri, dressed in the school's standard female uniform with her glasses gleaming under the fluorescent lights. Her short black hair framed a calm, calculating expression that belonged to an experienced high-class devil heiress. Beside her stood Tsubaki Shinra, her Queen, holding a clipboard with quiet, watchful discipline.

The door opened with a measured knock.

Riser walked in, flanked by Yubelluna. He carried himself with effortless noble grace, his sun-colored hair catching the office lights as he dipped his head in polite greeting.

"President Sitri," Riser said smoothly. "I appreciate you receiving me on short notice."

Sona set her fountain pen down on a ceramic rest, gesturing toward the leather chairs opposite her desk. "Lord Riser. Welcome to Kuoh Town. I received the formal notification from the Lucifer Palace yesterday evening. I confess, when Lord Lucifer signed your transfer petition, my council was quite surprised."

Riser took a seat, crossing one leg casually over the other. "Surprised that House Phenex values etiquette? Or surprised that I am not banging on Rias's door with a carriage?"

Tsubaki's eyebrows twitched, while Sona allowed herself a very faint, dry smile.

"Both, to be frank," Sona admitted, pouring two porcelain cups of green tea. "The rumors from Lilith painted a rather different portrait of you. Yet here you are, enrolled as a visiting third-year, observing the peace accords."

"Rumors are usually written by people who lack the courage to speak to your face," Riser replied, taking the cup with a steady hand. "I came to inspect the territory, not to pick petty brawls in the schoolyard."
"""

ch[23] = """
Sona observed Riser over the rim of her teacup, her sharp eyes taking in every detail of his posture.

There was no fidgeting, no obnoxious bragging, and none of the loud, overbearing posturing that Rias had warned her about. Riser sat with the quiet, unshakeable balance of an experienced devil who had seen real combat and understood the value of diplomatic restraint.

"Rias has gathered a rather unconventional peerage in the old schoolhouse," Sona said carefully, placing her cup back onto the saucer. "A runaway reincarnated nun, a survivor of the Holy Sword project, a young nekomata, and an unawakened human who carries the Boosted Gear. She believes she can forge them into a competitive unit before the sixty days expire."

"A dragon wielder with no basic footwork is merely an expensive target dummy," Riser remarked with a dry chuckle. "And four traumatized children do not make an army. Rias is letting her romantic ideals cloud her tactical reality."

Sona inclined her head slightly. "You sound confident of your victory."

"I am realistic about my preparation," Riser corrected. "I gave her two months so that when she falls, the Seventy-Two Pillars will know she fell to superior discipline, not bad timing. But while I am here in Kuoh, President Sitri, you have my word: House Phenex will respect your administrative laws. If my retainers need to draw steel against strays, we will coordinate through your council."

Sona's expression softened into genuine respect. She reached across the desk and offered her hand.

"That is more courtesy than I usually receive from noble heirs, Lord Riser. Let us maintain this standard."

Riser took her hand with a brief, firm clasp. "A pleasure doing business with you, Sona."
"""

ch[24] = """
The central courtyard of Kuoh Academy was bustling with students moving between the main building and the athletic fields.

When Riser stepped out into the midday autumn air, the chatter along the stone walkways noticeably dropped in volume. He walked with his hands in his blazer pockets, his golden hair catching the sunlight, carrying a natural presence that drew every eye.

Female students in pleated skirts clustered by the bicycle racks, whispering behind notebooks and blushing as he passed. Male students glanced sideways, intimidated by his tall, aristocratic posture and the sharp, amber focus of his eyes.

Beside him, Karlamine walked half a pace behind his right shoulder, her sharp grey eyes cataloging every face in the crowd.

"The mortals are remarkably loud," Karlamine murmured under her breath.

"They are carefree because they do not know what lives in the shadows beyond their fence," Riser said quietly. "Enjoy the scenery, Karlamine. It is rare to see an afternoon this peaceful."

Across the courtyard, near the edge of the wooded path leading to the abandoned Western-style building, two figures stepped out from the trees.

Kiba Yuuto stood with his hands resting on his hips, his blond hair ruffled by the breeze, while Koneko Toujou nibbled on a small chocolate biscuit, her golden eyes narrowed with instant, guarded hostility.

Riser didn't stop or alter his stride. He simply offered Kiba a cool, polite nod as he passed, treating the Gremory Knight as nothing more than a passing acquaintance.

Kiba stiffened, his fingers twitching near his hip where his demonic sword lay in spirit form, unsettled by how completely Riser ignored his presence.
"""

ch[25] = """
The old Western-style building sat among tall, overgrown pines at the edge of the school campus.

Inside the second-floor Occult Research Club room, the afternoon sun filtered through lancet stained-glass windows, casting red and gold reflections across the antique parquet floor.

Rias Gremory stood behind her wide mahogany desk, her scarlet hair flowing over her shoulders like an unfurled banner. Her arms were folded across her chest, her blue-green eyes burning with defensive pride as the clubroom door swung open.

Riser walked in, flanked by Yubelluna. He paused three paces from the desk, his eyes sweeping the room with casual interest.

"A pleasant clubhouse, Rias," Riser remarked, his voice smooth and conversational. "Though the roof appears to need fresh shingles on the northern gutter."

Rias's jaw tightened. She had spent the last two days preparing for a loud, arrogant confrontation. She had expected Riser to shout demands, boast about his father's backing, and order her into a carriage.

"Why are you here, Riser?" Rias demanded, her voice sharp with aristocratic defiance. "You gave us sixty days. If you came to gloat or harass my club, Sona will have you cited for territorial breach."

"I came to pay a courtesy call to my fiancée," Riser replied, stepping up to the leather sofa and resting one hand on the carved armrest. "And to see the people who convinced you that running away to the mortal realm was a substitute for leadership."

Behind Rias, Akeno Himejima stood near the tea counter, her violet eyes studying Riser with intense, quiet curiosity.
"""

ch[26] = """
Before Rias could respond, a sudden clatter came from the doorway behind Riser.

Issei Hyoudou rushed into the clubroom, his school uniform disheveled, panting from sprinting across the courtyard. His face was flushed with anger, his fists clenched as he planted himself between Riser and Rias's desk.

"Hey! Get away from the President!" Issei yelled, pointing an accusing finger at Riser. "I don't care if you're some fancy noble from Hell! Buchou doesn't want to marry you, and I won't let you bully her!"

Riser looked at the boy.

With Ember-Sight engaged, Riser saw through the surface bluster immediately. The boy was breathing through his chest rather than his diaphragm, his center of gravity was far too high, and his right shoulder was tilted forward, completely unbalancing his guard. Beneath his flesh, the dragonic core of the Boosted Gear pulsed with raw, untamed green light, completely unguided by discipline.

Riser didn't shout. He didn't summon fire. He simply took a single, measured step forward.

The presence that rolled off Riser was not an explosive magical wave, but the heavy, unbending weight of a high-class devil who had refined his soul in volcanic fire.

Issei's breath hitched. His knees locked, the sheer density of Riser's aura freezing the boy in his tracks like a rabbit cornered by a hawk.

"Your courage is commendable, boy," Riser said, his voice dropping into a low, cutting baritone. "Your footwork, however, is pathetic. You swing your fists with anger instead of intent, and you stand as if your feet have never touched solid earth. If this is the shield you rely on, Rias, you will lose your freedom in the first sixty seconds of the arena."

Issei grit his teeth, sweat beading on his forehead as he struggled to lift his arm against the pressure.
"""

ch[27] = """
"That is enough, Lord Riser," Akeno Himejima said, stepping forward from the tea counter.

Her voice was soft, laced with her usual seductive politeness, but her fingers crackled with a subtle spark of violet lightning that danced across her knuckles. She stood beside Issei, offering her own aura to ease the spiritual pressure holding the young Pawn down.

Riser glanced at her, and for a fraction of a second, his Ember-Sight peered beneath her demonic shell.

He saw the dual nature of her spiritual core: the swirling pool of dark devil magic wrapped around a blazing, suppressed core of holy lightning inherited from Baraqiel. It was an unstable, warring balance, causing her subtle internal strain that she hid behind playful smiles.

"Akeno Himejima," Riser said softly, withdrawing his aura with an easy, fluid motion. The room seemed to expand as the pressure vanished. "The Fallen Angel's daughter who denies half her bloodline."

Akeno froze. The playful smile slipped from her lips, her violet eyes widening with startled shock. That heritage was a closely guarded secret within House Gremory, yet Riser had named it casually after a single glance.

"You carry powerful lightning, Priestess," Riser continued, turning toward the doorway. "It is a pity you treat it like a shame rather than an asset. Fire and light are kin; they burn away impurities when mastered."

He looked back over his shoulder at Rias, his amber eyes glittering in the afternoon shadows.

"Train hard, Rias. Sixty days pass faster than you think."

With that, Riser turned and walked out of the clubroom, Yubelluna following silently in his wake.
"""

ch[28] = """
Dusk fell over Kuoh Town, painting the cloudy sky in bruised shades of purple and slate.

Riser stood on the stone steps of an overgrown footbridge leading toward the eastern forest. In the distance, the dilapidated wooden torii gate of an abandoned Shinto shrine loomed among the dense cedar trees.

Karlamine stood at his side, her basalt rapier sheathed at her hip, her senses tuned to the quiet woods.

"The detection wards picked up cold magical discharge ten minutes ago," she reported in a whisper. "Light-attribute energy. It does not belong to the Church or the local devils."

"Fallen Angels," Riser said, his golden Ember-Sight tracking thin, needle-like trails of pale yellow light weaving between the pine trunks. "Raynare's cadre is operating from the abandoned church beyond the shrine. They are scouting the mortal wards, looking for Sacred Gear wielders to harvest."

"Shall we alert Sona Sitri?" Karlamine asked, her fingers brushing her hilt.

"Not yet," Riser replied, stepping off the path into the shadow of the trees. "Sona's authority is bound by Three-Faction diplomacy. If she moves, the Grigori will claim territorial harassment. But House Phenex is an independent party here for a private engagement. Let us see what the crows are digging up."

They moved through the wet forest like shadows, their boots making no sound on the damp moss.
"""

ch[29] = """
A sudden crash of splintering wood echoed through the dark trees three hundred yards ahead.

Riser and Karlamine cleared a low ridge, looking down into a clearing near a rain-soaked logging road. 

In the center of the muddy path stood a hulking figure—a stray devil that had discarded its humanity, transformed into a grotesque beast with four chitinous arms, a hound-like snout, and jagged iron claws. Black demonic blood dripped from its jaws as it tore through the wooden crate of an abandoned delivery van.

Beneath the wreck cowered a mortal delivery driver, bleeding from a shoulder wound, his eyes wide with uncomprehending terror.

"A stray devil of the canine classification," Karlamine said, her posture shifting into combat readiness. "It has been feeding on mortal flesh to sustain its core."

"Clean and quiet, Karlamine," Riser commanded softly. "Do not let the beast scream. The rain will wash away the blood."

Karlamine drew her basalt rapier with a single, singing hiss of cold steel. 

The stray devil snapped its head around, smelling the arrival of pure-blooded devil aura. It let out a guttural, wet roar, its four clawed arms scraping against the mud as it launched itself forward like a freight car.

Karlamine didn't flinch. She stepped forward to meet the charge.
"""

ch[30] = """
The stray devil closed twenty yards in a fraction of a heartbeat, its jagged iron claws sweeping down in a crisscrossing cleave meant to tear Karlamine into ribbons.

Karlamine dropped low. Her footwork was crisp and economical, reflecting the adjustments Riser had beaten into her on the Phenex arena sand.

She pivoted beneath the beast's left armpit, letting the claws slash harmlessly through the empty air above her shoulder. In the same fluid breath, she pushed her demonic aura into the hilt of her basalt rapier.

The crimson grain along the dark steel flared with intense heat.

Karlamine thrust upward.

The tempered blade slipped through the stray's thick chitinous hide like hot wire through butter. The volcanic basalt dust embedded in the steel conducted her flame directly into the beast's internal meridians, flash-boiling its demonic blood in an instant.

The stray froze mid-leap, its eyes bulging as internal fire burned through its throat. It didn't even have breath left to shriek.

Karlamine ripped the blade sideways, severing the core artery, and stepped back as the creature collapsed into the mud with a dull thud. Within ten seconds, the corpse dissolved into grey ash, washed away by the steady autumn rain.

Riser walked over to the unconscious delivery driver, pressed two fingers against the mortal's neck, and channeled a faint pulse of demonic healing to close the shoulder puncture. He wiped the man's memory with a brief mental fog spell.

"A clean strike, Karlamine," Riser noted, nodding toward her weapon.

Karlamine flicked the blood from her blade and sheathed it with a sharp click. "The new steel holds the edge perfectly, my King."
"""

ch[31] = """
The following afternoon was bright and clear after the rain, with puddles reflecting the blue sky along the Kuoh shopping district.

Riser walked along the paved pedestrian street in a casual woolen coat, observing the mortal markets. Fruit stands, bakeries, and small convenience stores lined the street, filled with mothers pushing strollers and high school students laughing over skewers of fried chicken.

Near the central plaza fountain, a peculiar figure caught his attention.

A young girl in a foreign nun's habit—white robes edged with blue trim and a leather-bound cross hanging from her neck—stood clutching an oversized leather suitcase, looking around with bewildered, tearful green eyes. Her blonde hair spilled from beneath her wimple, and she was visibly trembling from exhaustion.

"Um... excuse me, sir?" she stammered in broken Japanese as Riser approached the fountain. "Could you... could you please tell me where the church is? I have been walking for hours, and I seem to have lost my way."

Riser looked down at her.

With Ember-Sight, her aura was unmistakable. Beneath the rough wool of her habit, her spiritual core glowed with a pure, soft emerald light—a rare, holy luminescence that resonated with the frequency of miraculous healing.

Asia Argento. The wielder of Twilight Healing, discarded by the Catholic Church and wandering straight into Raynare's spiderweb.
"""

ch[32] = """
"The only active church in this town is abandoned, little nun," Riser said, his tone surprisingly gentle as he stopped beside her. "And the entities residing there do not welcome guests of your faith."

Asia blinked, her emerald eyes wide and innocent as she clutched her wooden cross against her chest. "They... they don't? But the sisters in Rome told me I was assigned to a local parish here. They gave me this map..."

She held out a wrinkled piece of parchment with trembling fingers. The directions were scribbled in the jagged, mocking handwriting of a stray exorcist, leading directly into the woods where Raynare had set her trap.

Riser looked at the paper, then back at her pale, hungry face. He reached into his coat pocket and withdrew a small pouch of silver yen coins, pressing it into her small hands alongside a clean handkerchief.

"Go to the bakery on the corner and buy yourself something warm to eat," Riser told her. "And do not walk into the eastern woods after the sun sets. There are wolves in those trees that do not care about your vows."

Asia stared at the coins, tears welling in her green eyes as she bowed until her forehead nearly touched her knees. "Thank you! Thank you so much, kind sir! May the Lord watch over your soul!"

Riser felt a dry chuckle bubble in his throat. A devil receiving a heartfelt Christian blessing from a holy nun was an irony only the mortal realm could provide.

"Keep your head up, girl," Riser said, turning away. "We will see each other again soon enough."
"""

ch[33] = """
Midnight arrived with heavy fog rolling down from the eastern ridges.

In the broken bell tower of the abandoned chapel, Raynare stood overlooking the dark clearing. Her six black crow wings fluttered in the damp wind, her revealing violet leather dress gleaming in the moonlight as she held a crackling spear of pale yellow light in her hand.

Beside her stood Dohnaseek, adjusting his fedora with a cruel smirk. "The girl arrived in town, Raynare. She is wandering near the outskirts. She has no idea what Twilight Healing is truly worth."

"Good," Raynare purred, her golden eyes flashing with greedy malice. "Once we extract the Sacred Gear from her soul and bond it to my core, Azazel and the Cadre will have to acknowledge my strength. Those arrogant devils in Kuoh Academy won't be able to touch us."

"What about the Phenex heir who transferred to the academy?" Dohnaseek asked with a frown. "I felt his aura near the shopping district yesterday."

Raynare laughed, a harsh, grating sound that scattered the crows from the rafters. "Riser Phenex? That spoiled noble playboy? He cares only for his harem and his tea. He won't lift a finger to protect a human nun. By dawn, the girl's Sacred Gear will belong to me."

Above the chapel, hidden within the thick mist, Riser stood on a high tree branch, watching them through the golden rings of Ember-Sight.

"Such small ambitions," Riser murmured, stepping silently off the bough.
"""

ch[34] = """
The iron doors of the abandoned chapel groaned as Riser kicked them open with a single, effortless blow.

The heavy oak slabs shattered off their rusted hinges, flying twenty feet into the nave and crashing into the broken rows of pews with a thunderous clatter that echoed through the vaulted ceiling.

Inside, the scene froze.

Asia Argento lay tied to a stone altar beneath the crucifix, her habit torn at the shoulder, tears streaming down her pale cheeks as magical bindings pinned her limbs. Raynare stood over her, both hands glowing with a circle of extraction magic, while Dohnaseek, Kalawarner, and Mittelt raised light spears with startled shouts.

"Who dares—!" Raynare shrieked, whirling around.

Riser walked down the center aisle through the drifting dust, his charcoal coat unbuttoned, his golden hair framing eyes that burned with absolute disdain. Behind him walked Yubelluna and Karlamine, their weapons drawn and ready.

"You speak loudly for crows hiding in a garbage pit," Riser said, his baritone slicing through the drafty hall.

"Riser Phenex!" Raynare snarled, recognition flashing across her face. "What are you doing here? This is Grigori business! You devils have no jurisdiction over this church!"

"I don't need jurisdiction to step on vermin," Riser replied, raising his right hand. "Karlamine, secure the altar. Yubelluna, seal the exits."
"""

ch[35] = """
"Kill him!" Raynare screamed, launching a crackling six-foot spear of pale yellow light directly at Riser's chest.

Dohnaseek and Kalawarner fired simultaneously, three blinding projectiles cutting through the dark air of the cathedral with a high-pitched hiss that scorched the wooden floorboards.

Riser didn't dodge.

He stepped directly into the path of the incoming spears, opening the palms of both hands.

Beneath his ribs, the Nirvana Crucible roared with deafening fury. The Heat-Absorption Core engaged at full output, projecting an invisible vortex of thermal suction around his chest and arms.

When the holy light spears struck Riser's palms, they didn't pierce his skin. They didn't detonate in holy fire.

The sheer thermal energy of the light was dragged into his meridians like lightning into an iron rod. The Heat-Absorption Core compressed the foreign energy, stripping away the holy attribute through intense Phenex fire and depositing the refined essence directly into his furnace reserves.

The light spears simply dissolved into Riser's hands with a quiet, sizzling hiss.

Raynare's jaw dropped. Her black wings shuddered in sheer horror. "He... he ate holy light? With his bare hands?!"

"Your light is thin, crow," Riser said, stepping forward as his eyes blazed with golden fire. "It doesn't even warm my palms."
"""

ch[36] = """
Before Raynare could take flight, Riser vanished from the center aisle.

He reappeared directly before her, his right hand moving with terrifying speed. His fingers clamped around her slender throat like an iron vise, lifting her clear off the flagstones. Her six crow wings flapped frantically, kicking up dust, but she couldn't break his grip.

"Wait... please—!" Raynare gasped, her golden eyes bulging with terror.

Riser didn't answer. He channeled a concentrated spike of ancestral flame through his fingertips.

The golden fire surged into Raynare's chest, not to incinerate her flesh, but to scour her spiritual core. The foreign light essence she had hoarded over decades of rogue hunting was boiled out of her soul, transforming into a cloud of iridescent, shimmering white ash that drifted upward into Riser's open aura.

The Nirvana Crucible gave a deep, appreciative shudder.

**[Conceptual Ash Extracted: Stray Fallen Light-Ash]**

The ash was drawn directly into Riser's soul hearth, settling into the Crucible's storage chamber as fuel for future weapon forging.

Riser opened his fingers. Raynare dropped to the stone floor like an empty sack, her magic drained, her black wings limp and broken. Behind him, Yubelluna's explosion spell blasted Dohnaseek and Kalawarner through the stained-glass windows, ending the battle in under thirty seconds.
"""

ch[37] = """
Karlamine sliced through the magical bindings with the tip of her basalt rapier, catching Asia Argento as the blonde nun slumped forward from the altar.

Asia was shaking violently, tears soaking through her habit, but she was completely unharmed. Her green eyes fluttered open, looking up at Karlamine's silver cuirass, then at Riser standing over her.

"You... you came..." Asia whispered, her voice trembling. "The kind gentleman from the fountain..."

"I told you not to walk in these woods, little nun," Riser said softly, pulling off his charcoal coat and draping it over her shivering shoulders. "Mortal prayers do not turn away fallen spears."

Asia clutched the warm coat, sobbing quietly against Karlamine's shoulder plate. "I thought... I thought I was going to die. I was so scared..."

"You are safe now," Riser told her, his voice carrying the firm protection of a High-class King. "No one will touch you while you wear the Phenex crest."

He turned toward the shattered chapel entrance as heavy footsteps approached through the fog.

Rias Gremory stepped through the doorway, her crimson hair wild, flanked by Akeno, Kiba, and a panting Issei Hyoudou. They had rushed across town after sensing the fallen angel magical discharge, expecting to find a massacre.

Instead, they found Riser Phenex standing over the defeated fallen cadre, holding the rescued nun in his coat.
"""

ch[38] = """
Rias Gremory froze three paces inside the nave, her blue-green eyes darting across the wreckage.

She saw Raynare lying unconscious in the dust, her wings scorched and broken. She saw Dohnaseek's shattered fedora near the blown-out windows. And she saw Asia Argento safely cradled in Karlamine's arms, wrapped in a coat bearing the golden sunburst of House Phenex.

"Riser..." Rias breathed, her aristocratic composure completely cracking. "You... you eliminated the fallen cadre?"

"They were making noise in my neighborhood," Riser replied casually, walking over to the altar and retrieving his gloves. "I find crows irritating when they squawk after midnight."

Issei pushed past Rias, his eyes wide as he stared at Asia. "Asia! You saved her! But... why would you help her? She's an exiled nun from the Church!"

Riser turned his amber gaze toward the boy, his expression cool and evaluating. "I helped her because she was innocent and preyed upon by cowards. Do you believe nobility exists only to pick fights in schoolyards, Hyoudou Issei? Power without purpose is merely thuggery."

Issei flinched, biting his lower lip until blood nearly surfaced.

Rias walked forward, her fists clenched at her sides, her pride visibly torn between relief that the nun was safe and bitter humiliation that her arranged fiancé had resolved Kuoh's greatest crisis before she could even summon her magic circle.

"The territory belongs to House Gremory, Riser," Rias said stiffly. "We will take custody of the girl."

"Take her," Riser agreed smoothly, gesturing for Karlamine to pass Asia to Akeno. "Heal her, give her a home, and reincarnate her if she wishes. But remember, Rias: you owe House Phenex a debt. And I intend to collect it in the arena."
"""

ch[39] = """
The dawn mist was thick as Riser and his retainers walked back along the mountain road toward the western estate.

Behind them, the lights of Kuoh Academy began to blink on, the town waking up to another day of oblivious mortal routine. But on the campus grounds, Issei Hyoudou sat on the stone steps of the old clubhouse, his knuckles bruised from punching an oak tree until the bark split.

"He's too strong, Buchou," Issei whispered, his voice choked with frustration as Rias stood beside him in the morning chill. "He didn't even use a spell. He just grabbed her and burned her wings with his bare hands. How are we supposed to beat someone like that in sixty days?"

Rias rested a gentle hand on Issei's shoulder, her eyes fixed on the distant western ridge where Riser's estate stood.

"We train, Issei," Rias said, her voice hard with renewed resolve. "We push past every limit we have. Riser Phenex is not the arrogant fool I thought he was. He is a predator. If we do not evolve, he will dismantle us piece by piece."

In the woods above, Riser paused on the ridge, sensing the sharp spike in Issei's dragon aura through Ember-Sight.

A slow, satisfied smile touched Riser's lips.

"Good," Riser murmured to the wind. "Grow stronger, Red Dragon. Make this worth my time."
"""

ch[40] = """
Inside the subterranean training vault beneath the Kuoh estate, the heat was sweltering.

Runes carved into the basalt walls contained the thermal output as Riser stood before an iron anvil brought from the Underworld foundry. In his hands, he held Karlamine's basalt rapier, its dark steel resting across the iron face.

Beside him, the Nirvana Crucible hummed in his chest.

With a focused exhalation, Riser tapped into the newly stored **Stray Fallen Light-Ash**. A cloud of shimmering white particles flowed from his palm, hovering over the dark blade.

"Light and flame are elemental cousins," Riser murmured, drawing upon his Heat-Absorption Core to compress the holy ash into the molten lattice of the rapier. "When forged together with demonic iron, they do not repel—they fuse."

His golden-red flames burst forth, enveloping the blade in a high-temperature mantle that forced the light-ash into the molecular folds of the steel. The rapier glowed with an extraordinary, pale golden radiance, spitting small sparks of holy fire that crackled against the stone floor.

Karlamine stood watch by the doorway, her breath held in quiet awe as she watched her King shape the metal with his bare aura.

With a final, sharp chime that rang like a church bell through the cellar, the fusion settled.

The rapier cooled, its crimson-grained steel now bordered by a fine, razor-sharp edge of pale solar light.
"""

ch[41] = """
"Take it," Riser said, stepping back from the anvil and presenting the hilt to his Knight.

Karlamine stepped forward with reverent, measured steps. She took the wire-wrapped grip in her right hand, lifting the weapon before her eyes.

The moment her demonic aura touched the steel, the blade responded with a clean, musical hum. A faint halo of golden solar fire ignited along the cutting edge, crackling with the condensed intensity of refined holy light tempered by Phenex flame.

"It feels... weightless," Karlamine whispered, her grey eyes reflecting the brilliant solar glow. "The holy energy doesn't burn my hand. It flows through the basalt grain like an electric current."

"It is a Solar-Flame edge," Riser explained, wiping sweat from his forehead with a linen towel. "The light-ash from Raynare has been purified and anchored into the steel. When you strike a devil or stray entity, the blade delivers holy light damage without burning your own devil piece. It will pierce high-tier armor as if it were parchment."

Karlamine dropped to one knee before him on the stone floor, resting the flat of the glowing blade across her palms.

"My King," she said, her voice trembling with intense, martial devotion. "My sword, my blood, and my soul belong to you. I swear upon the name of House Phenex: this blade will never falter in your service."

Riser placed a hand on her shoulder armor. "Rise, Karlamine. Tomorrow, our countdown reaches its final hours."
"""

ch[42] = """
Day sixty arrived with a clear, crystalline dawn over Kuoh Town.

The sixty days of preparation had elapsed without a single day wasted. In the Underworld, Siris, Xuelan, and the Pawns had drilled under caldera conditions until their unit coordination was flawless. In Kuoh, Karlamine had mastered her Solar-Flame rapier, Yubelluna had refined her explosive arrays, and Riser had fully stabilized his three active Crucible concepts: **Ancestral Phenex Flame**, **Heat-Absorption Core**, and **Ember-Sight**.

On the lawn of the western estate, a broad dimensional teleportation circle formed, pulsing with the crimson crest of the Rating Game Commission.

Ravel stood by the circle, dressed in her formal Bishop robes, holding the official broadcast itinerary.

"The arena has been prepared in the grand colosseum of Lilith," Ravel announced, her blonde drills bouncing with sharp excitement. "All Seventy-Two Pillars have assembled in the royal viewing boxes. Sirzechs Lucifer, Zeoticus Gremory, and Sona Sitri's delegation have already taken their seats."

Yubelluna and Karlamine stepped onto the glyph, their weapons polished and gleaming under the morning sun.

Riser walked to the center of the magic circle, his tailored crimson longcoat billowing in the dimensional wind. He looked toward the eastern horizon one last time, where Kuoh Academy stood silent in the valley.

"Sixty days of grace are finished," Riser said, his eyes blazing with cold, aristocratic pride. "Let us show the Underworld how House Phenex claims its victory."

The circle flared with blinding light, and they vanished into the rift.
"""

for i in range(21, 43):
    write_chapter(i, ch[i])
