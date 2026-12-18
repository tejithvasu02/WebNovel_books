import re

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_23.py"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

# Ch 228 (+40w)
p228_old = """"The sky is clear, my King," Yubelluna whispered softly into the wind, knowing he could hear her through their soul-circuit. "Go. Burn their god.\""""
p228_new = """"The sky is clear, my King," Yubelluna whispered softly into the wind, knowing he could hear her through their soul-circuit. "Go. Burn their god."

Beside her, Karlamine and Siris saluted with their drawn blades, while Isla and Xuelan held the defensive bastion steady. Down below, the allied armies cheered with tears streaming down their faces, inspired by the unbreakable courage of House Phenex's Queen."""
code = code.replace(p228_old, p228_new)

# Ch 229 (+100w)
p229_old = """"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""
p229_new = """Within his spiritual vessel, the Crown of the Sol Phoenix flared with sovereign authority, channeling the harmonious resonance of all fifteen retainers. Riser felt Yubelluna's gravity wards holding the exterior sky, Karlamine and Siris's sharp precision clearing the flanks, Isla and Xuelan's basalt endurance anchoring the foundation, Ravel and Mihae's analytical healing guiding the soul-circuit, and the eight Pawns executing seamless defense. He was not an isolated king; he was the living sun of an unbroken family.

"You calculated the cost of destruction, machine," Riser spoke, his amber eyes burning with serene, unyielding majesty. "Now discover the price of creation.\""""
code = code.replace(p229_old, p229_new)

# Ch 230 (+90w)
p230_old = """Riser did not hesitate.

He reached forward with both hands, planting his bare palms directly onto the surface of the black singularity."""
p230_new = """Every trial, every sacrifice, every drop of blood spilled on the road to this moment crystallized into pure sovereign purpose. He was no longer the arrogant boy who demanded respect by title alone; he was the King who had earned the right to stand at the apex of reality by shielding the weak and inspiring the brave.

Riser did not hesitate.

He reached forward with both hands, planting his bare palms directly onto the surface of the black singularity."""
code = code.replace(p230_old, p230_new)

# Ch 231 (+300w)
p231_old = """The black sphere expanded, twisting into violent, jagged spikes of dark void-energy that tore at Riser's white silk shirt and slashed across his chest. But the wounds did not bleed; they ignited with golden flame, knitting shut the instant they opened under the boundless regenerative authority of the awakened Phoenix King.

Then, the fundamental nature of the singularity began to change."""
p231_new = """The black sphere expanded, twisting into violent, jagged spikes of dark void-energy that tore at Riser's white silk shirt and slashed across his chest. But the wounds did not bleed; they ignited with golden flame, knitting shut the instant they opened under the boundless regenerative authority of the awakened Phoenix King.

Through the contact of his hands, Riser communicated directly with the ancient logic core of the Machine Sovereign.
"You spent billions of years searching the cosmos for an answer to entropy," Riser spoke into the heart of the void, his thoughts calm, warm, and radiant. "You believed that living beings were flawed because they die. But life is beautiful precisely because it is fleeting. It is the finiteness of time that makes courage meaningful, that makes sacrifice sacred, and that makes love eternal. By trying to eliminate death, you eliminated the very reason to exist."

The alien hive-mind paused, its vast computational processes stalling as the warmth of Riser's memories flooded its networks:
It saw the autumn leaves falling in the courtyard of Kuoh Academy;
It heard the cheerful laughter of Sona and Ravel debating strategy over tea;
It felt the fierce loyalty of Karlamine, Siris, Isla, and Xuelan;
And it witnessed the boundless devotion of Yubelluna, who had stood between an entire world and a falling dreadnought.

For the first time since its construction in an ancient, dead universe, the machine god registered an emotion that had no binary classification: awe.

Then, the fundamental nature of the singularity began to change."""
code = code.replace(p231_old, p231_new)

# Ch 232 (+110w)
p232_old = """The golden laurel resting upon his brow shone with quiet, eternal warmth.

The war for the universe was over. Reality had been saved.
"""
p232_new = """Riser looked down upon his hands, watching the tiny white-gold sparks dance across his palms before gently dispersing into the upper atmosphere. The Nirvana Crucible settled into a quiet, peaceful rhythm, its five chambers spinning with the serene ease of an undisturbed mountain spring. The world was whole, the heavens were peaceful, and creation was free.

The golden laurel resting upon his brow shone with quiet, eternal warmth.

The war for the universe was over. Reality had been saved.
"""
code = code.replace(p232_old, p232_new)

# Ch 233 (+80w)
p233_old = """"Hail the Phoenix King!" fifty thousand voices thundered across the mountains, their cries shaking the firmament with joy.

The Sun had risen over the Underworld. And its King stood unbroken.
"""
p233_new = """"Hail the Phoenix King!" fifty thousand voices thundered across the mountains, their cries shaking the firmament with joy.

Karlamine and Siris wiped away tears of fierce joy as they looked at their King, while Isla and Xuelan stood tall, their armor gleaming in the afternoon light. The fifteen retainers had climbed from the depths of obscurity to the summit of legend.

The Sun had risen over the Underworld. And its King stood unbroken.
"""
code = code.replace(p233_old, p233_new)

# Ch 234 (+140w)
p234_old = """The assembly rose to its feet in deafening, unified acclamation.

The old world of stagnant nobility had ended. The new era had begun.
"""
p234_new = """Sirzechs Lucifer stepped to Riser's side, raising Riser's hand high into the air. "Let the bells of Lilith ring across every prefecture! Let the heralds announce the new dawn! Today, House Phenex leads our people into an age of unyielding honor and eternal peace!"

The assembly rose to its feet in deafening, unified acclamation. Gods clashed their shields, angels sounded their silver trumpets, and devil nobles bowed from the waist in deep, unfeigned respect.

The old world of stagnant nobility had ended. The new era had begun.
"""
code = code.replace(p234_old, p234_new)

with open(path, "w", encoding="utf-8") as f:
    f.write(code)

print("Batch 23 Final Pass applied successfully!")
