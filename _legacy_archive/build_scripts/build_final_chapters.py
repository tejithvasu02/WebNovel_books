import re
import os
from engine_arc3 import write_chapter, BANNED_WORDS

chapters = {}

chapters[194] = """
Deep in the subterranean stone chambers beneath the country of Wano, the ancient dreadnought Pluton completed its awakening.

Kozuki Momonosuke stood at the elevated wooden helm, his small hands gripping the polished bronze spokes alongside Yamato and Franky. Behind them, the former shogun Kozuki Sukiyaki watched in silence, his carved tengu mask resting against his chest as decades of secret vigil reached their end. The blueprints that shipwright Tom had preserved through the waterways of Water 7 had never been drawn for tyranny. They were the counter-design—a harmonic mechanism conceived eight centuries ago to dismantle the artificial geology that held the world hostage.

"Acoustic frequency tuned to thirty-four hertz, bro!" Franky barked, his cybernetic fingers flying across a copper array of pressure valves and tuning dials. Oil stained his forearms, but his grin was wide enough to split his face. "Tom-san spent his whole life dreaming about a ship that could outrun any sea train. If he could see this old girl's resonant pipes right now, he'd be crying into his wrench! SUUUUPER freedom coming right up!"

Yamato rested the blunt head of their iron club against the deck, horns gleaming under the amber work lanterns. Their breath came fast, ragged with pride. "Oden's journal said this day would come when the drums shook the heavens. The borders of Wano were closed to protect this ship until the dawn arrived. Now the dawn is here. Momonosuke... give the order!"

Momonosuke looked down at the twin crystal gauges pulsing with low green light. His voice wavered for half a breath, then hardened with the bloodline of eight centuries of samurai rulers. "Let the walls of the world fall! Open the gates forever!"

He hauled the primary release lever backward with both hands.

Deep within the ship's keel, twin acoustic resonance chambers discharged. There was no flash of gunpowder and no trail of black smoke. Instead, a deep, rhythmic pulse of ultra-low frequency sonic vibrations rolled into the seabed. The sound was felt rather than heard—a heavy, resonant thrum that traveled straight through the oceanic trenches, skipping along tectonic fault lines like a skipped stone over pond water.

Ten thousand meters high above the sea, the crimson wall of Mary Geoise began to shake.

The stone had stood for eight hundred years, an artificial mountain ridge raised by ancient conquerors to partition humanity into four obedient quadrants. But basalt had natural harmonic limits, and Pluton's frequency matched those limits with absolute precision. A hairline fracture appeared along the northern ramparts. Within five seconds, that single line split into tens of thousands of vertical fissures, groaning under stresses that no masonry could withstand.

With a long, rolling roar that traveled through the ocean like thunder, the great barrier gave way.

Millions of tons of crimson rock slid downward into the deep ocean trenches. The dust rose in a golden cloud that caught the midday sun before dissolving into the spray of cascading waterfalls. Where the dividing wall had loomed since the Void Century, an open, level strait fifty miles wide connected the four seas into one continuous, uninterrupted body of water.

Aboard the Thousand Sunny, riding the gentle swell near the southern mouth of the breach, Jinbe held the helm firmly, his webbed hands feeling the subterranean tremor settle into a calm, rhythmic pulse. Beside him, Nami stared at her triple-dial Log Pose. The needles, which had spun erratically for minutes, gently floated to rest, pointing toward open water in every direction.

Luffy clutched his straw hat to his chest, standing on the lion's head. The sea wind blew straight through the opening from the East Blue, carrying the scent of fresh salt spray and blooming citrus groves.

"Hey, Zoro," Luffy whispered, his dark eyes wide and shining with wonder. "Do you smell that?"

Zoro leaned his shoulder against the mainmast, his single eye scanning the wide, blue opening where a wall of red stone had stood only moments before. He touched the hilt of Wado Ichimonji with a calloused thumb, his lips twitching into a quiet, crooked smile. "Yeah. East Blue wind. Been a while since it blew this far south."

Robin stepped out from the library door, her fingers resting lightly on the varnished doorframe. Tears welled in her blue eyes as she watched the dust drift away into the sunlight, murmuring a silent word of gratitude to the scholars who had died so that this sky could be seen.

Franky leaned over Pluton's secondary console in Wano, wiping greasy tears from his eyes with his sleeve, while Momonosuke fell to his knees on the deck, weeping openly for his parents and the long winter of his homeland that had finally turned to spring.
"""

