# full_build_part2_arc4.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS

chapters = {}

# -----------------------------------------------------------------------------
# CHAPTER 131: Dawn Breaks Over the Crescent Bay
# -----------------------------------------------------------------------------
chapters[131] = """
The dawn over Marineford did not bring warmth; it brought the cold, metallic glare of fifty thousand bayonets reflecting the morning sun.

The crescent harbor was an amphitheater of total military supremacy. Fifty heavy battleships formed an unbroken iron crescent across the outer mouth of the bay, their double-tiered broadside cannons primed with explosive grapeshot. Behind them, across the paved flagstones of the town square, one hundred thousand elite Marine soldiers stood in rigid battalion formation, organized by fleet rank from junior ensigns to commodores. The scent of gun oil, fresh sulfur, and the cold salt spray of the sea hung heavy in the damp morning air, mingling with the fresh pine aroma of the newly constructed timber scaffold.

Among the ranks of the foot soldiers, veterans gripped their rifles with white knuckles. Young recruits whispered nervous prayers under their breath, remembering the legends told in the naval academies: twenty years ago, Edward Newgate had split an island in half during a single afternoon skirmish. The calm before the battle was so oppressive that sea gulls refused to land on the granite fortress walls.

Beneath the towering execution scaffold in the center of the plaza, three ornate carved thrones were set upon a raised marble dais.

Seated upon them were the three ultimate military powers of the World Government—the Admirals of the Navy. On the left sat Kuzan, his tall frame slouched casually with his hands buried in the pockets of his white vest, his dark eyes observing the empty bay with quiet, complicated thoughts of Ohara and justice. On the right sat Borsalino, adjusting his yellow-tinted sunglasses with a faint, mocking smirk on his lips, tiny sparks of yellow light dancing between his fingertips. And in the center sat Sakazuki, his crimson suit immaculate, his peaked officer's cap pulled low over his eyes, his gloved fists resting upon his knees with the deadly stillness of a dormant volcano, his mind consumed by a fanatical resolve to purge every pirate from the sea.

Further down the central promenade, the Warlords of the Sea stood assembled in their designated positions. Dracule Mihawk rested his palms on the pommel of the Black Blade Yoru, his golden hawk-eyes staring unblinkingly at the empty bay. Beside him, Donquixote Doflamingo adjusted his pink feather coat with a crooked, razor-sharp grin, his fingers twitching with invisible strings. Bartholomew Kuma stood motionless as a monolith with his Bible clasped against his chest, while Gecko Moria chuckled wetly from the shadows of his high collar.

Only one position remained noticeably vacant: the embroidered cushion reserved for Boa Hancock, the Empress of Amazon Lily, whose whereabouts remained unconfirmed.

A pair of iron doors at the base of the headquarters fortress opened with a heavy, grinding groan.

Escorted by two squads of elite executioners carrying ceremonial polearms, Portgas D. Ace was led up the steep wooden steps of the scaffold. His bare feet scraped against the rough cedar planks, his wrists bound behind his back by Seastone cuffs linked to an iron floor ring. When he reached the summit, the executioners forced him down onto both knees, their long halberds crossing in front of his throat.

Fleet Admiral Sengoku stood at the scaffold railing, his white greatcoat flapping in the morning breeze, holding a golden transmission Den Den Mushi. Beside him sat Vice Admiral Monkey D. Garp, his grey beard bristling as he lowered his head, staring at the wooden planks beneath his boots.

"Garp," Sengoku said quietly, his voice solemn. "I am going to tell them everything."

"Do whatever you want," Garp muttered, his gravelly voice thick with suppressed grief, remembering the little boy who used to run through the mountain forests of Mt. Colubo. "I'll be right down here. I have no sympathy for criminals... but family is a different story."

Across the ocean, on the viewing screens of Sabaody Archipelago and in the public squares of five hundred kingdoms, millions of citizens watched in dead silence as the broadcast Den Den Mushi began transmitting the morning feed. The stage was set across two worlds, and the executioners raised their halberds as the clock ticked toward the fateful hour.
"""

