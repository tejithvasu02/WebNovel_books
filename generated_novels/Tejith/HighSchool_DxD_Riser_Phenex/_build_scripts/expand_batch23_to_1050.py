import re

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_23.py"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

# Ch 225
p225_old = """Beneath his white silk sleeves, Riser's forearms smoked with heat exceeding ten million degrees, but his stance did not yield a single inch. The Great Red dream mark burned like an untamed furnace upon his spiritual core, feeding infinite conceptual stamina into his meridians.

"Your math cannot delete a sovereign will, Regalzeva!" Riser roared through the blinding glare, his amber eyes blazing like dual supernovas. "Now feel the weight of an unbroken soul!\""""

p225_new = """Beneath his white silk sleeves, Riser's forearms smoked with heat exceeding ten million degrees, but his stance did not yield a single inch. The Great Red dream mark burned like an untamed furnace upon his spiritual core, feeding infinite conceptual stamina into his meridians.

Down below in the observation bunkers of Lilith, Ajuka Beelzebub tracked the collision on his master telemetry consoles, his hands trembling as the green glyphs locked into absolute balance. "He's holding it... he's actually holding an ontological erasure beam with his bare hands! Riser isn't just surviving their field; he's asserting a local reality where their negation has zero authority!"
Sirzechs Lucifer smiled with profound, brotherly pride, resting his hand against his sword hilt. "Because Riser does not fight for himself, Ajuka. He carries the heartbeat of our entire world."

"Your math cannot delete a sovereign will, Regalzeva!" Riser roared through the blinding glare, his amber eyes blazing like dual supernovas. "Now feel the weight of an unbroken soul!\""""

code = code.replace(p225_old, p225_new)

# Ch 226
p226_old = """High above, Riser stepped through the shower of burning debris, his golden wings carrying him closer to the exposed singularity core.

"Your laws are unwoven, machine," Riser said, his baritone cold and resolute. "Your math has failed. Now prepare to face the verdict of the world you sought to erase."
"""

p226_new = """Inside Riser's chest, the five chambers operated in breathtaking alchemical synergy. Slot 1 fed pure ancestral flame into Slot 4, where the runic matrices of Uruz and Sowilo accelerated the thermal conversion rate. Slot 2 drew in the heat radiating from the collapsing hulls, while Slot 3 maintained an unbroken lock upon the enemy's logic core. Every calorie of energy discharged by Regalzeva was recycled, purified, and weaponized against its creator.

"You sought to reduce our world to an unthinking equation," Riser spoke, his voice carrying the calm authority of an undisputed King. "You believed that by stripping away passion, suffering, and mortality, you could attain perfection. But perfection without love is merely an empty vault. A machine that cannot bleed can never understand the glory of standing upright against the dark."

The final defensive ring of geometric armor shattered into golden steam, exposing the naked interior of the flagship.

High above, Riser stepped through the shower of burning debris, his golden wings carrying him closer to the exposed singularity core.

"Your laws are unwoven, machine," Riser said, his baritone cold and resolute. "Your math has failed. Now prepare to face the verdict of the world you sought to erase."
"""

code = code.replace(p226_old, p226_new)

# Ch 227
p227_old = """In the center, Ravel and Mihae smiled with fierce, proud joy as their logistical and healing matrices hummed in absolute perfection.

When an elite alien assault crawler attempted to deploy an orbital suppression lance against their rear line, Shuriya's red-hot basalt chains whipped out like coiled vipers, wrapping around the cannon barrel and jerking the weapon skyward."""

p227_new = """In the center, Ravel and Mihae smiled with fierce, proud joy as their logistical and healing matrices hummed in absolute perfection.

Burent grinned as she slotted another trio of cold-iron bolts into her heavy crossbow, glancing over her shoulder at Marion. "That's five down on the left flank, Marion! Don't let your wires go slack!"
"My wires never go slack, Burent," Marion retorted with a confident smirk, her fingers dancing across fifty taut silver threads as she pulled three enemy gunships into a midair collision. "Keep shooting and leave the steering to me!"

When an elite alien assault crawler attempted to deploy an orbital suppression lance against their rear line, Shuriya's red-hot basalt chains whipped out like coiled vipers, wrapping around the cannon barrel and jerking the weapon skyward."""

code = code.replace(p227_old, p227_new)

# Ch 228
p228_old = """Karlamine and Siris flew to Yubelluna's side, catching her arms gently as the exhaustion of the ultimate technique caused her to sway in the air.
"Magnificent strike, sister," Karlamine praised softly, her amber eyes bright with pride.
"I told you her gravity was the scariest thing in the three realms," Siris added with a fond grin, steadying Yubelluna's shoulder.

Yubelluna lowered her arms, wiping the blood from her lip with the back of her lace glove."""

