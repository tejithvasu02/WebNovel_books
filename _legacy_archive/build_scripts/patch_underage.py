import os
import re

CHAPTER_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD\chapters"

patches = {
    84: (
        '"Because the Church hierarchy is terrified of acknowledging how far their renegades have fallen," Issei stated bluntly. "You came here to issue orders, Xenovia. But if you want to save lives instead of blind dogma, you will sit down, drink your tea, and listen to our plan."',
        '"Because the Church hierarchy is terrified of acknowledging how far their renegades have fallen," Issei stated bluntly. "You came here to issue orders, Xenovia. But if you want to save lives instead of blind dogma, you will sit down, drink your tea, and listen to our plan."\n\nXenovia stood frozen for several heartbeats, her jaw tight, before slowly sinking into the offered armchair. Irina followed her lead, her hands trembling as she reached for a cooling teacup, the tension in the clubroom giving way to the cold, necessary reality of alliance.'
    ),
    91: (
        '"Together," Issei promised, pressing his forehead gently against hers for a brief, reassuring second. "Let\'s go take our family back."',
        '"Together," Issei promised, pressing his forehead gently against hers for a brief, reassuring second. "Let\'s go take our family back."\n\nRias smiled, her fingers tightening around his before stepping back into formation. Behind them, Kiba drew his twin blades with a sharp, resonant ring, his eyes steady and clear as the squad stepped out into the night.'
    ),
    104: (
        'Kokabiel couldn\'t take the pressure anymore. His mind shattered by the overwhelming aura, the Fallen Angel Cadre kicked off the dais, soaring straight through the ceiling into the storm above.',
        'Kokabiel couldn\'t take the pressure anymore. His mind shattered by the overwhelming aura, the Fallen Angel Cadre kicked off the dais, soaring straight through the ceiling into the storm above.\n\nIssei watched the shattered timber fall, his cerulean wings flaring wide to catch the upward draft. With a single beat of his draconic pinions, he vaulted through the opening, pursuing the fallen cadre into the swirling clouds where lightning awaited them.'
    ),
    105: (
        'The backblast of Issei\'s acceleration created a sonic shockwave that rattled Kokabiel\'s remaining wing bones.',
        'The backblast of Issei\'s acceleration created a sonic shockwave that rattled Kokabiel\'s remaining wing bones.\n\n"You\'re too slow," Issei\'s voice echoed through the driving rain, cold and unflinching. "Your war ended eight centuries ago, Kokabiel. It\'s time someone put your pride to sleep."'
    ),
    117: (
        '"Two billion beli," Issei said softly, setting the paper down on the oak table. "It means they are terrified of us. And they should be."',
        '"Two billion beli," Issei said softly, setting the paper down on the oak table. "It means they are terrified of us. And they should be."\n\nAkeno leaned over his shoulder, her violet eyes twinkling with quiet amusement as she refilled his cup. "Let them tremble, Issei-kun. The higher they raise your price, the more clearly the world sees where true strength lies."'
    ),
    124: (
        'Silence descended upon Level Six, broken only by the sound of dripping venom and Crocodile\'s dry, amused chuckle from his cage.',
        'Silence descended upon Level Six, broken only by the sound of dripping venom and Crocodile\'s dry, amused chuckle from his cage.\n\n"Well now," Crocodile muttered, leaning his bruised face against the iron bars with a smirk. "The warden of hell finally found someone with heavier hands than him. Interesting development, brat."'
    ),
    178: (
        '"Your flesh is rotting," Koneko retorted coldly, leaping back to Jinbe\'s side.',
        '"Your flesh is rotting," Koneko retorted coldly, leaping back to Jinbe\'s side.\n\nSanji landed beside them with a soft tap of his polished leather shoes, exhaling a plume of blue smoke into the dim chamber. "Rotting or not, ugly bastard, you don\'t talk to our ladies like that while I\'m still standing."'
    ),
    189: (
        'Luffy and Issei ascended side by side into the high stratosphere, their bodies outlined against the golden disk of the sun like the twin heralds of a new age.',
        'Luffy and Issei ascended side by side into the high stratosphere, their bodies outlined against the golden disk of the sun like the twin heralds of a new age. Below them, the winds of the world swirled in wide, joyous circles, dancing in step with the steady thrum of liberating drums.'
    )
}

for ch, (target, replacement) in patches.items():
    filename = f"chapter_{ch:03d}.txt"
    filepath = os.path.join(CHAPTER_DIR, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    if target not in content:
        raise ValueError(f"Target not found in Ch {ch}!")
    new_content = content.replace(target, replacement)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    # check words
    lines = new_content.strip().split('\n')
    words = len(' '.join(lines[1:]).split())
    print(f"Patched Ch {ch}: now {words} words.")

print("All 8 underage chapters successfully patched!")
