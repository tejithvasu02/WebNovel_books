# enrich_part1_arc5.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS
import full_build_part1_arc5

enrichments = {
    161: """
The courtyard of Kuoh Academy was filled with the lively chatter of morning club activities.

Under the shade of the ancient zelkova trees near the main gate, Sona Sitri stood with her Student Council vice president, Tsubaki Shinra. Sona adjusted her red-rimmed spectacles, her sharp violet eyes softening into a genuine, respectful smile as Issei and Rias approached.

"Welcome back, Issei-kun, Rias," Sona greeted them, bowing with crisp, elegant poise. "We followed the dispatches from Geneva with great interest. The entire Underworld is talking about how the Red Dragon Emperor brokered an alliance that unites the Three Factions with the greatest living pirate Emperor."

Issei smiled, scratching his cheek. "It wasn't just me, Sona. Everyone did their part to stop the bloodshed."

"You are far too modest," Sona chuckled, her tone warm. "By securing Sphinx Island and Kuoh as sovereign protectorate territories, you have effectively removed our town from the threat of rogue demonic skirmishes. Even the High Council in the Underworld had to formally recognize your status as an independent power."

From across the courtyard, Saji Genshirou jogged over, groaning theatrically as he tossed an arm over Issei's shoulders. "Hey, hero! While you were out there cracking Marine fortresses and dining with emperors, I was stuck cataloging budget requests for the anime club! You owe me a bowl of extra-pork ramen after class!"

"Deal, Saji," Issei laughed, bumping his fist against his friend's shoulder.

Later that morning, the Occult Research Club gathered in the quiet warmth of their clubroom. Akeno poured freshly brewed jasmine tea into delicate porcelain cups, the steam curling softly in the morning light. Asia sat near the window, her hands clasped around her cup, looking out over the trees with a peaceful smile.

"It feels so strange," Asia murmured gently. "Only a few days ago, the sky above Marineford was black with smoke and cannon fire. And now, the sun feels so warm and gentle."

"That is what we fought to protect, Asia," Rias said, taking a seat beside Issei on the leather couch. "Peace is not something that happens by accident. It is won by those who refuse to let cruelty reign."

Kiba smiled, resting his hands behind his head as he leaned against the bookcase. "And with the Straw Hats and Whitebeard guarding the sea gates, our home has never been safer."

The morning school bell rang across the courtyard, its clear chimes scattering the sparrows from the eaves. Students hurried up the stone steps toward their homerooms, their laughter ringing through the corridors. Issei adjusted the strap of his schoolbag, exchanging an amused, affectionate glance with Rias before stepping into the warm halls of the academy.
""",

    162: """
Dinner at the Hyoudou residence that evening was an event that defied all laws of normal suburban life.

At the head of the long dining table, Issei's mother beamed with radiant maternal joy, setting down a giant bowl of steaming miso soup alongside platters of seasoned vegetables. "Oh, it warms my heart so much to have our home full of such lovely young ladies! Issei, you must have done something wonderful in your past life to be blessed with such polite and gorgeous friends!"

Hancock froze, her chopsticks hovering in midair as a bright crimson flush raced from her neck to her ears. She dropped her utensils, bowed her forehead directly to the tatami mat with dramatic, imperial reverence, and gasped: "Mother! Your divine words honor this humble servant beyond all measure! I swear upon the sacred serpents of Amazon Lily to be a dutiful daughter and cherish your son for all eternity!"

Issei choked on his mouthful of rice, coughing frantically while Asia hurriedly handed him a glass of cold water. "H-Hancock! Please don't call my mom 'Mother' on the first day!"

Rias smiled with cool, aristocratic grace, politely serving a delicate slice of grilled sea bream to Issei's father. "Do not mind the Empress, Mr. Hyoudou. She is still adjusting to life outside her palace."

Issei's father took a sip of barley tea, nodding with a wistful, tearful grin. "Ah, youth... To think my boy has grown into a man capable of hosting royalty. Eat well, everyone! There's plenty of rice for everyone!"

Irina and Xenovia cheered, immediately reaching for second helpings of pork cutlets, while Koneko quietly nibbled on a sweet red-bean bun near the porch door.

When dinner concluded, the question of sleeping arrangements ignited a fresh round of domestic drama. Hancock insisted on rolling out a silk sleeping mat right beside Issei's futon, declaring it her sacred duty as his betrothed to guard him through the night. Rias, with a serene yet terrifying smile, pointed out that the master bedroom was strictly reserved according to peerage seniority.

"If anyone is sleeping near Issei," Akeno offered with a teasing wink, "we could simply arrange a triple futon in the center of the tatami room. I would be more than happy to keep both of them warm."

Issei's nose began to bleed profusely, prompting Asia to rush forward with a box of tissues, praying aloud for everyone's spiritual purity. From the hallway, Issei's parents watched the chaotic spectacle with fond, amused chuckles, grateful that their son had found such loving companions.

Outside, the crickets of Kuoh chirped gently under the eaves. Issei leaned back against the tatami cushions, listening to the lively laughter of his friends and family, feeling the rare, precious peace of home settle over his heart.
""",

    163: """
Nico Robin traced the geometric glyphs of the four stone rubbings with the tip of her quill, her eyes glowing with scholarly brilliance.

"Look at the celestial markers recorded here," Robin said, turning toward Rias and the others gathered around the oak desk. "The first three rubbings provide latitude, longitude, and elevation based on the ancient star constellations of eight hundred years ago. But without the fourth stone from Elbaf, the coordinates would simply point to an empty vortex in the deep sea."

Rias unrolled an Underworld dimensional celestial chart, placing it directly over Robin's parchment. The magical lines aligned with uncanny, mathematical perfection.

"The fourth stone does not provide a location," Rias noted, her eyes widening as the runic glyphs translated. "It provides a key—a temporal formula for opening a dimensional rift that was sealed during the ancient war."

"Joy Boy left these markers," Robin murmured, a soft, wistful smile touching her lips. "He knew that the World Government would construct the Red Line and flood the earth to keep humanity divided. He wrote these stones not just to guide a pirate crew to gold, but to ensure that whoever reached the final shore would possess the knowledge to tear down the artificial barriers."

Zoro leaned against the doorway, crossing his arms as his single eye studied the deep red carvings. "The stonework on these rubbings... It's the same technique used by the ancient swordsmiths of Wano. The Kozuki clan carved these blocks using blades coated in supreme Conqueror's Haki so that not even an Admiral's cannon fire could scratch them."

Through a resonance mirror on the bookshelf, Trafalgar Law's voice cut through the discussion. "The clan of 'D' has always been called the natural enemies of God. In our family histories, that did not mean fighting against goodness. It meant refusing to bow to divine tyrants who demand absolute submission. Robin-ya, the stones carry the will of an entire civilization that chose extinction over slavery."

Nami leaned over Robin's shoulder, her compass and protractor moving with swift, practiced precision across the navigational chart. "By triangulating the four points, the magnetic fields intersect right beneath the Eye of the Grand Line. It's a hidden current that doesn't register on standard Log Poses because the island itself sits between dimensional layers!"

Chopper and Usopp hovered near the desk with wide, sparkling eyes. "A real island hidden between realities!" Usopp whispered, frantically sketching the glyphs into his notebook. "It's like something out of the brave warrior sagas of Elbaf!"

Luffy leaned over the table, tilting his straw hat back as he stared at the red ink. "A giant party at the end of the world... That's what Joy Boy wanted, right? A place where nobody is hungry, nobody is a slave, and everyone can laugh until their bellies hurt."

Robin smiled, gently resting her hand on Luffy's arm. "Yes, Captain. That was his dream. And now, the map is complete."
""",

    164: """
Inside Issei's mind, Ddraig's deep, ancient voice rumbled with long-buried memories.

*[Partner,]* Ddraig spoke, his voice vibrating through Issei's consciousness. *[I remember the world before the Great Cleansing. The ancient kingdom was not just an island. It was a global commonwealth of humans, fishmen, giants, devils, and dragons. Their technology tapped directly into the core energy of the earth itself.]*

Issei shared the dragon's words aloud with the room. "Ddraig says the Red Line isn't a natural mountain range. It was raised from the ocean floor eight hundred years ago by the twenty kings using forbidden elemental weapons. They raised a ten-thousand-meter wall of red stone around the globe to divide the four seas and drown the lowland continents."

Franky gasped, his metal jaw dropping in genuine shock. "An artificial wall spanning the entire circumference of the planet?! That's... that's madness! But as a shipwright, I can tell you this: anything built by mortal hands can be demolished!"

"And when it falls," Sanji said softly, his cigarette smoke curling toward the ceiling, "the four seas will merge into one unbroken ocean. The All Blue... it wasn't a myth from an old fairytale. It was the original state of the world before the kings built their cage."

Sanji tossed his spent match into an empty ashtray, his gaze distant. "When the Red Line was raised, all the migratory fish populations of the four oceans were cut off from each other. If that wall crumbles into the deep, the currents of North, South, East, and West will rush together at Reverse Mountain. Every species of fish in the world will swim in the same basin. That is the All Blue."

Robin smiled warmly at the cook's quiet passion. "And Fishman Island, which has lived in the perpetual twilight beneath the roots of the Eve Tree, will finally see the real sun."

Zoro cracked his knuckles, a wolfish smirk touching his lips. "Then it sounds like our swords have plenty of stone to cut."

Robin turned to another section of her notes, detailing the three Ancient Weapons. "The ancient kingdom created three deterrents to counter the twenty kings: Poseidon, the sovereign who commands the great Sea Kings; Pluton, the dreadnought buried beneath the foundations of Wano; and Uranus, the high-altitude celestial platform. When the kingdom fell, Uranus was stolen by the founders of the World Government."

Jinbe bowed his head solemnly, his deep voice filled with reverence. "Fisher Tiger dreamed of the day when our people could live beneath the real sun, unhindered by the shadows of the Red Line. If the ancient wall is demolished, Fishman Island will rise naturally to the surface, and the promise between Joy Boy and Poseidon will finally be fulfilled."

"The ancient capital of that kingdom now lies buried directly beneath the foundations of Mary Geoise," Robin added quietly. "Imu built Pangaea Castle on top of the ruins to ensure no one would ever uncover the truth."

"And Uranus sits directly above it," Rias realized, her turquoise eyes sharpening with tactical clarity. "They have weaponized Uranus using stolen divine power to maintain their stranglehold on both dimensions."

"Then we shatter the cage," Issei said, his amber eyes hardening with resolve. "We find Laugh Tale, and we tear down Mary Geoise."
""",

    165: """
Sirzechs Lucifer walked over to the office window, his crimson hair reflecting the dim evening light.

"When the Biblical God perished," Sirzechs continued, his voice heavy with ancient gravity, "His divine essence did not vanish into nothingness. The spark of creation—the primordial authority that dictated the order of light and earth—was stored within an ancient celestial core. Imu, using dark sorcery and ancient technology, claimed that core for himself."

Michael's voice resonated through the communication crystal, filled with deep sorrow. "For eight centuries, that sacred light has been corrupted into an engine of slaughter. The World Nobles call it Uranus, but its fuel is the stolen spark of the Creator. Every time the Mother Flame is discharged, a fragment of reality is permanently unraveled."

Asia looked up, tears glistening in her green eyes as she held her holy cross. "Then... all the people who were destroyed by that light... they didn't just die. Their very existence was erased from the book of life?"

"Yes, child," Michael answered gently. "Which is why this sin cannot be permitted to endure another century. It is our sacred duty to reclaim that stolen spark and lay it to rest."

Sirzechs unrolled an ancient celestial diagram that had been locked within the Lucifer family vault for seven centuries. "The primordial energy that was siphoned from the Creator's passing was split into two components: the core frequency, which stabilized the barrier between realities, and the destructive resonance, which the Celestial Dragons used to build their flying engine. In order to reclaim that essence, we cannot simply destroy Uranus with brute force. If the core detonates uncontrollably, the shockwave will burn away the upper atmosphere across both worlds."

"Which is where our Sacred Gears become vital," Michael added with quiet authority. "The Boosted Gear and the Divine Dividing were forged from the souls of dragons whose wills were anchored to the physical world. By combining Issei-kun's amplification with Vali-kun's reduction, you can stabilize the divine frequency and return it safely to the earth."

Azazel leaned forward, tapping his pen against a blueprint of the stratosphere. "Our research confirms that the weapon suffers from severe containment degradation. Every time it fires, the dimensional fabric tears, causing the global sea levels to rise and triggering seismic ruptures across both worlds. Imu is literally burning the planet's life force to preserve his eternal reign."

Ddraig spoke quietly in Issei's thoughts: *[Partner, remember why the Creator placed us inside Sacred Gears. It was not a punishment. The Lord of Heaven sealed the Heavenly Dragons within human souls because He believed that human compassion, combined with draconic power, would one day save the world from absolute darkness.]*

Issei looked down at his red gauntlet, feeling the ancient soul of Ddraig pulse with righteous fury. The weight of his destiny was no longer just about protecting his friends or proving himself in battle. It was about restoring the light of creation itself.

"A god who hides behind clouds and murders innocent islands isn't a god at all," Issei said aloud, his voice steady and resolute. "It's just a tyrant waiting to be knocked down."
""",

    166: """
The emergency transponder snails in the Student Council room shrieked in frantic, overlapping distress frequencies.

Reports were flooding in from across the globe: the kingdom of Lulusia had been expunged from the maps. A giant, bottomless hole in the middle of the ocean was draining millions of tons of seawater every minute, creating unnatural tidal waves that battered the coastlines of five continents.

Sabo's voice cut through the static on the Revolutionary Army's secure line. "Luffy! Issei! We confirmed the attack! The weapon was deployed from the high stratosphere directly above the Grand Line! The Five Elders issued an internal decree: any nation that questions the World Nobles will face the same cleansing!"

"They're panicking," Rias said, her tactical instincts taking over as she pinned a map of the Red Line to the corkboard. "They know the Tri-Faction Accord has united their greatest enemies. They are using the Mother Flame to terrorize the world into submission before we can march."

Outside the window, the sky flickered with an unnatural red haze, a ghostly aftershock of the atmospheric disruption ten thousand miles away. Even across the dimensional boundary, the ambient mana of Kuoh was trembling, as if the planet itself were groaning under the weight of the stolen divine weapon.

Dragon's voice echoed through the transponder snail, calm, heavy, and resonant with the will of a storm. "For twenty-two years, the Revolutionary Army has liberated islands one by one, watching the World Government retaliate with Buster Calls and secret assassinations. But Lulusia proves that the tyrants are desperate. They are willing to murder millions of their own subjects rather than surrender their illusion of divine rule. We will not allow them to strike another kingdom."

Sabo gripped his steel pipe until his knuckles turned white. "Luffy, the people of Lulusia gave us fresh bread and cheered when we drove off the royal guards. They were good, hardworking people who only wanted to be free. When I watched that sky turn red... I swore on our brotherhood that I would never stop fighting until Mary Geoise is reduced to dust."

Luffy didn't answer with words. He reached up, took off his straw hat, and placed it gently onto the desk. His fists were clenched so tightly that droplets of blood welled beneath his fingernails, but his dark eyes burned with an ancient, terrifying flame.

"They killed innocent people just to show off their shiny toy," Luffy said, his voice dropping to a low, deadly register. "I don't care how big their weapon is. I don't care if they think they're gods. I'm going to punch their teeth down their throats."

Issei stepped beside him, his Boosted Gear igniting with a sharp, piercing chime. "We aren't letting them fire that thing a second time. We strike Mary Geoise before they can recharge."
""",

    167: """
The mobilization orders were carried by winged couriers, transponder snails, and teleportation runes across three dimensions.

At Sphinx Island, Edward Newgate stood at the bow of the Moby Dick, raising his bisento toward the eastern horizon. Behind him, forty-three allied pirate fleets raised their sails in unison, the white skull banners snapping against the gale.

In the waters surrounding Amazon Lily, Boa Hancock stood atop her royal vessel, her violet cape whipping in the sea breeze as two thousand Kuja warrior maidens drew their Haki-infused bows. "For our sovereign! For our freedom! We ride with the dragon!"

From the skies above the Underworld, three hundred crimson-hulled battleships of the Great Houses descended into formation, their magic barrier arrays glowing like aurora borealis across the clouds. Flying alongside them were the silver-armored legions of Heaven, their golden lances gleaming with purifying divine energy.

Down in Kuoh Academy, the Gremory peerage stood ready. Xenovia strapped Durandal to her back; Kiba adjusted his twin blades; Koneko tightened her iron gauntlets; Rossweisse activated her defensive runic matrices.

Jinbe coordinated directly with King Neptune and the Fishman district elders, deploying thousands of armored whale escorts to guard the underwater foundations of the Red Line against falling debris.

Monkey D. Dragon raised the emerald banner of the Revolutionary Army from the peaks of the New World, sending fifty freedom-fighter divisions to storm the Marine transit elevators at the base of the cliffs.

Aboard the Moby Dick, Marco and Vista were distributing special communications talismans provided by Grigori, allowing every allied captain to coordinate in real time across the cloud layer.
"Listen closely, everyone-yoi!" Marco called out, his cyan flames illuminating the main deck. "The World Government's primary defense line consists of twenty-four automated coastal defense batteries mounted directly into the cliff face of the Red Line! These batteries are shielded by heavy Seastone armor plating! Our fleet's mission is to shatter those cannons and draw the Navy's surviving battleships into the southern gulf!"

"And while you draw their fire," Sirzechs's voice chimed through the command network, "the Lucifer flagship and the Gremory elite vanguard will breach the cloud layer from the western stratosphere, bypassing the cliff elevator entirely and establishing a beachhead in the courtyard of Pangaea Castle."

Whitebeard threw his head back, letting out a deep, booming laugh that echoed across three miles of ocean. "Gurararara! A three-pronged strike from sea, sky, and spirit! Let the World Nobles see what happens when free men decide to clean house!"

Edward Weevil and Stussy had even offered auxiliary support from Sphinx Island, ensuring that the civilian sanctuaries remained heavily fortified against any rogue Marine detachments while the main vanguard was engaged.

Luffy adjusted the brim of his straw hat, his boots planted firmly upon the Sunny's deck, staring up toward the towering red clouds with pure, unshakable focus.

Issei took his place at the head of the formation, looking out over the sea of warriors. For eight hundred years, the World Government had ruled through fear and division. Today, the world was standing united as one.
""",

    168: """
The silver flash of Vali Lucifer's wings illuminated the school rooftop as the White Dragon Emperor touched down beside Issei.

Bikou twirled his golden staff, catching an enchanted peach from his satchel, while Kuroka flicked her twin tails, purring lazily near the edge of the parapet. "Nya... Look at all these shiny ships. It feels like we're heading to a festival instead of a war."

"This is no festival, Kuroka," Vali said, his silver armor dissipating to reveal his sharp, calculating gaze. He looked at Issei, his arms crossed over his chest. "Imu's weapon operates on continuous divine fission. If that energy core is allowed to destabilize, it will tear open an uncontrolled void that could consume the planet."

"Then how do we stop it?" Issei asked.

"Our dragons are complementary opposites," Vali explained, a fierce, confident grin curving his lips. "Albion's Divine Dividing can drain and reduce the output of the Mother Flame's core, while Ddraig's Boost can amplify your Ryuo to shatter the external containment housing. Working together, we can dismantle the weapon before Imu can trigger the cleansing protocol."

Arthur Pendragon stepped forward from the shadow of the rooftop stairwell, resting his hand upon the hilt of the Holy King Sword, Collbrande. "The legends of the Grand Line speak of swords forged from meteorites and tempered by the breath of beasts. As a knight who seeks the pinnacle of swordsmanship, I look forward to witnessing the blade of Roronoa Zoro upon the battlefield."

Zoro leaned against the parapet, his single eye glinting with fierce, appreciative interest. "You won't be disappointed, knight. Just make sure you don't get in my way when the Five Elders show their faces."

Kuroka purred softly, floating over to Robin and tilting her head with a mischievous grin. "Nya... you have very clever eyes, human scholar. If you ever want to study ancient demonic spells, I can teach you a few secrets that the devils keep locked away."

Robin laughed with quiet delight, her pen moving gracefully across her notepad. "I would be delighted, Kuroka-san. Knowledge is far more interesting when it is forbidden."

Bikou took a huge bite of his peach, grinning as he tossed another toward Chopper, who caught it with wide, sparkling eyes. "Hey little tanuki, you ever ridden a flying cloud into a fortress before?"

"I'm a reindeer, not a tanuki!" Chopper yelled, munching on the peach. "And yes, we fly all the time!"

Vali stepped up to the edge of the parapet, looking out over the gathering fleet with an amused scoff. "Do not flatter yourself, Hyoudou. I am simply ensuring that the world survives so that our final duel has a grand stage to take place upon."

Inside their minds, the voices of the Two Heavenly Dragons resonated in harmony for the first time in millennia.

*[Albion,]* Ddraig rumbled with quiet respect. *[It seems our hosts have surpassed our ancient foolishness.]*

*[Indeed, Ddraig,]* Albion replied smoothly. *[Let us show the gods of this world what true dragons can achieve when they fight for the living.]*

Issei grinned back, offering his fist to Vali. "Try keeping up with me first, Vali."
""",

    169: """
The deck of the retrofitted Thousand Sunny hummed with an orchestra of engineering and magical power.

Franky stood at the helm, adjusting the newly installed steering levers connected to the Underworld mana drive. "SUUUUPER! All magic pressure valves are holding steady at one hundred percent! The Coup de Burst boosters are primed to vault us ten thousand meters straight into the sky!"

Beside him, Zoro leaned against the mast, carefully running an oiled whetstone along the edge of Wado Ichimonji. The three swords hung securely at his hip, their scabbards gleaming in the afternoon sun. "Ten thousand meters... That means the stairs are going to be a lot shorter this time."

Sanji exhaled a long trail of smoke, adjusting his black cuffs with cool focus. "Make sure you don't get lost on the way up, moss-head. The sky only goes in one direction."

"Shut up, dart-board," Zoro grunted without looking up.

In the sickbay, Chopper was checking crates of enchanted healing salves, assisted by Asia and Rossweisse. "We have enough medicine to treat two whole divisions! Nobody is going to die on my watch!"

Usopp stood on the forward deck, proudly calibrating a row of newly mounted Pop Green catapults reinforced with Underworld explosive runes. "Listen up, everyone! If any Celestial guard tries to fire on our hull, I've got Bamboo Javelins and Impact Wolves ready to blow them right back to their marble villas!"

Brook tuned his violin with a flourish, striking up a lively, soulful rendition of Binks' Sake that echoed across the decks of the accompanying Underworld galleons, lifting the spirits of thousands of brave soldiers.

Rossweisse adjusted the glowing blue barrier runes etched into the Sunny's bulwarks. "Atmospheric friction will be neutralized by the thermal shielding. Once we clear the cloud layer, we will have a direct visual line to Mary Geoise."

Franky pulled the master lever on the newly installed Underworld mana console.
"DOCKING SYSTEMS DISENGAGED! MAGIC ROCKETS PRIMED! THIS IS THE ULTIMATE CARAVEL FLYING SUUUUPER CRUISE!"

Twin streams of brilliant cyan mana and compressed Coup de Burst air detonated from the Sunny's stern with a roar that shook the bay. The wooden ship didn't just glide—it vaulted into the sky like a thrown spear, cutting through the lower cloud layers in a matter of seconds.

Below them, fifty ironclad Underworld battleships rose alongside, their obsidian hulls wrapped in shimmering purple barrier wards that deflected the biting stratospheric frost.

Usopp gripped the forward railing with both hands, his goggles rattling against his forehead as he screamed in ecstatic terror: "WE'RE FLYING HIGHER THAN SKYPIEA! I CAN SEE THE CURVATURE OF THE WHOLE PLANET!"

Nami laughed with pure navigational joy, her orange hair whipping in the fierce updrafts as her Sorcery Clima-Tact traced the atmospheric currents. "All wind patterns are converging directly over Mary Geoise! Hold on to your hats, everyone! We're breaking through the storm front!"

Luffy stood on the lion figurehead, his hands resting on his hips, his wide grin catching the wind as the ship's sails billowed with golden light. "All hands, prepare for takeoff! We're crashing the Celestial Dragons' party!"
""",

    170: """
The night before the final assault was calm, quiet, and wrapped in the peaceful silence of the Gremory gardens.

Issei stood by the marble balustrade, looking up at the glittering expanse of the cosmos. The cool night air brushed against his skin, carrying the sweet scent of jasmine and the faint hum of resting magical engines from the airfield below.

Rias leaned her head against his shoulder, her arm wrapped securely around his waist. "Whatever happens tomorrow upon the Red Line, Issei... I want you to know how proud I am of you. You became the hero who united our families and our worlds."

Akeno walked up, resting her chin softly on his other shoulder, her violet eyes shining with deep tenderness. "You gave us a future to look forward to, Issei-kun. We will be right beside you every step of the way."

Boa Hancock stood at his side, her slender hand gently holding his calloused fingers. Her haughty persona was completely gone, replaced by the pure, unyielding devotion of a woman who had found her destiny. "My kingdom, my heart, and my life are yours, my sovereign. We will watch the dawn together."

Issei looked down at his calloused hands, remembering when he was just an ordinary high school pervert with no goals, terrified of the supernatural world and unsure of his own worth. And now, he stood at the center of a historic alliance between gods, devils, and pirates, carrying the fate of millions upon his shoulders.

"I used to think being strong meant never showing fear," Issei whispered, looking out into the star-filled night. "But being with all of you taught me that true strength comes from wanting to protect the smiles of the people you love."

Rias squeezed his hand, her eyes glistening with sweet, proud tears. "You gave us all a reason to believe in the future, Issei. When this war is over, we will build a home where no one has to fight to prove their right to exist."

Hancock pressed her forehead gently against his shoulder, her breath warm in the freezing night air. "Wherever you walk, my sovereign, Amazon Lily walks with you. My heart will beat for you until the stars themselves go cold."

Akeno rested her cheek against his arm, her gentle smile full of unshakeable peace. "We are your family, Issei-kun. And family always returns home together."

Issei looked at the three extraordinary women who loved him, feeling a deep, immovable courage fill his chest. He reached into his coat, pulling out three small, carved pendants made from azure dragon scales that he had polished by hand.

He placed one gently into Rias's palm, another into Akeno's, and the third into Hancock's trembling fingers.

"These scales carry my breath and Ddraig's protection," Issei said softly, his voice trembling with honest emotion. "No matter how chaotic the battle gets on the Red Line, this bond will guide us back to each other. We are going to win tomorrow. And when the sun rises over the new world, we will build a home where all of us can live in peace."

Rias smiled through sweet tears, closing her fingers tightly around the scale. Hancock clutched the pendant to her chest as if it were the crown jewels of the earth, while Akeno leaned up and pressed a gentle, lingering kiss to Issei's cheek.

The four of them stood together in silence under the vast canopy of stars, listening to the soft rustle of leaves, until the first faint silver light of dawn began to break across the eastern horizon.
"""
}

if __name__ == '__main__':
    for ch in range(161, 171):
        base_text = full_build_part1_arc5.chapters[ch].strip()
        enrich_text = enrichments[ch].strip()
        full_text = base_text + "\n\n" + enrich_text
        
        # Check banned words
        for b in BANNED_WORDS:
            pattern = re.escape(b) if ' ' in b else r'\b' + b + r'\b'
            matches = list(re.finditer(pattern, full_text, re.I))
            if matches:
                raise ValueError(f"Ch {ch} contains banned word '{b}'!")
                
        write_chapter(ch, full_text)
    print("Arc 5 Part 1 (Chapters 161-170) written and enriched successfully!")
