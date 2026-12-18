import re

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_23.py"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

# Ch 225
p225_old = """Riser drove his open palms forward, meeting the beam of non-existence head-on.

The collision of two cosmological absolutes produced a deafening, bell-like ring that shook the entire planet. The space around Riser's boots fractured into web-like cracks of golden light as his Luciferian reality-anchor rooted his existence directly to the foundation of creation. The violet erasure beam washed over his arms, but his Anti-Outer Flame flared with blinding, white-hot intensity, refusing to be unmade.

Beneath his white silk sleeves, Riser's forearms smoked with heat exceeding ten million degrees, but his stance did not yield a single inch.

"Your math cannot delete a sovereign will, Regalzeva!" Riser roared through the blinding glare, his amber eyes blazing like dual supernovas. "Now feel the weight of an unbroken soul!\""""

p225_new = """Through the third slot of his spiritual vessel—Ember-Sight—Riser looked past the violet glare and deep into Regalzeva's primary computational core. He saw the spectral records of thousands of foreign galaxies that had been harvested over eons: quiet, lifeless worlds where living creatures had been deconstructed into silent data arrays, preserved in cold stasis without laughter, tears, or dawn.

"You call that perfection," Riser whispered, his voice carrying the deep, unyielding fury of a protector. "You took the vibrant, chaotic songs of creation and compressed them into a graveyard of numbers. But this world has a heartbeat. We will not be your silence."

Riser drove his open palms forward, meeting the beam of non-existence head-on.

The collision of two cosmological absolutes produced a deafening, bell-like ring that shook the entire planet. The space around Riser's boots fractured into web-like cracks of golden light as his Luciferian reality-anchor rooted his existence directly to the foundation of creation. The violet erasure beam washed over his arms, but his Anti-Outer Flame flared with blinding, white-hot intensity, refusing to be unmade.

Beneath his white silk sleeves, Riser's forearms smoked with heat exceeding ten million degrees, but his stance did not yield a single inch. The Great Red dream mark burned like an untamed furnace upon his spiritual core, feeding infinite conceptual stamina into his meridians.

"Your math cannot delete a sovereign will, Regalzeva!" Riser roared through the blinding glare, his amber eyes blazing like dual supernovas. "Now feel the weight of an unbroken soul!\""""

code = code.replace(p225_old, p225_new)

# Ch 226
p226_old = """High above, Riser stepped through the shower of burning debris, his golden wings carrying him closer to the exposed singularity core.

"Your laws are unwoven, machine," Riser said, his baritone cold and resolute. "Your math has failed. Now prepare to face the verdict of the world you sought to erase."
"""

p226_new = """Every plate that shattered released a trapped fragment of stolen cosmic mana, returning vitality to the surrounding dimensional fabric. Riser observed the unweaving with absolute analytical clarity. He recognized that the Anti-Outer Flame was not merely destroying the machine god's defenses; it was restoring natural order. By reintroducing the concept of thermal entropy and living dawn into an environment dominated by artificial stasis, the foreign technology was forced to obey the fundamental laws of nature.

The superconducting conduits along Regalzeva's outer hull began to blow out in cascading electrical fireballs, spewing white-hot plasma across the clouds. The machine god attempted to reroute power through tertiary backup matrices, but Riser's solar corona was already saturating the hull, burning away the digital code before the circuits could close.

High above, Riser stepped through the shower of burning debris, his golden wings carrying him closer to the exposed singularity core.

"Your laws are unwoven, machine," Riser said, his baritone cold and resolute. "Your math has failed. Now prepare to face the verdict of the world you sought to erase."
"""

code = code.replace(p226_old, p226_new)

# Ch 227
p227_old = """In the center, Ravel and Mihae smiled with fierce, proud joy as their logistical and healing matrices hummed in absolute perfection.

High above, Yubelluna adjusted her grip upon her jewel-topped staff, her dark violet eyes fixed upon the burning flagship above.

"Hold the line, my sisters!" Yubelluna commanded, her voice ringing across the clouds with sovereign authority. "Our King is about to extinguish their god! We will give him the clear sky he deserves!\""""

