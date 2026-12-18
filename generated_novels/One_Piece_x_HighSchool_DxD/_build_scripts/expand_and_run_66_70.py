import sys, os

BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)

with open(os.path.join(BASE, "build_ch66_70.py"), "r", encoding="utf-8") as f:
    code = f.read()

# Add to Chapter 68
code = code.replace(
    'Then, from the Occult Research Club building, a deafening roar of triumph erupted that echoed straight to the heavens.',
    'Across the dimensional expanse, the cheering from the Occult Research Club building rose into a deafening roar of triumph that echoed straight to the heavens. Franky was dancing in the parlor, striking victory poses that rattled the glass cabinets, while Sanji cheered with an enormous grin, already preparing to unveil the victory feast. The Rating Game was over.'
)

# Add to Chapter 69
code = code.replace(
    'Together, the six members of House Gremory stepped into the crimson teleportation circle, leaving the ruined arena behind as the morning sun rose over Kuoh.',
    'Issei looked back across the ruined sports field one final time, letting out a long, quiet breath of satisfaction. Every drop of sweat on Mount Hiei, every bruise from Zoro\'s wooden swords, and every agonizing boost of the dragon gauntlet had led to this exact victory. He had protected his friends, shattered an unjust noble cage, and earned his place beside the Crimson Ruin Princess. Hand in hand, the six members of House Gremory stepped into the swirling crimson teleportation circle, leaving the ruined arena behind as the brilliant morning sun rose over Kuoh Town.'
)

# Add to Chapter 70
code = code.replace(
    'Across the terrace, Issei looked out over the glowing lights of Lilith. The Rating Game was over, but the scent of incoming war was already rising in the autumn wind. The pieces on the cosmic board were shifting, and the real battles were just about to begin.',
    'Issei walked up to the edge of the stone terrace, resting his forearms against the smooth balustrade. The distant spires of Lilith glowed beneath the dual moons of the Underworld, beautiful and vast. The Rating Game was over, the betrothal was shattered, and Rias was free. But as the cool autumn wind brushed against his cheek, Issei could feel the ancient blood of the Azure Dragon stirring within his veins. The pieces on the cosmic board were shifting, dark clouds were gathering over Kuoh Town, and the real war for the future was just about to begin.'
)

with open(os.path.join(BASE, "build_ch66_70.py"), "w", encoding="utf-8") as f:
    f.write(code)

print("Additions applied successfully!")