# -----------------------------------------------------------------------------
# CHAPTER 132: The Lineage of the Demon on the Scaffold
# -----------------------------------------------------------------------------
chapters[132] = """
The metallic screech of the golden Den Den Mushi echoed across the cobblestones of the plaza, carrying Fleet Admiral Sengoku's voice to every corner of Marineford and across the television broadcast crystals of Sabaody Archipelago.

"Portgas D. Ace," Sengoku began, his voice resonant and commanding. "Before the world bears witness to your execution, there is a truth regarding your lineage that must be proclaimed."

On the scaffold floor, Ace kept his head down, his dark hair falling across his bruised forehead. His fists tightened against the cold iron of the Seastone cuffs until his knuckles turned chalk white. "Keep your mouth shut, Sengoku... Just drop the blades and get it over with."

"Who was your father, Ace?" Sengoku demanded, leaning over the wooden railing with his golden spectacles glinting in the morning light.

"My father is Whitebeard!" Ace yelled, his voice cracking with fierce, desperate defiance that carried down into the courtyard. "Edward Newgate is the only father I have ever known! I don't have anyone else!"

"That is a lie," Sengoku stated coldly. "Two years ago, when you took to the seas as captain of the Spade Pirates, we were astonished by the terrifying speed of your growth. We believed that the blood of the demon had finally gone extinct. But Cipher Pol searched the South Blue, turning over every stone on Baterilla Island until they uncovered the truth."

The one hundred thousand Marine troops stood frozen in their ranks. Across the plaza, the Warlords looked up at the scaffold, Doflamingo's grin widening with cruel delight.

"Your mother was Portgas D. Rouge," Sengoku declared, his voice booming like a cannon through the speakers. "Through sheer, unyielding willpower, she held you inside her womb for twenty months to protect you from the World Government's searches, sacrificing her very life force in the process. And when you were born, the blood flowing through your veins was that of the most dangerous criminal to ever sail the seas!"

Sengoku took a deep breath, his golden microphone amplifying his words across the entire planet:

"Your biological father... was the King of the Pirates, Gol D. Roger!"

A collective gasp detonated across the world.

On Sabaody Archipelago, thousands of onlookers backed away from the broadcast screens in pure horror, women clutching their children to their chests while reporters dropped their notebooks in stunned disbelief. In Water Seven, Mayor Iceburg and the shipwrights of Galley-La stopped their hammers, staring at the tavern screen in hushed reverence. In the distant East Blue, inside the bar at Foosha Village, Makino buried her face in her apron, weeping softly while Mayor Woop Slap slammed his wooden cane on the floorboards in grim silence.

The bloodline that the Navy had hunted across four oceans for two decades had been hiding in plain sight as a commander of the Whitebeard Pirates.

Ace closed his eyes, a single tear cutting a pale streak through the dried blood on his cheek. In his mind, he remembered growing up in the wilderness, listening to tavern drunks curse Roger's name, wondering whether a boy with demon blood deserved to exist in this world at all.

"You see now why your death is necessary, Fire Fist," Sengoku said, lowering the microphone. "As long as Roger's blood survives, the great pirate era will never end."

Before the soldiers in the courtyard could begin their victory cheer, the water inside the crescent bay began to shudder with deep, rhythmic tremors. The ocean floor groaned, and the sky above the harbor turned a dark, bruised violet.
"""

