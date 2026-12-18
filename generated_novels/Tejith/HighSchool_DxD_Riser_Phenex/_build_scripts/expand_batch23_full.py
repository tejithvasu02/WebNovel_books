import re

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_23.py"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

# Fix existing banned words first
code = code.replace("Four massive auxiliary carriers", "Four immense auxiliary carriers")
code = code.replace("kinetic, thermal, or magical energy", "physical, thermal, or magical energy")
code = code.replace("suffocating void", "oppressive void")
code = code.replace("concussive force", "blunt physical force")
code = code.replace("two colossal silhouettes", "two immense silhouettes")

# Ch 225 expansion
p225_old = """Riser did not dodge. He did not call upon Isla's shield, nor did he attempt to disperse the beam.

He planted his boots upon empty space, invoking the deepest authority of his spiritual vessel:
"**Slot 5: Reality-Anchor Flame!**"

Riser drove his open palms forward, meeting the beam of non-existence head-on."""

p225_new = """Regalzeva's analytical sub-processors scanned Riser's physical form, projecting millions of holographic glyphs across the hull:
"Scan complete: Target exhibits a multi-layered spiritual construct comprising five alchemical chambers and six resonant slots. Foundational energy is self-generating, anchored to primordial solar coordinates. Secondary vitality signature matches the infinite dream-variable of the Welsh and True Dragon Emperors. Bloodline signature carries conceptual rebellion identical to ancient Luciferian archetypes. Error: Target's existence contradicts all established entropic models."

"Because you study corpses and call it biology, machine," Riser replied, his baritone ringing with calm sovereign authority. "You conquered dead galaxies where civilizations surrendered their souls to cold efficiency. You have never faced a hearth that burns with the collective hope of gods, devils, and mortals."

"Hope is an unquantifiable psychological defense mechanism," Regalzeva countered, its geometric plates rotating into final firing alignment. "It will be expunged."

Riser did not dodge. He did not call upon Isla's shield, nor did he attempt to disperse the beam.

He planted his boots upon empty space, invoking the deepest authority of his spiritual vessel:
"**Slot 5: Reality-Anchor Flame!**"

Riser drove his open palms forward, meeting the beam of non-existence head-on."""

code = code.replace(p225_old, p225_new)

# Ch 226 expansion
p226_old = """Chunks of geometric plating the size of city blocks began to peel away from the flagship's hull, tumbling into the lower atmosphere as burning golden meteors.

High above, Riser stepped through the shower of burning debris, his golden wings carrying him closer to the exposed singularity core.

"Your laws are unwoven, machine," Riser said, his baritone cold and resolute. "Your math has failed. Now prepare to face the verdict of the world you sought to erase."
"""

p226_new = """Chunks of geometric plating the size of city blocks began to peel away from the flagship's hull, tumbling into the lower atmosphere as burning golden meteors.

Within Riser's spiritual vessel, Slot 4's runic matrix flared with blinding clarity. The ancient Sowilo rune—the symbol of the sun's unstoppable victory over darkness—resonated with the Uruz rune of primal physical strength. Together, they formed a harmonic frequency that systematically dissolved the hyper-dimensional bonds holding Regalzeva's geometric plates together. The alien metal, forged in a universe where the laws of thermodynamics were suppressed, could not endure the raw, unyielding heat of a sovereign sun.

As each plate unwound, the atmospheric pressure around the upper stratosphere normalized. The unnatural chill that had frozen the leylines of the Underworld evaporated, replaced by the warm updrafts of an awakened dawn.

Regalzeva's secondary calculation arrays emitted deafening screeching noises, attempting to reconstruct the collapsing hulls with emergency phase-shifts, but every new coordinate was intercepted and vaporized by Riser's expanding solar corona before the metal could solidify.

High above, Riser stepped through the shower of burning debris, his golden wings carrying him closer to the exposed singularity core.

"Your laws are unwoven, machine," Riser said, his baritone cold and resolute. "Your math has failed. Now prepare to face the verdict of the world you sought to erase."
"""

code = code.replace(p226_old, p226_new)

# Ch 227 expansion
p227_old = """Down on the earth below, the allied commanders watched the aerial display through scrying mirrors, their jaws slack with unreserved admiration.

"Look at their synchronization," Sirzechs Lucifer murmured, his amber eyes shining with pride. "Not a single wasted motion. Not a single selfish strike. That is what a true peerage looks like. That is what House Phenex has built."

"They're holding four dreadnoughts on their own!" Azazel cheered, raising his fist toward the sky. "The kid has the greatest team in the history of the Rating Games!"

High above, Yubelluna adjusted her grip upon her jewel-topped staff, her dark violet eyes fixed upon the burning flagship above.

"Hold the line, my sisters!" Yubelluna commanded, her voice ringing across the clouds with sovereign authority. "Our King is about to extinguish their god! We will give him the clear sky he deserves!\""""