chapters[195] = """
The four seas did not collide with violence. As the last traces of pulverized stone settled into the ocean floor, the waters met with the soft, rushing murmur of an ancient reunion.

The warm, gentle currents of the East Blue slipped through the fifty-mile gap, blending with the wild, salt-crusted gales of the North. The deep sapphire swells of the West drifted inward, mingling with the nutrient-rich depths of the South Sea. For eight hundred years, these waters had been severed by artificial stone and dead calm belts. Now, free of obstruction, they swirled together in a wide, circular basin of brilliant turquoise where the sun reflected like scattered diamonds.

Aboard the Thousand Sunny, Sanji stood at the port railing, staring down into the clear water. The cigarette between his lips burned down to the filter, unheeded, before dropping onto the wooden deck.

Beneath the ship's hull, the sea was alive in a way no living person had ever witnessed.

Blue-finned elephant tuna from the cold bays of the East Blue swam shoulder-to-shoulder with striped salmon from the northern ice floes. Below them, rare golden sea bass from the south darted through thick kelp beds alongside bioluminescent Grand Line eels and white reef carp from the West Blue. They did not fight; they moved together in shimmering, synchronized ribbons of silver and gold, feeding on the rich upwelling of newly mingled currents.

Sanji slowly sank to his knees, his hands gripping the varnished railing until his knuckles went pale. His mind raced back through the years—to a barren, storm-lashed rock in the East Blue, to an old pirate named Zeff who had severed his own leg so that a starving boy could live, and to the dream they had shared over half-burnt stew.

Tears spilled hot and silent down his cheeks, dripping onto the clean wood of the deck.

"It's here..." his voice cracked, barely louder than the lapping tide. "It really exists, old man... Zoro... Luffy... look at the water. Just look at it."

Zoro walked up behind him, carrying an unopened earthenware jug of Bizen sake. He set the jug down near Sanji's knee with a dull clunk, then rested his palms on the rail, his single eye tracing the vibrant schools of fish weaving beneath the hull.

"Told you you'd find it, idiot cook," Zoro murmured quietly, the usual edge gone entirely from his voice. "Quit crying on the deck. You're getting salt water on the timber."

Sanji gave a watery laugh, scrubbing his face with his sleeve. He stood up on shaking legs, grabbed the sake jug by the neck, and sprinted straight into the galley.

Within forty minutes, the dining table on the upper deck was covered in steaming porcelain platters. Golden-fried calamari tossed with sea salt from Loguetown, grilled fillets of King Salmon seasoned with North Blue herbs, delicate carpaccio made from southern bass, and a sprawling tureen of seafood bouillabaisse that sent a fragrance of saffron, garlic, and ocean broth drifting across the entire bay. Beside each plate, Sanji placed delicate citrus tarts topped with candied tangerine peel from Nami's grove.

Luffy did not wait for spoons. He plunged both hands into the tureen, scooping up three bowls' worth of broth and shellfish in a single gulp, his face turning bright red with pure bliss.

"SANJI!" Luffy bellowed, broth dripping down his chin as he banged his fists on the wooden table. "THIS IS THE BEST THING ANYONE HAS EVER COOKED IN THE WHOLE ENTIRE WORLD!"

Nami took a slow, delicate sip from her spoon, her eyes softening as she leaned back against her chair. "It tastes... complete. Every flavor supports the other. There's no bitterness at all."

"That's because the sea isn't fighting itself anymore," Sanji said, pouring chilled white wine into glasses for Nami and Robin. He leaned against the doorframe, lighting a fresh cigarette with hands that were finally steady. "Every current has a home now. Eat as much as you want. There's plenty more in the sea."

Chopper swallowed a spoonful of hot chowder, his reindeer antlers trembling with sheer happiness. "Sanji! This soup has so many vitamins, it could cure every cold on Drum Island!"

Usopp and Chopper linked arms, singing a loud, nonsensical song about golden fish and flying noodles, while Zoro raised his wooden cup in a silent, respectful toast to the cook across the crowded, laughing table.
"""