# -----------------------------------------------------------------------------
# CHAPTER 133: The Moby Dick Rises from the Deep
# -----------------------------------------------------------------------------
chapters[133] = """
The surface of Marineford Bay did not simply ripple; it boiled like water in a copper kettle.

From the ocean floor, thousands of silver bubbles the size of houses rushed toward the surface, bursting into the air with the smell of sweet Yarukiman resin. The naval lookouts on the high watchtowers leaned over their railings, screaming into their brass speaking tubes:

"UNDERWATER BREACH! THEY'RE COATED! A FLEET IS SURFACING DIRECTLY INSIDE THE HARBOR!"

With a deafening roar of displaced sea, the ocean erupted.

A four-hundred-foot wooden hull crested the waves like a breaching whale, throwing a mountain of green saltwater across the dockyards. The ship's bowsprit was carved in the likeness of a roaring white whale, its four grand masts flying the unmistakable cross-bone Jolly Roger of the Whitebeard Pirates. The *Moby Dick* had arrived, flanked by three sister galleons that surfaced in a triangular battle formation directly in the center of the Navy's kill zone.

Simultaneously, forty-three allied pirate captains from the New World—the Doma brothers, the Decalvan twins, Squard, Whitey Bay, and McGuy—breached the outer perimeter of the bay, their ships dropping anchor to bottle up the Marine battleships from behind.

On the quarterdeck of the *Moby Dick*, heavy wooden footsteps echoed across the damp planks.

The soldiers in the plaza instinctively took half a step backward, an involuntary shiver of terror rippling through one hundred thousand men.

Stepping out from behind the bridge was Edward Newgate.

He stood twenty-two feet tall, his broad, scarred chest bare beneath an open captain's coat that billowed in the coastal gale. In his right hand he carried the supreme grade blade *Murakumogiri*, its curved steel glinting with lethal edge. His iconic crescent-moon white mustache framed a confident, terrifying grin, and intravenous medicine tubes dangled discarded across the bulwarks behind him. He had ripped away his life support to stand before the world as a warrior.

Beside him stood the sixteen division commanders: Marco the Phoenix with blue fire flickering around his wrists, Diamond Jozu resting his fists against his thighs, and Flower Sword Vista with his sabers half-drawn.

"Gurararara!" Whitebeard's laughter rumbled across the bay like distant thunder, vibrating through the teeth of every soldier present. "It's been a few decades, Sengoku. I hope my beloved son is in good health."

On the scaffold, Ace's voice broke in an agonizing wail of grief and guilt. "POPS! WHY DID YOU COME?! It was my mistake! I ignored your warnings and chased Blackbeard! I should have died in the desert!"

Whitebeard rested the iron butt of his bisento on the deck, looking up at Ace with eyes full of infinite, unshakable fatherly love.

"That's not true, son," Whitebeard spoke softly, his voice carrying clearly across the silent harbor. "I was the one who sent you out on that hunt. Every brother on this sea knows that."

He looked at Marco, Vista, and Jozu standing at his flanks, then turned his gaze toward the scaffold. "Hold on just a little longer, Ace. Your family has come to bring you home."
"""

# -----------------------------------------------------------------------------
# CHAPTER 134: The Great Quake of Edward Newgate
# -----------------------------------------------------------------------------
chapters[134] = """
Edward Newgate did not draw a sword; he simply planted his bare feet into the teak deck of the *Moby Dick* and crossed his giant, muscular arms before his chest.

Around his knuckles, glowing spheres of white, translucent energy flared into existence—the concentrated vibration power of the *Gura Gura no Mi*.

With a low, guttural roar, Whitebeard threw both elbows outward into the empty air.

*CRACK!*

The atmosphere itself shattered like a pane of brittle glass. Visible jagged fractures tore through the sky, stretching across three miles of open air. The tectonic plates beneath the ocean floor groaned in agonizing protest as the seabed shifted forty feet upward in a fraction of a heartbeat.

The sea vanished from the harbor for ten seconds, swallowed by an enormous oceanic trench, before rushing backward in a cataclysmic surge.

On both flanks of Marineford, the ocean rose into two towering walls of water four hundred feet high. The twin tsunamis blotted out the morning sun, casting the entire fortress into dark, watery shadow, threatening to submerge the hundred thousand troops and the stone headquarters beneath millions of tons of churning saltwater.

Cannons on the dock walls broke free from their mountings, tumbling across the stone flagstones as the entire island tilted violently on its geological axis. Soldiers lost their footing, sliding across the wet pavers in terrified panic.

"DO NOT PANIC!" Sengoku bellowed through the loudspeakers, his voice strained with fury. "No matter how many men we have, that man possesses the power to destroy the world itself! Hold your formations!"

Before the tsunamis could collapse upon the town, a blur of white and green shot into the sky from the dais below the scaffold.

Admiral Aokiji leaped two hundred feet into the air, his long limbs spread wide beneath the roaring crest of the eastern wave.

"ICE AGE!"

Two thick streams of pale blue frost lanced outward from Kuzan's palms, striking the twin tsunamis at their crests. Within two seconds, the freezing cold raced down through the roaring water like a living spiderweb. The four-hundred-foot waves froze solid into twin mountain ranges of glittering, crystalline ice, completely halting the oceanic deluge in midair.

Kuzan did not stop there. He looked down at the harbor, opening his mouth to release a breath of pure absolute zero frost that plummeted into the water below.

The entire surface of Marineford Bay—three square miles of churning saltwater—froze over into a vast, solid tundra of three-foot-thick ice, completely locking the *Moby Dick* and the allied pirate ships in place.

Kuzan dropped down toward the center of the bay, forming three giant ice spears between his fingers. "Partisan!"

The spears lanced toward Whitebeard's chest, but the Emperor simply shattered them in midair with a casual backhand punch of vibration Haki. The ice spears disintegrated into powdery snow that fluttered around Kuzan as the Admiral landed lightly on the newly formed ice sheet.

"Gurararara!" Whitebeard chuckled, his bisento resting lightly against his shoulder. "You gave us a wonderful battlefield, Kuzan-boy!"

Across the frozen bay, fifty thousand pirates unsheathed their cutlasses with a deafening roar.
"""