p227_new = """In the center, Ravel and Mihae smiled with fierce, proud joy as their logistical and healing matrices hummed in absolute perfection.

When an elite alien assault crawler attempted to deploy an orbital suppression lance against their rear line, Shuriya's red-hot basalt chains whipped out like coiled vipers, wrapping around the cannon barrel and jerking the weapon skyward. In the same heartbeat, Burent fired two armor-piercing cold-iron bolts through the crawler's guidance core, while Marion's silver wires hoisted the burning chassis into the path of an advancing destroyer, causing both war machines to detonate in a glorious blossom of golden fire.

Ile, Nel, Ni, Li, and Mira sealed the surrounding airspace with interlocking elemental wards, ensuring that not a single piece of shrapnel could reach the medical platform. Every retainer moved with the unshakeable harmony of a household forged through fire and mutual devotion. Exactly fifteen retainers standing unbroken at the threshold of the cosmos.

High above, Yubelluna adjusted her grip upon her jewel-topped staff, her dark violet eyes fixed upon the burning flagship above.

"Hold the line, my sisters!" Yubelluna commanded, her voice ringing across the clouds with sovereign authority. "Our King is about to extinguish their god! We will give him the clear sky he deserves!\""""

code = code.replace(p227_old, p227_new)

# Ch 228
p228_old = """Yubelluna lowered her arms, wiping the blood from her lip with the back of her lace glove. She looked up through the smoke toward Riser's ascending silhouette, a radiant, breathless smile illuminating her beautiful features.

"The sky is clear, my King," Yubelluna whispered softly into the wind, knowing he could hear her through their soul-circuit. "Go. Burn their god.\""""

p228_new = """Yubelluna lowered her arms, wiping the blood from her lip with the back of her lace glove. She looked down at her open hands, seeing the gentle white-gold embers dancing across her fingertips. For years, she had wondered what her ultimate role in House Phenex would be. She was not a brute warrior like Siris, nor an analytical strategist like Ravel. But in this singular moment, holding the sky against an alien dreadnought, she understood.

She was the anchor of his heart. As long as she stood beneath his wings, Riser would never have to look back. He could fly forward with total, unhesitating freedom, knowing that his home was protected by a Queen who would burn the void itself to keep him safe.

She looked up through the smoke toward Riser's ascending silhouette, a radiant, breathless smile illuminating her beautiful features.

"The sky is clear, my King," Yubelluna whispered softly into the wind, knowing he could hear her through their soul-circuit. "Go. Burn their god.\""""

code = code.replace(p228_old, p228_new)

# Ch 229
p229_old = """In the presence of that aura, the ten thousand geometric barrier plates began to tremble.

Riser stepped off the edge of the catwalk, walking upon the empty air as if ascending a grand marble staircase in his ancestral palace in Lilith.

"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""

p229_new = """The walls of the grand cathedral-chamber began to buckle and groan under the immense spiritual density of Riser's presence. The alien alloy, which had absorbed the divine lightning of Zeus without a scratch, began to glow cherry-red, then liquid gold. The data conduits running along the ceilings ruptured, showering the chasm with sparks of dying silver static as the machine god's internal communication network was incinerated by solar heat.

Every step Riser took forward sent a visible pulse of white-gold light rippling through the fabric of space. The cold, mechanical void that Regalzeva had cultivated for ten billion years was being forcibly re-seeded with the warmth of a living star.

In the presence of that aura, the ten thousand geometric barrier plates began to tremble.

Riser stepped off the edge of the catwalk, walking upon the empty air as if ascending a grand marble staircase in his ancestral palace in Lilith.

"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""

code = code.replace(p229_old, p229_new)

# Ch 230
p230_old = """The path was open.

Hovering directly before Riser was the naked, pulsing singularity—the black heart of Regalzeva's existence in this reality. The event horizon twisted and groaned, radiating the freezing chill of the absolute void.

Riser did not hesitate.

He reached forward with both hands, planting his bare palms directly onto the surface of the black singularity."""