chapters[196] = """
From the sparkling turquoise depths of the newly opened strait, the ocean floor began to rumble with the gentle motion of giants.

Guided by Princess Shirahoshi's soft, melodic humming, five ancient Sea Kings surfaced around the mouth of the breach. Their wide, reptilian heads crested the water without malice, their thick leather harness lines taut behind them as they towed the ancient ark Noah upward from the dark trenches of the seabed.

The ark's timber hull, preserved for eight hundred years in the deep ocean, broke into the sunlight with a long, rolling wash of white foam.

Aboard the decks of the ark, five million Fishmen and Merfolk stood side by side. For centuries, their ancestors had lived ten thousand meters beneath the surface, viewing the world above only through the pale, filtered glow of the sunlight tree Eve. Now, as the vessel leveled out on the open sea, they raised their faces into the direct, unfiltered warmth of the sun.

Children pointed webbed fingers toward the clouds, gasping at the blue sky. Elderly citizens fell to their knees on the weathered pine boards, touching the dry wood and weeping tears of quiet gratitude. Little mermaids laughed as they leaned over the bulwarks, splashing their tails in the sunlit surface waves.

Princess Shirahoshi sat upon a sun-warmed coral shelf near the shallows, laughing with pure delight as small wooden dinghies rowed out from nearby human fishing villages. Human children, their eyes round with admiration, tossed garlands of yellow island lilies and sweet hibiscus blossoms onto the surface of the water, surrounding the mermaid princess in a floating garden of perfume and color.

Camie and Pappag stood on Noah's lower observation deck, marveling at the brightness of the sky. Nearby human sailors offered baskets of sweet peaches and red plums, exchanging them for sea shells and pearl ornaments with the Fishman elders in effortless, smiling commerce.

"Thank you!" Shirahoshi called out, waving both hands with tears shining on her eyelashes. "The sun is so warm... It feels like a hug from the sky!"

On the sandy shoreline nearby, King Neptune leaned his heavy frame against his golden trident. Beside him stood Jinbe, arms folded across his chest, his blue skin gleaming under the open heavens. Prince Fukaboshi and his brothers stood at attention, their expressions solemn yet shining with peace.

"Eighty years of dreaming, Jinbe," Neptune murmured, his voice rumbling like distant surf. "Otohime used to tell the young ones in the district that one day, our people would see the true clouds with their own eyes. To think an old coot like me would live to see her words come true."

Jinbe smiled, dipping his webbed hand into the clear water where fish of four oceans swam around his fingers. "The wall was only ever in the hearts of those who ruled, your Majesty. When the sun shines on the water, it makes no distinction between scales, feathers, or skin. Fisher Tiger climbed that red stone with his bare hands in the dark, bleeding for every step. Today, our children sail through the front door in broad daylight. They can rest easy now."

Across the dimensional boundary in Kuoh Town, the stabilization of reality completed. The jagged spatial cracks that had threatened to tear the human city apart during the Void crisis settled into serene, permanent transit gates framed in white marble and enchanted wisteria vines. Kuoh Town blossomed into a bustling, vibrant sanctuary where humans, devils, fallen angels, and travelers from the Grand Line walked shoulder-to-shoulder through open-air markets, trading spices, spellbooks, and sea charts in effortless harmony.

In the courtyard of Kuoh Academy, Rossweisse and Akeno guided students through introductory navigation spells, while Fishman merchants demonstrated water-weaving techniques to young devil nobles, their laughter ringing out under the afternoon sun. Sirzechs Lucifer and Grayfia walked quietly through the town square, marveling at how naturally the children of different worlds shared bread and books without a single word of prejudice.

At the central transit pavilion in Kuoh Town, Sona Sitri and Tsubaki Shinra organized the reception kiosks with meticulous care. Devil students handed out maps of the town printed in three languages, while visiting Merfolk merchants set up stalls selling bioluminescent coral trinkets and deep-sea sea-salt caramels. The fear that had once shadowed human-devil relations had dissolved beneath the laughter of children trading toys in the afternoon sunshine.
"""