# -----------------------------------------------------------------------------
# CHAPTER 135: Ice Age Across the Boiling Bay
# -----------------------------------------------------------------------------
chapters[135] = """
The moment Kuzan's boots touched the frozen floor of the bay, the silence detonated into a roar of total warfare.

"CHARGE!" Marco bellowed, his arms igniting in blue phoenix fire as he vaulted over the *Moby Dick*'s railing. "BRING ACE BACK TO POPS!"

Thousands of New World pirates swarmed down the ship's ladders onto the vast ice field. At the same time, Vice Admirals Momonga, Onigumo, Doberman, and Strawberry unsheathed their naval sabers, leading twenty battalions of infantry across the frozen tundra in a head-on collision of steel and flintlock fire.

The sound of clashing blades and artillery detonations echoed off the ice walls like a thousand thunderclaps.

On the right flank, Jozu crouched low on the ice. The Third Division Commander drove his thick, muscular fingers deep into the frozen bedrock, grunting with astronomical physical effort. Veins bulged along his neck like thick ropes as he ripped a three-hundred-foot slab of solid ice out of the ocean floor and hoisted it over his head like an iceberg mountain.

"HEAVE!" Jozu roared, launching the giant ice boulder straight toward the execution scaffold.

Before the ice could crush the dais, Admiral Akainu rose from his central throne with an expression of cold disgust.

"GREAT ERUPTION!"

Sakazuki drove his fist into the sky, his arm transforming into a roaring geyser of molten magma the size of a warship. The volcanic punch struck the falling ice boulder in midair, vaporizing thousands of tons of frozen stone into a boiling cloud of white steam that rained down across the harbor as scalding droplets. Volcanic ash began drifting over the plaza like black snow, hissing as it settled on the frozen bay.

On the central promenade, Dracule Mihawk stepped forward. The World's Greatest Swordsman drew the Black Blade Yoru from his back, the cross-hilt blade gleaming with pitch-black Haki.

"I merely wish to measure the true distance between us and that man," Mihawk spoke softly.

With a single, effortless horizontal sweep of his arms, Mihawk unleashed a crescent-shaped flying slash of pure emerald energy. The wave of compressed air was two hundred feet wide, cutting through the frozen tundra with the ease of a razor through silk, heading straight for Whitebeard's throat.

Before the slash could reach the flagship, Jozu intercepted it. His entire right torso transformed into shimmering, unbreakable diamond, throwing his shoulder into the emerald arc.

*CLANG-SHATTER!*

A deafening metallic chime rang across the bay as Jozu deflected Mihawk's slash into the clouds, the displaced air parting the overcast sky above.

Above the ice, Admiral Kizaru dissolved into light particles, reforming three hundred feet above Whitebeard's head with his hands crossed. "Yasakani no Magatama!"

Thousands of golden light beams rained down upon the deck of the *Moby Dick*, but Marco soared upward, his blue phoenix flames absorbing the light strikes without taking a single wound.

"You can't go straight for the King on the first turn, Admiral!" Marco grinned through the blue fire.
"""