p230_new = """The path was open.

The cavernous cathedral of the dreadnought was completely silent now, save for the crackle of burning stardust and the deep, steady pulse of Riser's crucible. The cold machinery had fallen away, leaving only the raw confrontation between the soul of a living sovereign and the black heart of an alien empire.

Hovering directly before Riser was the naked, pulsing singularity—the core of Regalzeva's existence in this reality. The event horizon twisted and groaned, radiating the freezing chill of the absolute void. It was a bottomless abyss that had devoured countless stars, waiting to swallow the last spark of creation.

Riser looked into the center of the singularity, his amber eyes calm, compassionate, and unwavering.

"You have lived in the dark for an eternity, Regalzeva," Riser said softly, his voice carrying the warmth of an eternal hearth. "It is time for you to see the light."

Riser did not hesitate.

He reached forward with both hands, planting his bare palms directly onto the surface of the black singularity."""

code = code.replace(p230_old, p230_new)

# Ch 231
p231_old = """The dreadnought did not burn; it transcended, dissolving into harmless stardust that illuminated the upper stratosphere in a breathtaking display of celestial beauty.

High above the clouds, Regalzeva was no more.

The Machine Sovereign of the Outer Cosmos had been extinguished, transformed into light by the eternal hearth of House Phenex.
"""

p231_new = """The dreadnought did not burn; it transcended, dissolving into harmless stardust that illuminated the upper stratosphere in a breathtaking display of celestial beauty.

Down on the earth below, the allied armies—devils, angels, fallen angels, gods, and humans—stared upward in stunned, tearful silence. The terrifying obsidian dreadnought that had threatened to erase their existence had vanished, replaced by an expansive, shimmering golden aurora that stretched from horizon to horizon. The heavy pressure that had weighed upon their souls lifted completely, replaced by a deep, tranquil warmth that washed away their exhaustion and fear.

Sirzechs Lucifer lowered his sword, his eyes shining with unspeakable emotion as he looked up into the radiant clouds. Beside him, Azazel let out a long, ragged whistle of disbelief, while Michael knelt upon the grass, bowing his head in profound, solemn thanksgiving.

High above the clouds, Regalzeva was no more.

The Machine Sovereign of the Outer Cosmos had been extinguished, transformed into light by the eternal hearth of House Phenex.
"""

code = code.replace(p231_old, p231_new)

# Ch 232
p232_old = """With a final, harmonious chord that echoed across all three realms like a celestial choir, the cosmic fracture sealed shut completely.

The sky returned.

The deep, natural azure blue of the afternoon atmosphere stretched from horizon to horizon, illuminated by the gentle, golden warmth of the sun. The gentle clouds drifted peacefully on the westerly wind, and the heavy, terrifying void-chill was gone forever."""

p232_new = """The golden solder flowed into every hairline seam and non-Euclidean tear, its white-hot heat fusing the dimensional constants back into their original, divinely ordained geometry. Riser felt the subtle currents of the earth's leylines surge back to life beneath his boots—the mountain veins of Mount Olympus pulsed with divine lightning; the roots of Yggdrasil drank deeply of fresh cosmic mana; and the geothermal cauldrons of the Underworld hummed with rich volcanic vitality.

With a final, harmonious chord that echoed across all three realms like a celestial choir, the cosmic fracture sealed shut completely.

The sky returned.

The deep, natural azure blue of the afternoon atmosphere stretched from horizon to horizon, illuminated by the gentle, golden warmth of the sun. The gentle clouds drifted peacefully on the westerly wind, and the heavy, terrifying void-chill was gone forever. The world breathed again."""

code = code.replace(p232_old, p232_new)

# Ch 233
p233_old = """Issei Hyoudou looked at Riser, his crimson Welsh Dragon gauntlet retracted, his eyes wide with reverence. He stepped forward, snapping to attention, and bowed deeply from the waist—a full ninety-degree bow of profound, eternal respect that was echoed by every single soldier across the vast plain.

"Hail the Phoenix King!" Issei roared, raising his fist to the sky.

"Hail the Phoenix King!" fifty thousand voices thundered across the mountains, their cries shaking the firmament with joy.

The Sun had risen over the Underworld. And its King stood unbroken.
"""