chapters[197] = """
One month after the collapse of the Red Line, the Council of Global Harmony gathered in the newly founded harbor city of Dawnfall.

The city had risen upon the gentle green terraces where the red stone had once blocked the horizon. Its white marble pavilions opened directly onto the sparkling waters of the All Blue, cooled by the crosswinds of four united oceans. Representatives from every race, kingdom, and faction filled the outdoor amphitheater under flags bearing the crossed symbols of the dragon, the sun, and the olive branch.

At the center of the broad marble dais, Nico Robin stood behind a podium of polished teak. Her scholarly voice, amplified by golden transponder speakers, carried over the audience of two hundred thousand delegates with calm, absolute authority.

"We assemble today not under the mandate of conquerors or gods," Robin read, her fingers resting lightly on the parchment, "but by the sovereign will of free peoples. By this accord, slavery in all its forms is abolished eternally across all territories, seas, and dimensions. Navigation through the All Blue shall remain unhindered by tolls, blockades, or imperial decree. And every sentient race—human, Fishman, Mink, devil, angel, and fallen—shall hold equal voice within this Council."

King Cobra of Alabasta, seated in his wheeled chair with Princess Vivi by his side, dipped an eagle feather pen in dark ink and signed his name to the parchment. His aged hand was steady, fulfilling the promise the Nefertari family had guarded in secret for eight centuries. King Riku of Dressrosa, King Dalton of Sakura, and King Neptune added their royal seals in solemn succession.

Beside them, the leaders of the Three Factions stepped forward. Sirzechs Lucifer, Seraph Michael, and Governor General Azazel signed on behalf of the Underworld, Heaven, and Grigori. Monkey D. Dragon and Sabo pressed the crimson stamp of the Revolutionary Peoples' League beside the signature of Edward Newgate, who signed for the free maritime fleets with a wide, toothy grin.

When the final seal was stamped, the entire amphitheater rose to its feet in a standing ovation that shook the marble columns with thunderous applause.

Beside Whitebeard stood Marco the Phoenix and Portgas D. Ace, their faces bright with satisfaction. Ace adjusted his orange hat, grinning as he watched his father's broad hand stamp the white paper. For two decades, the Whitebeard Pirates had sailed under the Jolly Roger to give their brothers a family that the world denied them. Now, under the light of Dawnfall, that family was recognized by every free nation under heaven. Hancock's Kuja warriors stood in crisp formation along the eastern parapet, their crimson capes rippling in the ocean breeze alongside the Gremory household guard, their spears lowered in peaceful salute.

Sirzechs stepped toward the center of the stage, holding an ornamental collar forged from celestial silver and red dragon scale. He turned to face Issei Hyoudou, who stood clad in a sharp charcoal coat trimmed with azure embroidery, flanked by Rias Gremory and Boa Hancock.

"By unanimous accord of every free nation, fleet, and faction," Sirzechs announced, placing the silver chain around Issei's shoulders, "we confer upon Issei Hyoudou the title of Dragon Sovereign of Both Worlds—not as a ruler of men, but as an eternal guardian of the dawn."

Vali Lucifer leaned against a nearby pillar, his arms crossed over his chest. A faint, genuine smirk crossed the White Dragon's lips as he raised two fingers in salute to his rival and brother.

Issei looked out at the vast sea of faces—humans, devils, merfolk, and pirates, all smiling under the open sky. He touched the cool silver medallion resting against his chest, clearing his throat before speaking into the transponder snail.

"I didn't start this journey to become a sovereign," Issei said, his voice steady, carrying none of the boastful vanity of old emperors. "I was just a normal guy who loved his friends and wanted everyone to have a tomorrow where they could laugh, eat good food, and love who they wanted without fear. Peace isn't something a king hands you from a throne. It's something we build together, every morning, by choosing kindness over anger. As long as I have breath in my lungs, my fire belongs to your freedom."

Rias took his left hand, her turquoise eyes shining with proud tears, while Hancock rested her palm gently against his right arm. The cheers of two hundred thousand voices rose into the blue sky, rolling across the All Blue like a wave of pure joy. Azazel gave a low chuckle from the front row, nudging Dragon with his elbow: "Not a bad speech for a kid from Kuoh, eh?"
"""