# -----------------------------------------------------------------------------
# CHAPTER 136: The Dragon Battleship Falls from the Sky
# -----------------------------------------------------------------------------
chapters[136] = """
High above the frozen battle lines, near the crest of Kuzan's frozen western tsunami, a loud, frantic shouting began to filter down through the clouds.

"HOLD ON TO SOMETHING!" Nami's voice screamed from the sky.

"JINBE! THE RUDDER IS FROZEN IN AN ICE DRIFT!" Usopp shrieked. "WE'RE TIPPING OVER THE EDGE! WAAAAAAAH!"

On the scaffold, Sengoku paused, his golden spectacles reflecting the shadow of something enormous descending through the fog.

Slipping off the top of the four-hundred-foot frozen wave, the commandeered Marine dreadnought came hurtling down toward the center of the bay like a falling meteor, its canvas sails flapping wildly in the freefall. Linked behind it by thick steel tow cables was the Thousand Sunny, spinning on its axis as it dropped through the sky.

"COUP DE BURST AIR VENTILATION... FIRE!" Franky roared from the Sunny's deck.

Two columns of compressed air blasted from the Sunny's stern, counteracting the downward tumble of both ships, while Issei vaulted onto the prow of the dreadnought. He summoned his full Azure Dragon wings—iridescent, scale-covered wings forty feet wide—and swept them downward in a powerful, rhythmic beat of dragonic wind, creating a cushion of buoyant updrafts that softened their descent.

*KABOOOOM!*

The dreadnought struck the three-foot-thick ice sheet in the center of the bay, sending a towering spray of shattered ice and snow fifty feet into the air. The warship skidded across the tundra for three hundred yards, plowing through dozens of abandoned cannon emplacements before coming to a smooth, thunderous halt right between the pirate and Marine battle lines.

Silence fell over the center of the battlefield.

Pirates and Marines lowered their weapons, staring in sheer disbelief at the captured battleship that had literally fallen from the clouds.

At the bowsprit of the warship, sixteen figures stepped forward onto the railing.

Monkey D. Luffy stood at the center, his straw hat secured tightly against his back, his fists buried deep into his denim pockets, his eyes blazing with ferocious determination. Beside him stood Issei Hyoudou in his half-dragon form, golden Conqueror's lightning crackling softly across his azure scales, with Rias Gremory and Akeno flanking him with royal grace.

Behind them stood Zoro, Sanji, Boa Hancock with Salome coiled around her shoulders, Jinbe, Crocodile, Ivankov, Kiba, Xenovia, and the rest of the allied crew.

Luffy took in a deep breath and bellowed with all the strength in his lungs:

"ACE! WE MADE IT!"

On the scaffold, Ace's jaw dropped in absolute, tearful disbelief. "L-Luffy?! And the Gremory peerage?!"

Sengoku gripped the railing of the scaffold so hard the teak wood splintered under his fingers. "STRAW HAT LUFFY! AND THE TWO-BILLION-BELI DRAGON SOVEREIGN! HOW DID THEY GET PAST THE GATES OF JUSTICE?!"
"""

