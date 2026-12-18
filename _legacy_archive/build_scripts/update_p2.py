# update_p2.py
import re

with open('part2_arc1.py', 'r', encoding='utf-8') as f:
    text = f.read()

p18_extra = """
Nami twirled her three-piece Clima-Tact between her fingers with a confident grin. "And that's not all. In our world, a navigator doesn't just read the weather—she commands it. Watch this."

With a practiced flick of her wrist, Nami clicked two metal batons together, releasing a miniature heat ball and a cool ball into the center of the room. Within seconds, a localized grey cloud formed directly above Luffy's sleeping face, sprinkling cold rainwater onto his nose.

Luffy sputtered, sitting up and batting at the droplets. "Wah! It's raining inside! Nami, stop making indoor puddles!"

Akeno leaned over the table, her violet eyes glittering with delight as she watched the atmospheric manipulation. "Ara, ara... creating miniature weather systems without a drop of demonic mana? Truly fascinating, Nami-san. Perhaps you and I should practice together sometime. A combination of your storm clouds and my holy lightning could turn an entire battlefield into a thunderstorm."

Nami's eyes lit up with matching ambition. "Now that sounds like a profitable partnership!"
"""

p20_extra = """
"Gum-Gum... GATLING!" Luffy roared, his fists blurring into a flurry of black-tipped rubber strikes that tore through a dozen charging stray devils, blasting them into the steel girders and shattering their iron armor like porcelain.

Across the catwalk, Dohnaseek staggered backward, his trench coat shredded by shrapnel. He turned toward the reinforced blast doors of the loading dock, spreading his four black wings to flee. "You're insane! All of you! Kokabiel-sama will eradicate this entire city!"

He lunged for the exit—only to halt dead in his tracks.

Standing in the open doorway, lit by the cold rain and the flickering sodium lights outside, was Roronoa Zoro. The swordsman had Wado Ichimonji resting casually on his shoulder, his single eye narrowed with cold amusement. "Where do you think you're going, pigeon? The captain said no one leaves until we finish the job."

Dohnaseek shrieked, forming a desperate spear of light in his hand, but before he could cast it, Issei appeared behind him in a blur of blue scales. An open-palm strike coated in advanced Armament Haki slammed into Dohnaseek's spine, shutting down his nervous system and dropping the fallen angel face-first onto the concrete.
"""

target18 = '"Fun or not, we strike tonight. And we leave nothing standing."'
target20 = 'The mechanical voice of Ddraig roared through the refinery, shaking the dust from the rafters as the counter-assault began in earnest.'

if target18 in text:
    text = text.replace(target18, target18 + "\n" + p18_extra.strip())
if target20 in text:
    text = text.replace(target20, target20 + "\n" + p20_extra.strip())

with open('part2_arc1.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated part2_arc1.py successfully.")