chapters[198] = """
The diplomats, kings, and faction leaders remained in Dawnfall to draft the trade charters of the new era, but the sea called to those who had won it.

The Thousand Sunny cut through the sapphire waters of the All Blue under a cloudless morning sky. Her white sails, stitched with the grinning straw hat skull, bellied out in the crisp, steady wind blowing straight from the East Blue into the New World.

On the upper lawn deck, Nico Robin sat at a small round table under the orange trees. A leather-bound volume rested before her, its pages filled with the complete, unedited True History of the World, compiled from the Rio Poneglyphs of Laugh Tale. Courier birds were already winging their way across four oceans, carrying printed copies to every school, library, and village on the planet. The truth of the Void Century was no longer a forbidden secret buried under blood; it belonged to every child who wished to read it.

Robin closed the book, resting her fingertips upon the dark leather cover. She looked up at the endless blue sky, whispering softly toward the horizon: "Mother... Professor Clover... scholars of Ohara. The fire you lit never went out. The world knows the truth now."

A few paces away, Nami sat at her drafting desk, her ink pens flying across a large sheet of fresh vellum. She was drawing the new world chart—a single, continuous ocean where shipping lanes flowed freely between islands without the dead borders of the Calm Belt. A bright, triumphant smile lit her face with every stroke.

"No more dead zones," Nami said aloud, dipping her pen in golden ink. "Any merchant boat or explorer can cross from the South Sea to the North without risking their lives in the calm. The whole world is connected."

Near the galley door, Franky was tuning the engine exhausts with an oversized wrench, humming a jaunty tune, while Brook played an upbeat rendition of Binks' Sake on his violin. Chopper and Usopp were leaning over the bow railing, testing a new type of floating lure made from pop greens, laughing as colorful reef fish leaped out of the water to snap at the bait.

Above the mainmast, flock upon flock of South Birds and white albatrosses wheeled through the warm air, dipping low over the Sunny's wake. Chopper ran across the lawn deck with his medical satchel bouncing against his hip, holding up a notebook of newly discovered coastal herbs that only grew where the four oceans met. Jinbe adjusted the heavy bronze wheel with a gentle touch, laughing from deep within his chest as the ship sliced through the calm turquoise current without dragging or shuddering.

Standing tall upon the Sunny's lion figurehead, with his straw hat tilted against the wind and his red vest flapping open, Monkey D. Luffy looked out over the open horizon.

Across every sea, from the fishing villages of the East Blue to the grand ports of the Underworld, the newspapers had already delivered the headline: with the World Government dissolved and Laugh Tale conquered, Monkey D. Luffy was officially recognized as the KING OF THE PIRATES.

"Hey, Luffy!" Nami called out, leaning over her drafting board with a grin. "The wind is shifting toward the southwest! What's our next destination?!"

Luffy turned around on the figurehead, his hands resting on his hips, his wide, toothy grin stretching from ear to ear. His dark eyes sparkled with the same wild, untamed thirst for adventure that had driven him out to sea from Foosha Village ten years ago.

"Destination?" Luffy laughed, his voice ringing across the sunny deck. "Who cares! The world is five times bigger now, and there are islands out there that nobody's ever seen! Wherever the wind goes, that's where we're going!"

Zoro tossed a fresh green apple up toward the figurehead. Luffy caught it in his teeth, crunching into the sweet fruit with a loud laugh.

"You heard the captain," Zoro said, resting his hand on the hilt of his sword as Jinbe adjusted the wooden wheel. "Trim the sails, cook. We've got a lot of ocean to cross."

Sanji blew a thin ring of smoke toward the rigging, stepping over to the halyards with a smirk. "Don't order me around, moss-head. But yeah... let's see what's past that cloud."

The crew's laughter rose in unison, carrying out across the borderless sea toward the waiting horizon.
"""