p233_new = """Sirzechs Lucifer stepped forward, his crimson cape stained with dust, but his amber eyes burning with brotherly pride. He did not extend a formal handshake; he stepped in and pulled Riser into a fierce, emotional embrace, clapping him firmly on the back. "You saved our people, Riser. You saved our reality. The Underworld will never forget what you did today."

Azazel grinned broadly, offering a crisp salute with two fingers. "I always knew you were a stubborn bastard, kid, but taking on a machine god and turning its black hole into fireworks? You just wrote the greatest chapter in supernatural history."

Michael bowed his golden-winged head with solemn grace. "Heaven will sing of your hearth for ten thousand generations, Lord Riser. May the peace you forged today endure forever."

Issei Hyoudou looked at Riser, his crimson Welsh Dragon gauntlet retracted, his eyes wide with reverence. He stepped forward, snapping to attention, and bowed deeply from the waist—a full ninety-degree bow of profound, eternal respect that was echoed by every single soldier across the vast plain.

"Hail the Phoenix King!" Issei roared, raising his fist to the sky.

"Hail the Phoenix King!" fifty thousand voices thundered across the mountains, their cries shaking the firmament with joy.

The Sun had risen over the Underworld. And its King stood unbroken.
"""

code = code.replace(p233_old, p233_new)

# Ch 234
p234_old = """Riser gestured toward the dais.

"House Phenex accepts the duty of the sovereign. But we do not claim an isolated throne. We declare an era of shared responsibility—where merit, discipline, honor, and love define the nobility of the devil race. A future where every devil, regardless of birth or lineage, has the right to rise from the ashes."

Riser turned to Yubelluna, extending his hand."""

p234_new = """Riser gestured toward the dais.

"House Phenex accepts the duty of the sovereign. But we do not claim an isolated throne. We declare an era of shared responsibility—where merit, discipline, honor, and love define the nobility of the devil race. A future where every devil, regardless of birth or lineage, has the right to rise from the ashes.

We will expand our educational academies across Kuoh and Lilith, ensuring that lower-class devils, reincarnated humans, and half-breeds receive the finest training in runic engineering, martial discipline, and tactical geometry. We will reform the Rating Games into a true tournament of honorable competition rather than a showcase for aristocratic vanity. And we will stand side-by-side with Heaven, Grigori, and the mortal world to ensure that the peace we bought with our blood is never broken."

Riser turned to Yubelluna, extending his hand."""

code = code.replace(p234_old, p234_new)

# Ch 235
p235_old = """Yubelluna's eyes shimmered with happy tears as she leaned into his touch, pressing a soft, lingering kiss against his lips beneath the rising stars.

In the distance, the first stars of the evening began to appear in the twilight sky—not the cold, geometric stars of the ExE world, but the natural, shimmering stars of a living universe that had been saved by courage, honor, and love.

Riser raised his cup toward the twilight horizon, his amber eyes burning with serene, eternal radiance.

"Two hundred and thirty-five chapters," Riser murmured softly into the evening breeze, a slow, confident smile spreading across his lips.

"And the flame has only just begun to burn."
"""

p235_new = """Sona Sitri stepped onto the balcony, holding two small porcelain cups of iced tea, her silver-framed glasses catching the twilight reflection. She offered one to Yubelluna with an affectionate smile before stepping to Riser's other side, her shoulder lightly resting against his arm.

"The council reports are finalized, Riser," Sona said softly, her violet eyes tranquil and contented. "The reconstruction of the northern provinces is progressing three months ahead of schedule. The academies in Kuoh have received over five thousand applications for the upcoming term. The future you envisioned is already taking root."

Riser looked at the two remarkable women standing beside him—his Queen and his strategic partner, the twin pillars who had believed in his dawn when the rest of the world saw only a disgraced noble. He reached out, his hands resting gently over theirs upon the balustrade.

Yubelluna's eyes shimmered with happy tears as she leaned into his touch, pressing a soft, lingering kiss against his cheek beneath the rising stars.

In the distance, the first stars of the evening began to appear in the twilight sky—not the cold, geometric stars of the ExE world, but the natural, shimmering stars of a living universe that had been saved by courage, honor, and love. Below in the caldera, the lights of the Phenex estates sparkled like fallen constellations, peaceful, prosperous, and secure.

Riser raised his cup toward the twilight horizon, his amber eyes burning with serene, eternal radiance.

"Two hundred and thirty-five chapters," Riser murmured softly into the evening breeze, a slow, confident smile spreading across his lips.

"And the flame has only just begun to burn."
"""

code = code.replace(p235_old, p235_new)

with open(path, "w", encoding="utf-8") as f:
    f.write(code)

print("Batch 23 Final Expansion applied successfully!")