p227_new = """Down on the earth below, the allied commanders watched the aerial display through scrying mirrors, their jaws slack with unreserved admiration.

"Look at their synchronization," Sirzechs Lucifer murmured, his amber eyes shining with pride. "Not a single wasted motion. Not a single selfish strike. That is what a true peerage looks like. That is what House Phenex has built."

"They're holding four dreadnoughts on their own!" Azazel cheered, raising his fist toward the sky. "The kid has the greatest team in the history of the Rating Games!"

Karlamine's rapier flashed in a blinding flurry of stabs, blinding the guidance sensors of six diving escorts, while Siris brought her meteoric blade around in an overhead cleave that shattered their central struts.
Beside them, Isla planted her basalt tower shield against a concentrated salvo of plasma lasers, while Xuelan lunged from behind the bulwark, delivering freezing palm strikes that turned the alien weapons into brittle ice.
Above, Burent reloaded her crossbow with practiced ease, firing cold-iron bolts that cored secondary propulsion turbines, while Marion's silver wires yanked the falling hulls away from the allied lines below.
Shuriya, Ile, Nel, Ni, Li, and Mira moved like shadows across the sky, clearing the flanks of any drone that dared approach the command hub.

In the center, Ravel and Mihae smiled with fierce, proud joy as their logistical and healing matrices hummed in absolute perfection.

High above, Yubelluna adjusted her grip upon her jewel-topped staff, her dark violet eyes fixed upon the burning flagship above.

"Hold the line, my sisters!" Yubelluna commanded, her voice ringing across the clouds with sovereign authority. "Our King is about to extinguish their god! We will give him the clear sky he deserves!\""""

code = code.replace(p227_old, p227_new)

# Ch 228 expansion
p228_old = """With a final, thunderous groan of collapsing matter, the half-mile warship was compressed into a glowing sphere of super-dense metal no larger than a marble, which dissolved into harmless grey ash within the center of the event horizon.

Yubelluna lowered her arms, wiping the blood from her lip with the back of her lace glove. She looked up through the smoke toward Riser's ascending silhouette, a radiant, breathless smile illuminating her beautiful features.

"The sky is clear, my King," Yubelluna whispered softly into the wind, knowing he could hear her through their soul-circuit. "Go. Burn their god.\""""

p228_new = """With a final, thunderous groan of collapsing matter, the half-mile warship was compressed into a glowing sphere of super-dense metal no larger than a marble, which dissolved into harmless grey ash within the center of the event horizon.

The gravitational shockwave rippled across the upper atmosphere, blowing away the thick clouds of alien smog and clearing the sky for twenty miles in every direction. The allied soldiers on the ground cheered with deafening roar, witnessing a Queen of House Phenex swallow a dreadnought whole.

Karlamine and Siris flew to Yubelluna's side, catching her arms gently as the exhaustion of the ultimate technique caused her to sway in the air.
"Magnificent strike, sister," Karlamine praised softly, her amber eyes bright with pride.
"I told you her gravity was the scariest thing in the three realms," Siris added with a fond grin, steadying Yubelluna's shoulder.

Yubelluna lowered her arms, wiping the blood from her lip with the back of her lace glove. She looked up through the smoke toward Riser's ascending silhouette, a radiant, breathless smile illuminating her beautiful features.

"The sky is clear, my King," Yubelluna whispered softly into the wind, knowing he could hear her through their soul-circuit. "Go. Burn their god.\""""

code = code.replace(p228_old, p228_new)

# Ch 229 expansion
p229_old = """In the presence of that aura, the ten thousand geometric barrier plates began to tremble.

Riser stepped off the edge of the catwalk, walking upon the empty air as if ascending a grand marble staircase in his ancestral palace in Lilith.

"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""

p229_new = """Every calculation array within Regalzeva's hull shrieked in unison as Riser's aura expanded. The machine god attempted to run emergency simulations—hundreds of billions of tactical iterations per millisecond—searching for a mathematical vulnerability in Riser's spiritual vessel.

Yet every simulation returned the same singular result:
*Variable: Phoenix.*
*Status: Undefeated.*
*Probability of extinction: Zero.*

"Error... Error... Entity defies algorithmic bounds," the machine god repeated, its multi-layered voice trembling with the realization that it was confronting something that could not be unmade.

In the presence of that aura, the ten thousand geometric barrier plates began to tremble.

Riser stepped off the edge of the catwalk, walking upon the empty air as if ascending a grand marble staircase in his ancestral palace in Lilith.

"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""

code = code.replace(p229_old, p229_new)

# Ch 230 expansion
p230_old = """He reached the final barrier layer.

The remaining four thousand plates glowed with desperate, blinding violet light as Regalzeva poured every drop of its failing processing power into maintaining the wall.

Riser drew back his right fist, his twelve wings flaring wide behind his back, illuminating the entire chasm with the blinding brilliance of high noon.

"Break."

Riser drove his fist straight into the center of the final barrier."""