chapters[199] = """
The celebration that followed the liberation of the world lasted for seven unbroken days and nights, known forever after as the Grand Banquet of All Worlds.

It took place across multiple lands simultaneously, connected by open transit gates and free sailing routes. But the true heart of the festival beat in the gardens and streets surrounding Kuoh Academy.

Along the main boulevard of Kuoh Town, Sanji and Chef Salt from the Baratie had constructed an outdoor kitchen that stretched for three blocks. Roasting pits turned whole twenty-ton sea beasts caught in the All Blue, basted in sweet honey sauces and cracked island pepper. Tables groaned under platters of glazed pork ribs, towers of cream-filled pastries, and endless casks of northern ale.

On the academy lawn, an eating contest of apocalyptic proportions was underway. Luffy, Ace, and Sabo were seated side by side at a low pine table, shoveling glazed beef ribs into their mouths with both hands at blinding speed. A crowd of several hundred human and devil students stood around them, shouting and cheering as the pile of polished bones grew six feet high.

"Hey! Ace is sleeping again!" Sabo shouted through a mouthful of meat, pointing his fork.

True to form, Ace had fallen face-first into a bowl of potato salad, snoring loudly for ten seconds before jerking upright, wiping mustard from his nose, and grabbing another sausage without missing a beat. "I wasn't sleeping! I was resting my jaw!"

Luffy swallowed a whole roast ham whole, his belly swelling like a basketball before his rubber body snapped it back into shape. "More meat! Sanji, bring another cow!"

Beneath the shade of a flowering cherry blossom tree near the old school building, Edward Newgate and Red Hair Shanks sat on heavy wooden benches, clinking barrel-sized cups of Bizen sake with Governor General Azazel.

"GURARARARA!" Whitebeard's booming laugh shook the pink blossom petals loose from the branches, showering them down upon his shoulders. "To think the brat from Foosha Village would really pull it off! New Era, my foot! You're looking at the old man who lived to see it, Red Hair!"

Shanks wiped foam from his red beard, his gray eyes shining with warm amusement. "I bet an arm on him, Newgate. Looks like the payout was pretty good."

In a quiet stone pavilion near the rose gardens, Boa Hancock, Rias Gremory, and Akeno sat around a low marble table, sipping sweet tea from the Underworld and sharing plates of confectioner's sweets. The fierce jealousy that had marked their early encounters had softened into an easy, affectionate camaraderie, forged through months of shared peril and mutual devotion.

"He ate six whole platters of dumplings before coming out here," Rias said with an affectionate sigh, watching Issei across the lawn. "His mother was worried he'd burst."

"A dragon requires sustenance, Rias," Hancock replied smoothly, a delicate smile gracing her porcelain face. "Though I admit, his appetite in battle is far more dignified than his appetite at dinner."

Akeno giggled into her palm, leaning her head on Rias's shoulder. "Fufufu... That's what makes him our Issei, isn't it? He gives everything he has, whether he's fighting an elder god or eating barbecue."

Nearby, Xenovia and Kiba were engaged in a friendly sword sparring match on the lawn, their blades clicking in rhythmic, playful circles as devil children cheered. Koneko sat on a low stone wall, munching contentedly on a skewer of grilled sweet dango while watching the match with half-lidded, peaceful eyes.

On the far lawn near the old archery range, Monkey D. Garp sat cross-legged on a woven straw mat, tossing handfuls of senbei rice crackers into his mouth while laughing heartily with Sengoku and Vice Admiral Tsuru. Garp watched Luffy, Ace, and Sabo wrestling over the ham with a fierce, tearful pride in his aged eyes, muttering about how his crazy grandsons had turned the whole world upside down and made it better in the process. Nearby, Gasper and Kiba were handing out sweet cider to younger students from Kuoh Academy, their laughter blending into Brook's jaunty violin tunes.

Issei stood on the edge of the courtyard, holding a cup of sweet cider. He watched his parents chatting cheerfully with King Neptune and Jinbe, saw his school friends laughing with pirate quartermasters, and listened to the distant sound of Brook's violin weaving through the laughter of thousands.

He felt Ddraig hum quietly within the green gem on his left wrist, peaceful and content. Everything they had bled for was right here, alive in the sun.
"""