# -----------------------------------------------------------------------------
# CHAPTER 137: The Sovereign's Charge Across the Ice
# -----------------------------------------------------------------------------
chapters[137] = """
The arrival of the Dragon Sovereign and Straw Hat Luffy acted like an electric shock through the entire battlefield.

"It's Straw Hat!" the Marine infantry shouted in panic. "And the Dragon Sovereign, Hyoudou Issei! The two rookies who destroyed the Gates of Justice!"

Five Marine giants from the Vice Admiral squad—towering fifty feet tall in steel breastplates—stepped onto the ice, swinging enormous iron axes and clubs down toward the bow of the dreadnought to crush the newcomers in a single blow.

"Out of our way!" Luffy roared, biting his thumb. "GEAR THIRD! BONE BALLOON!"

His right arm inflated to the size of a galleon's hull, coating in pitch-black Armament Haki. Luffy threw an immense punch into the center giant's chest, blasting the fifty-foot soldier backward across the ice like a ragdoll.

Simultaneously, Issei launched himself off the railing.

*BOOST! BOOST! BOOST!*

His crimson gauntlet roared, amplifying his physical density tenfold. Issei closed the distance to the second giant in a blur of golden light, driving his Ryuo-infused elbow into the giant's knee joint. A shockwave of internal destruction shattered the steel armor and the bone beneath, sending the giant collapsing onto the ice in a heap of broken stone.

Jinbe joined the fray, sending water bullets through the third giant's shield, while Crocodile unleashed a mini-tornado of cutting sand that blinded the remaining two giants, bringing them crashing down onto the frozen surface.

Issei and Luffy landed side by side on the frozen tundra, charging forward through the Marine ranks with unstoppable momentum.

Behind them, Edward Newgate looked down from the bow of the *Moby Dick*, his sharp amber eyes taking in the two young warriors.

"Gurararara!" Whitebeard laughed, his booming voice echoing across the bay. "The brat with Roger's straw hat... and the boy who carries the soul of a Heavenly Dragon! You brought quite an army with you, brats!"

Issei leaped onto a chunk of raised ice, looking up at the twenty-two-foot Emperor with respectful, steady eyes. "We aren't here for glory, Whitebeard! We're here to break your son off that scaffold!"

Whitebeard grinned fiercely, slamming the butt of *Murakumogiri* onto the deck with a tremor that rippled across the ice.

"I like your eyes, Dragon boy!" Whitebeard bellowed, pointing his bisento toward the execution platform. "ALL DIVISIONS OF THE WHITEBEARD PIRATES! BACK UP STRAW HAT AND THE DRAGON SOVEREIGN! WE CARVE A ROAD STRAIGHT TO ACE!"

"YEAAAAAH!" forty thousand pirates roared in thunderous unison, surging forward behind Issei and Luffy's vanguard with renewed, unstoppable ferocity.
"""

# -----------------------------------------------------------------------------
# CHAPTER 138: Perfume Femur and Slave Arrows in the Ranks
# -----------------------------------------------------------------------------
chapters[138] = """
While Luffy and Issei carved through the center of the battlefield, the flanks were engulfed in a different kind of storm.

Commodore Smoker leaped through the air, his lower body transforming into white smoke, brandishing his ten-foot Seastone jitte toward Luffy's exposed back. "Straw Hat! Your luck ends here!"

Before the Seastone tip could touch Luffy's shoulder, a slender leg draped in high-slit purple silk crashed into Smoker's weapon with the force of an artillery shell.

*CRACK!*

The heavy steel jitte snapped in half, and Smoker was sent skidding fifty yards across the ice, his jaw bruised from a Haki-coated heel strike.

Boa Hancock landed gracefully on one foot, Salome hissing beside her, her dark eyes flashing with murderous fury.

"Who gave you permission to raise a weapon in the presence of my husband's brother?!" Hancock snarled, her voice venomous enough to wither flowers. "I shall rip your heart from your chest and feed it to the sea beasts!"

Smoker pushed himself up from the snow, wiping blood from his lip, his teeth grinding against his two cigars. "Hancock! You're a Warlord of the Sea! Answering the Navy's call means fighting pirates, not aiding them!"

"Silence, dog of the government!" Hancock sneered, drawing back an invisible bowstring between her slender fingers. "SLAVE ARROW!"

A barrage of pink light arrows rained down across Smoker's battalion. Every Marine soldier struck by an arrow turned instantly into solid stone, their weapons freezing in their hands. Hancock leaped forward, her silk heels sweeping through the frozen statues with "Perfume Femur", shattering the stone limbs into harmless gravel.

On her left, Rias Gremory stepped up onto a raised ridge of ice, her crimson hair whipping wildly in the wind. Spheres of dark red, crackling destruction magic hovered around her fingertips like miniature stars.

"Starboard artillery battalions, ten o'clock!" Rias called out, unleashing three crimson spheres toward the Marine cannon embankments. The red energy expanded on contact, completely disintegrating forty heavy brass cannons and their iron carriages into powdery dust without injuring the retreating soldiers.

Beside her, Akeno unfurled six dark fallen angel wings, raising her hands to the overcast sky. Golden bolts of holy lightning rained down upon the Marine sniper towers, collapsing the wooden scaffolding in explosive bursts of silver spark.

Hancock glanced sideways at Rias, an appreciative, competitive glint in her violet eyes. "Not bad for an insolent devil woman."

"I could say the same for a pirate queen," Rias replied with a confident, regal smirk, her Power of Destruction obliterating another barricade.

Between the two women, the entire western flank of the Navy was falling apart.
"""