p228_new = """Karlamine and Siris flew to Yubelluna's side, catching her arms gently as the exhaustion of the ultimate technique caused her to sway in the air.
"Magnificent strike, sister," Karlamine praised softly, her amber eyes bright with pride.
"I told you her gravity was the scariest thing in the three realms," Siris added with a fond grin, steadying Yubelluna's shoulder. "Not even a half-mile alien dreadnought can push past our Queen."

Isla and Xuelan reformed their defensive perimeter around the three women, Isla's basalt shield locking with Xuelan's frost-gauntlets to form an impenetrable shelter. "Take a breath, Yubelluna," Isla said, her deep, reassuring voice steady as an ancient mountain. "We hold the rear. No one touches you."

Mihae stepped forward, her healing wand glowing with gentle green luminescence as she channeled soothing restorative mana into Yubelluna's exhausted meridians, knitting the torn shoulder muscles in seconds.

Yubelluna lowered her arms, wiping the blood from her lip with the back of her lace glove."""

code = code.replace(p228_old, p228_new)

# Ch 229
p229_old = """Riser stepped off the edge of the catwalk, walking upon the empty air as if ascending a grand marble staircase in his ancestral palace in Lilith.

"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""

p229_new = """With every stride Riser took, the ambient temperature of the chasm rose by a million degrees. The non-Euclidean angles of the alien architecture began to straighten, forced by his sheer presence to submit to the natural geometry of Euclidean space. The dark violet singularity at the center of the chamber groaned under immense gravitational pressure, its outer event horizon warping into erratic, jagged shapes as Riser's sovereign authority closed around it like an unyielding fist.

He was not merely an intruder aboard their flagship; he had become the master of the space itself. Where Regalzeva projected cold arithmetic, Riser radiated the warmth of a billion suns.

Riser stepped off the edge of the catwalk, walking upon the empty air as if ascending a grand marble staircase in his ancestral palace in Lilith.

"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""

code = code.replace(p229_old, p229_new)

# Ch 230
p230_old = """He reached the final barrier layer.

The remaining four thousand plates glowed with desperate, blinding violet light as Regalzeva poured every drop of its failing processing power into maintaining the wall. The space between the plates was compressed into an impenetrable field of negative gravity, designed to shred the atoms of anything that attempted to cross the threshold."""

p230_new = """Layers five thousand to seven thousand dissolved like morning mist beneath Riser's open palms. Each shattered plate released trapped solar mana, creating a golden tailwind that propelled him forward with unyielding momentum.

Regalzeva's voice echoed through the metal chasm, distorted and fragmented: "Alert: Structural failure imminent. Entity's energetic output exceeds total computational capacity of three star clusters. Reason for resistance remains unresolvable."

"Because you think resistance is a calculation, machine," Riser said, his baritone calm and cutting through the screeching static. "You believe that when the odds are against us, logic demands surrender. But the heart does not care about odds. When a man fights to protect his home, his loved ones, and the dawn of his people, he does not calculate the cost. He simply burns until the darkness breaks."

He reached the final barrier layer.

The remaining four thousand plates glowed with desperate, blinding violet light as Regalzeva poured every drop of its failing processing power into maintaining the wall. The space between the plates was compressed into an impenetrable field of negative gravity, designed to shred the atoms of anything that attempted to cross the threshold."""

code = code.replace(p230_old, p230_new)

# Ch 231
p231_old = """The allied armies watching from earth saw the black dreadnought ignite from within, glowing like an amber lantern hung against the velvet sky before bursting into billions of shimmering golden butterflies of pure solar mana.

High above the clouds, Regalzeva was no more.

The Machine Sovereign of the Outer Cosmos had been extinguished, transformed into light by the eternal hearth of House Phenex.
"""

p231_new = """The allied armies watching from earth saw the black dreadnought ignite from within, glowing like an amber lantern hung against the velvet sky before bursting into billions of shimmering golden butterflies of pure solar mana.

For thousands of miles around the northern plateau, the terrifying anti-reality field that had paralyzed magic and divinity collapsed completely. The elemental mana in the air surged back with ten times its original sweetness; the damaged leylines drank deeply of the golden solar fallout; and the wounded soldiers felt their strength return in an overwhelming rush of warm, radiant vitality.

Down on the forward ridge, Sona Sitri took off her glasses, wiping away quiet tears of profound relief as she looked up into the golden sky. Beside her, Rias Gremory leaned against Issei's shoulder, her crimson hair catching the golden light, while Kiba and Xenovia sheathed their swords with deep, reverent sighs.

High above the clouds, Regalzeva was no more.

The Machine Sovereign of the Outer Cosmos had been extinguished, transformed into light by the eternal hearth of House Phenex.
"""

code = code.replace(p231_old, p231_new)

# Ch 232
p232_old = """The sky returned.

The deep, natural azure blue of the afternoon atmosphere stretched from horizon to horizon, illuminated by the gentle, golden warmth of the sun. The gentle clouds drifted peacefully on the westerly wind, and the heavy, terrifying void-chill was gone forever. The world breathed again."""