chapters[200] = """
Six months after the Grand Banquet, the Hyoudou residence in Kuoh Town rested in the quiet, golden amber of a late spring twilight.

The backyard garden was fragrant with blooming jasmine and the pale pink blossoms of the cherry trees. Earlier that afternoon, a historic ceremony had taken place—a private multi-wedding celebrated in the presence of family, closest friends, and dignitaries from three realms. Issei Hyoudou was formally united with Rias Gremory, Akeno Himejima, Asia Argento, Xenovia Quarta, Koneko Toujou, and Boa Hancock, weaving together the bloodlines of the House of Gremory, Amazon Lily, and the Dragon Sovereign.

Issei stood on the quiet second-floor balcony of his childhood home, resting his forearms against the dark wooden railing. He wore a simple linen shirt open at the collar, the cool evening breeze ruffling his dark hair. Below in the garden, the gentle murmur of conversation drifted upward—his father sharing a laugh with Gorou and Sirzechs over a bottle of sake, his mother showing old photo albums to Princess Shirahoshi and Margaret, while Grayfia gently poured tea for the elder Kuoh neighbors.

On his left wrist, the Boosted Gear rested quietly, its emerald jewel pulsing with a faint, steady heartbeat of green light.

*[Well done, partner,]* Ddraig's voice resonated softly within his mind, stripped of all ancient wrath, filled with deep, fatherly warmth. *[From a clumsy boy who couldn't even throw a punch without falling over, to a sovereign who broke the chains of two worlds. It has been the highest honor of my long existence to share a soul with you.]*

Issei smiled, touching the smooth crystal of the sacred gear with his thumb. "Thanks, Ddraig. For not giving up on me when I was weak. For teaching me how to protect what matters."

*[We protected it together, kid,]* the Red Dragon Emperor chuckled softly. *[Now go on. You have better company than an old dragon tonight.]*

A soft, warm hand slipped into Issei's right palm.

Rias stepped up to the railing beside him, her crimson hair catching the last golden rays of the setting sun. She wore a graceful dress of cream silk, a simple silver band gleaming on her left ring finger. She leaned her head gently against his shoulder, looking out across the quiet rooftops of Kuoh Town.

"Quiet out here," Rias murmured softly, her fingers tightening around his.

"Just thinking about how far we've come," Issei replied, resting his chin against her hair. "Sometimes I still feel like the perverted idiot sitting in the back row of class 2-B."

"You were never just that, Issei," Rias whispered, looking up into his brown eyes with fierce, tender pride. "You were the boy who looked at a devil princess and saw a person who needed saving. You gave all of us a future."

The balcony door opened softly. Akeno, Asia, Xenovia, Koneko, and Hancock stepped out into the twilight, their eyes soft and warm as they gathered around their husband.

Asia pressed her cheek gently against his chest, her small hands resting over his heart. "Thank you for giving us a home, Issei-san. A real home where we can all be happy."

Xenovia rested her hand against his back, smiling with quiet confidence. "My sword has always belonged to you, lord husband. But tonight, it feels good to just be Xenovia."

Koneko leaned into his side, holding two of his fingers in her small hand, purring with quiet, contented rhythm. "You did good, senpai. You're the best."

Hancock stood at his left side, her arms wrapping around his bicep, her dark eyes shining with pure, unyielding devotion. "Wherever your path leads across the seas or the heavens, my beloved, Amazon Lily and my heart walk with you forever."

Akeno leaned in, brushing a soft, tender kiss against his cheek, her voice a warm whisper against his ear. "We're all here, Issei. Forever."

Issei looked at the women standing with him under the first stars of the evening. His heart felt full, peaceful, and anchored in a way no battle could ever shake. The struggles against stray devils, fallen angels, ancient warlords, and the void itself had led to this quiet veranda.

"Thank you," Issei said softly, his arm wrapping securely around Rias's waist as he drew them all closer. "I promise... I'll protect this dawn with everything I have."

Above them, the evening sky deepened into a velvet canopy of brilliant, clear stars, watching over a world that was finally, truly free.
"""

if __name__ == '__main__':
    for ch in range(194, 201):
        text = chapters[ch].strip()
        
        # Check banned words
        for b in BANNED_WORDS:
            pattern = re.escape(b) if ' ' in b else r'\b' + b + r'\b'
            matches = list(re.finditer(pattern, text, re.I))
            if matches:
                raise ValueError(f"Ch {ch} contains banned word '{b}'!")
                
        write_chapter(ch, text)
    print("Chapters 194-200 written successfully!")