# -----------------------------------------------------------------------------
# CHAPTER 139: Lightning and Hail Over the Marine Fortress
# -----------------------------------------------------------------------------
chapters[139] = """
The sky above Marineford darkened from iron-grey to pitch black as Nami and Akeno synchronized their elemental authority.

Nami spun the Sorcery Clima-Tact between her fingers, firing high-pressure heat balls and cool balls into the upper stratosphere, while Akeno fed holy fallen angel mana into the condensation layer. The two distinct atmospheric pressures collided with explosive violence, forming a supercell storm directly over the Marine headquarters.

"RAIN TEMPEST: THUNDER DRAGON!" Nami shouted.

Columns of jagged blue lightning forty feet wide slammed down into the plaza, striking the Navy's fortified mortar nests and shattering their heavy barricades. Hailstones the size of cannonballs pelted the advancing foot soldiers, forcing the rear divisions to raise their riot shields and break their firing lines.

From the deck of the Thousand Sunny, Franky adjusted the targeting dials on the lion figurehead.

"SOLDIER DOCK SYSTEM... GAON CANNON... MAXIMUM PRESSURE!"

The Sunny's lion mouth opened wide, illuminating the bay with a blinding sphere of concentrated compressed air. With a deafening roar that shook the ice foundations, the Gaon Cannon fired. The beam of high-velocity air tore through the front courtyard wall, blowing a thirty-foot breach through the reinforced masonry, opening a direct corridor toward the base of the scaffold.

"BREACH CONFIRMED!" Franky cheered, striking his star pose. "CHARGE THE GAP, BROTHERS!"

However, as the dust cleared, the ground began to vibrate with heavy, mechanical stomping.

Emerging from the smoke of the breached wall were five identical, twenty-foot-tall cyborgs clad in dark Marine coats, their glowing red optical sensors scanning the battlefield. Behind them marched Sentomaru, resting his broad axe over his shoulder.

"Pacifistas, target the Straw Hats and the Gremory peerage!" Sentomaru ordered. "Open fire!"

The five Pacifistas opened their mouths, yellow laser energy gathering in their throats.

Before the beams could fire, four blurs of steel crossed the ice.

Sanji was the first to strike, his leg igniting in white-hot flame with *Diable Jambe*, driving his heel into the jaw of PX-1, spinning the cyborg's head completely around in an eruption of sparks. Zoro followed, three black blades humming with Advanced Ryuo as he executed *Three-Sword Style: 1080 Pound Cannon*, slicing PX-2 cleanly across the chest plates.

Kiba and Xenovia moved like twin phantoms. Kiba's holy speed-blade dismantled PX-3's internal circuitry in three blinding thrusts, while Xenovia swung Durandal with both hands, the holy sword cleaving PX-4's titanium shoulder armor in half with a ringing chime of celestial light.

Four Pacifistas collapsed onto the ice, erupting into smoky fireballs.

Sentomaru gaped in horror, his jaw slack. "M-My Pacifistas... Taken down in three seconds?!"
"""

# -----------------------------------------------------------------------------
# CHAPTER 140: Blades Clearing the Path to Ace
# -----------------------------------------------------------------------------
chapters[140] = """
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

Ahead on the platform, Fleet Admiral Sengoku began to glow with a blinding, golden divine light as his body swelled to enormous proportions.
"""

if __name__ == '__main__':
    for ch in range(131, 141):
        text = chapters[ch].strip()
        write_chapter(ch, text)
    print("Arc 4 Part 2 (Chapters 131-140) written successfully!")