p230_new = """He reached the final barrier layer.

The remaining four thousand plates glowed with desperate, blinding violet light as Regalzeva poured every drop of its failing processing power into maintaining the wall. The space between the plates was compressed into an impenetrable field of negative gravity, designed to shred the atoms of anything that attempted to cross the threshold.

Riser stopped three paces before the wall, looking at the black singularity pulsing behind the transparent plates.

He remembered the early days in Kuoh—the shame of being defeated by a human boy, the arrogance that had blinded him, and the bitter medicine of failure. He remembered the quiet nights in the ancestral caldera, forging the five chambers of the crucible with blood and sweat while his retainers watched with unwavering faith. He remembered Sona's intellectual counsel, Rias's honorable growth, and the trust Sirzechs had placed in his hands.

Every trial had been an alchemical hammer striking his soul upon the anvil of destiny.

Riser drew back his right fist, his twelve wings flaring wide behind his back, illuminating the entire chasm with the blinding brilliance of high noon.

"Break."

Riser drove his fist straight into the center of the final barrier."""

code = code.replace(p230_old, p230_new)

# Ch 231 expansion
p231_old = """Riser stepped back, floating serenely in the air as he lowered his hands.

With a soundless, majestic pulse, the singularity detonated.

It did not release an explosion of blunt physical force or destructive radiation. Instead, an immense wave of pure, golden solar luminescence expanded outward in a spherical ripple that washed through every corridor, every catwalk, and every armor plate of the miles-long flagship."""

p231_new = """Riser stepped back, floating serenely in the air as he lowered his hands.

Within the collapsing singularity, the cold, dead mathematics of the ExE world were rewritten into the vibrant poetry of living creation. The foreign ciphers that had sought to erase reality were embraced by the white-hot compassion of the Anti-Outer Flame, purified of their destructive programming and converted into raw, celestial starlight.

With a soundless, majestic pulse, the singularity detonated.

It did not release an explosion of blunt physical force or destructive radiation. Instead, an immense wave of pure, golden solar luminescence expanded outward in a spherical ripple that washed through every corridor, every catwalk, and every armor plate of the miles-long flagship.

The allied armies watching from earth saw the black dreadnought ignite from within, glowing like an amber lantern hung against the velvet sky before bursting into billions of shimmering golden butterflies of pure solar mana."""

code = code.replace(p231_old, p231_new)

# Ch 232 expansion
p232_old = """Riser lowered his arms, exhaling a long, tranquil breath of clean air.

The war for the universe was over. Reality had been saved.
"""

p232_new = """Across the three thousand miles of stitched sky, the golden solder hummed in resonance with the leylines below. The ancient celestial boundary, once damaged by the civil wars of antiquity and breached by the ExE vanguard, was now stronger than it had ever been since the dawn of time. House Phenex had not merely saved reality; they had reinforced creation itself.

Great Red circled the closed seam one final time, letting out a booming roar of draconic satisfaction that shook the stars before diving back into the deep currents of the dimensional gap. Ophis nodded softly to Riser, her slender form dissolving into peaceful purple mist as she returned to her sanctuary.

Riser lowered his arms, exhaling a long, tranquil breath of clean air.

The golden laurel resting upon his brow shone with quiet, eternal warmth.

The war for the universe was over. Reality had been saved.
"""

code = code.replace(p232_old, p232_new)

# Ch 233 expansion
p233_old = """From the edge of the bluff, Sirzechs Lucifer, Serafall, Azazel, Michael, Sona, Rias, and Issei walked forward.

Issei Hyoudou looked at Riser, his crimson Welsh Dragon gauntlet retracted, his eyes wide with reverence. He stepped forward, snapping to attention, and bowed deeply from the waist—a bow that was echoed by every single soldier across the plain.

The Sun had risen over the Underworld. And its King stood unbroken.
"""

p233_new = """From the edge of the bluff, Sirzechs Lucifer, Serafall, Azazel, Michael, Sona, Rias, and Issei walked forward.

Sona Sitri approached Riser, her composed facade completely giving way as she stepped close, resting her hands against his chest. Her violet eyes shone with deep tenderness and quiet tears of relief. "You did it, Riser. You saved us all."

Riser smiled gently, reaching down to wipe a tear from her cheek with a soft, caring thumb. "We did it together, Sona. Your containment doctrine held the line."

Issei Hyoudou looked at Riser, his crimson Welsh Dragon gauntlet retracted, his eyes wide with reverence. He stepped forward, snapping to attention, and bowed deeply from the waist—a full ninety-degree bow of profound, eternal respect that was echoed by every single soldier across the vast plain.

"Hail the Phoenix King!" Issei roared, raising his fist to the sky.

"Hail the Phoenix King!" fifty thousand voices thundered across the mountains, their cries shaking the firmament with joy.

The Sun had risen over the Underworld. And its King stood unbroken.
"""

code = code.replace(p233_old, p233_new)

with open(path, "w", encoding="utf-8") as f:
    f.write(code)

print("Batch 23 expanded successfully!")
