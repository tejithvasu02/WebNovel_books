import re

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_23.py"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

# Ch 229 (+40w)
p229_old = """Riser stepped off the edge of the catwalk, walking upon the empty air as if ascending a grand marble staircase in his ancestral palace in Lilith.

"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""

p229_new = """The golden laurel resting upon Riser's brow flared with gentle, comforting light, its phoenix feathers resonating with his heartbeat. Behind his back, his twelve golden wings spread wide, casting radiant plumes of white-gold dawn across the cold alien metal. Every shadow in the chasm was banished.

Riser stepped off the edge of the catwalk, walking upon the empty air as if ascending a grand marble staircase in his ancestral palace in Lilith.

"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""
code = code.replace(p229_old, p229_new)

# Ch 230 (+40w)
p230_old = """Riser did not hesitate.

He reached forward with both hands, planting his bare palms directly onto the surface of the black singularity."""

p230_new = """The Crown of the Sol Phoenix blazed with blinding white brilliance, wrapping his forearms in spirals of living coronal plasma. The cold void screamed, but Riser stood calm, breathing slowly and steadily as he drew upon the absolute essence of his hearth.

Riser did not hesitate.

He reached forward with both hands, planting his bare palms directly onto the surface of the black singularity."""
code = code.replace(p230_old, p230_new)

# Ch 231 (+110w)
p231_old = """Inside the dreadnought's command processing network, Regalzeva's multi-layered voice spoke its final, fragmented calculation:
"Alert... Core capacity exceeded by infinity percent... Energy signature... cannot... be... categorized... Entity is not... an error... Entity is... dawn..."

The machine god's voice dissolved into gentle, static-free silence."""

p231_new = """Inside the dreadnought's command processing network, Regalzeva's multi-layered voice spoke its final, fragmented calculation:
"Alert... Core capacity exceeded by infinity percent... Energy signature... cannot... be... categorized... Entity is not... an error... Entity is... dawn..."

The vast machine intelligence that had crossed the cosmos in search of cold perfection finally understood the truth. It had sought to conquer the universe by erasing its vitality, never realizing that the greatest power in creation was the warmth of an unbroken soul.

"Thank you... Phoenix..." the machine god's voice whispered softly, devoid of any metallic grating, sounding for a fleeting heartbeat like a peaceful sigh of release.

The voice dissolved into gentle, static-free silence."""
code = code.replace(p231_old, p231_new)

# Ch 232 (+60w)
p232_old = """Riser lowered his arms, exhaling a long, tranquil breath of clean air.

The golden laurel resting upon his brow shone with quiet, eternal warmth.

The war for the universe was over. Reality had been saved.
"""

p232_new = """Riser lowered his arms, exhaling a long, tranquil breath of clean air.

High in the western horizon, the afternoon clouds parted to reveal a glorious golden sunset that illuminated the entire mortal plane in soft, peaceful hues. Down on the mountains and valleys, rivers flowed with clean, sweet water, and the ancient forests whispered with renewed life.

The golden laurel resting upon his brow shone with quiet, eternal warmth.

The war for the universe was over. Reality had been saved.
"""
code = code.replace(p232_old, p232_new)

# Ch 233 (+50w)
p233_old = """The Sun had risen over the Underworld. And its King stood unbroken.
"""

p233_new = """Lord and Lady Phenex watched from the front ranks of the royal pavilion, their tears flowing freely as their son was hailed by gods and kings alike. House Phenex, once regarded merely as durable healers, had become the beating heart of creation.

The Sun had risen over the Underworld. And its King stood unbroken.
"""
code = code.replace(p233_old, p233_new)

# Ch 234 (+90w)
p234_old = """The assembly rose to its feet in deafening, unified acclamation. Gods clashed their shields, angels sounded their silver trumpets, and devil nobles bowed from the waist in deep, unfeigned respect.

The old world of stagnant nobility had ended. The new era had begun.
"""

p234_new = """Rias Gremory, Sona Sitri, and Issei Hyoudou stepped onto the dais, placing their hands upon the ceremonial banner of House Phenex, pledging the unified loyalty of the young devil generation. Together, the Four Houses and their allies formed an unbreakable circle of brotherhood that would safeguard the realm for eternity.

The assembly rose to its feet in deafening, unified acclamation. Gods clashed their shields, angels sounded their silver trumpets, and devil nobles bowed from the waist in deep, unfeigned respect.

The old world of stagnant nobility had ended. The new era had begun.
"""
code = code.replace(p234_old, p234_new)

with open(path, "w", encoding="utf-8") as f:
    f.write(code)

print("Batch 23 Ultra Final Pass applied successfully!")