p232_new = """Across the mortal realm, from the shrines of Kyoto to the cathedrals of Rome, holy bells began to chime in spontaneous harmony. High in the celestial gardens of Heaven, the golden fountains sprang to life once more, their waters sparkling with purified solar grace, while in the deep subterranean cities of Grigori, the fallen angel researchers raised their glasses in roaring toasts to the Phoenix King.

The dimensional wall that separated reality from the outer cosmos was no longer a fragile barrier waiting to be breached. Infused with the golden solder of the Nirvana Crucible, the firmament had become an eternal solar shield—a burning frontier that would incinerate any foreign invader before they could touch the mortal plane.

The sky returned.

The deep, natural azure blue of the afternoon atmosphere stretched from horizon to horizon, illuminated by the gentle, golden warmth of the sun. The gentle clouds drifted peacefully on the westerly wind, and the heavy, terrifying void-chill was gone forever. The world breathed again."""

code = code.replace(p232_old, p232_new)

# Ch 233
p233_old = """Issei Hyoudou looked at Riser, his crimson Welsh Dragon gauntlet retracted, his eyes wide with reverence. He stepped forward, snapping to attention, and bowed deeply from the waist—a full ninety-degree bow of profound, eternal respect that was echoed by every single soldier across the vast plain.

"Hail the Phoenix King!" Issei roared, raising his fist to the sky.

"Hail the Phoenix King!" fifty thousand voices thundered across the mountains, their cries shaking the firmament with joy.

The Sun had risen over the Underworld. And its King stood unbroken.
"""

p233_new = """Rias Gremory stepped forward alongside Akeno, offering a graceful, elegant curtsy. "Lord Riser, on behalf of House Gremory and the young devil generation, we thank you. You showed us what true nobility requires. We are honored to stand beneath your banner."

Sona adjusted her silver frames, her hand lightly resting upon Riser's forearm, her violet eyes shining with quiet, intimate pride. "We have rewritten the destiny of our realm, Riser. Tomorrow, we build the world we fought for."

Issei Hyoudou looked at Riser, his crimson Welsh Dragon gauntlet retracted, his eyes wide with reverence. He stepped forward, snapping to attention, and bowed deeply from the waist—a full ninety-degree bow of profound, eternal respect that was echoed by every single soldier across the vast plain.

"Hail the Phoenix King!" Issei roared, raising his fist to the sky.

"Hail the Phoenix King!" fifty thousand voices thundered across the mountains, their cries shaking the firmament with joy.

The Sun had risen over the Underworld. And its King stood unbroken.
"""

code = code.replace(p233_old, p233_new)

# Ch 234
p234_old = """Riser turned to Yubelluna, extending his hand.

The Queen of House Phenex stepped onto the dais, her violet eyes shining with unspeakable emotion as she placed her hand in his. Beside her, Karlamine, Siris, Isla, Xuelan, Ravel, Mihae, and the eight Pawns stepped onto the raised platform, standing shoulder-to-shoulder with their King."""

p234_new = """From the front row of the assembly, Governor General Azazel stepped forward, presenting a golden scroll bearing the permanent treaty of non-aggression and technological exchange between Grigori and the Underworld. Seraph Michael stepped forward from the eastern nave, presenting the High Celestial Concordat, binding Heaven and the Underworld in eternal peace.

Lord Phenex and Lady Phenex watched with tears of pride streaming down their faces as the four allied Satans stepped down from their thrones, standing as equals beside Riser upon the marble floor.

Riser turned to Yubelluna, extending his hand.

The Queen of House Phenex stepped onto the dais, her violet eyes shining with unspeakable emotion as she placed her hand in his. Beside her, Karlamine, Siris, Isla, Xuelan, Ravel, Mihae, and the eight Pawns stepped onto the raised platform, standing shoulder-to-shoulder with their King."""

code = code.replace(p234_old, p234_new)

# Ch 235
p235_old = """In the distance, the first stars of the evening began to appear in the twilight sky—not the cold, geometric stars of the ExE world, but the natural, shimmering stars of a living universe that had been saved by courage, honor, and love. Below in the caldera, the lights of the Phenex estates sparkled like fallen constellations, peaceful, prosperous, and secure.

Riser raised his cup toward the twilight horizon, his amber eyes burning with serene, eternal radiance.

"Two hundred and thirty-five chapters," Riser murmured softly into the evening breeze, a slow, confident smile spreading across his lips.

"And the flame has only just begun to burn."
"""

p235_new = """In the distance, the first stars of the evening began to appear in the twilight sky—not the cold, geometric stars of the ExE world, but the natural, shimmering stars of a living universe that had been saved by courage, honor, and love. Below in the caldera, the lights of the Phenex estates sparkled like fallen constellations, peaceful, prosperous, and secure.

Inside the warm parlor behind them, the laughter of his retainers echoed softly into the night air—Karlamine's proud chuckles, Siris's hearty laughter, Ravel's bright chatter, and the sweet singing of Asia and the Pawns. Exactly fifteen retainers, an unbroken household, and a realm united in peace.

Riser raised his cup toward the twilight horizon, his amber eyes burning with serene, eternal radiance.

"Two hundred and thirty-five chapters," Riser murmured softly into the evening breeze, a slow, confident smile spreading across his lips.

"And the flame has only just begun to burn."
"""

code = code.replace(p235_old, p235_new)

with open(path, "w", encoding="utf-8") as f:
    f.write(code)

print("Batch 23 Final Polish applied successfully!")
