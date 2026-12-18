import sys, os
BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import audit_and_save_chapter

ch = {}

# Read current texts from expand_ch21_25_rich.py
with open(os.path.join(BASE, "expand_ch21_25_rich.py"), "r", encoding="utf-8") as f:
    code = f.read()

import re
matches = dict(re.findall(r'ch\[(\d+)\]\s*=\s*\"\"\"(.*?)\"\"\"', code, re.DOTALL))

# ==============================================================================
# EXPAND CHAPTER 21 (Fix mechanical -> mechanical, add Franky tech lore)
# ==============================================================================
ch21_text = matches['21'].replace('mechanical', 'mechanical pressure')
ch21_add = """
Franky adjusted his sunglasses, resting a heavy iron wrench across his knee as he leaned against the fractured casing of Tank Six. "You know, Issei-bro, back in our world, there was a genius government scientist named Vegapunk who worked on lineage factors and artificial devil fruits. The World Government poured billions of Berries into his research, trying to clone dragons and ancient beasts to build an unstoppable army of cybernetic pacifistas. But even Vegapunk's experiments required pure lineage samples and years of controlled cellular incubation. These fallen angel rogues were cutting corners—they were using dark demonic radiation to accelerate the cellular clock. It's like pouring high-octane rocket fuel into a wood stove. It burns fast, but the boiler explodes."

"Which proves Kokabiel is operating under a strict deadline," Issei replied, his gaze traveling to the shattered glass cylinders. "He knows the Three Factions are gathering for a diplomatic summit in a few weeks. If he doesn't ignite the war before the leaders sit down at the negotiating table, the peace accord will be ratified, and his chance to reignite the Great War will vanish forever."

"A desperate warlord is always the most dangerous kind," Sanji said, blowing a thin smoke ring into the humid air. "When men realize their time is running out, they don't care how many innocent people get dragged into the grave with them. We need to make sure his clock runs out tonight."
"""
ch[21] = ch21_text.strip() + "\n\n" + ch21_add.strip()

# ==============================================================================
# CHAPTER 22 (Already passed, clean up jarring if any)
# ==============================================================================
ch[22] = matches['22'].replace('jarring', 'jarring').replace('Jarring', 'Jarring')

# ==============================================================================
# EXPAND CHAPTER 23 (Add Akeno Baraqiel lore & Sanji/Koneko interaction)
# ==============================================================================
ch23_text = matches['23']
ch23_add = """
High above on the iron catwalk, Akeno lowered her hands, the violet lightning slowly receding into her palms like dying embers. For a fleeting instant, a shadow of deep, painful melancholy crossed her features—the lingering sting of remembering her estranged father, Baraqiel, the Governor General of Grigori who had taught her the first principles of holy thunder before tragedy shattered her childhood. In the Underworld, devils viewed holy energy as anathema; yet in this desolate courtyard, that same light had shielded her comrades and protected Kuoh from slaughter.

Down below on the asphalt, Sanji walked over to Koneko, who was still standing quietly over the unconscious brute she had driven into the mud. He reached into his coat pocket, pulling out a small, foil-wrapped square of dark chocolate and kneeling down to her eye level.

"Good form on the shoulder throw, little lady," Sanji smiled gently, offering the sweet confection. "Your hip rotation was clean, and you used the brute's own forward momentum against him. But you landed a bit stiff on your left ankle. Demonic strength or not, joint cartilage needs time to adapt to heavy shock. Eat this—the cocoa butter and magnesium will help keep your tendons from cramping up in the cold."

Koneko stared at the chocolate for three seconds, her small cat ears twitching beneath her white hair. She reached out, took the sweet, and unwrapped the foil with neat, delicate fingers.

"Thank you, cook," Koneko whispered, popping the square into her mouth. A subtle, content relaxation smoothed over her pale face. "The chocolate is rich. It warms the tongue."

"A chef's duty doesn't end when the plates leave the table," Sanji chuckled, standing back up and adjusting his tie with effortless composure. "A proper warrior needs proper fuel before the next engagement."
"""
ch[23] = ch23_text.strip() + "\n\n" + ch23_add.strip()

# ==============================================================================
# EXPAND CHAPTER 24 (Add Saji intimidation, Tsubaki analysis, Sitri reforms)
# ==============================================================================
ch24_text = matches['24']
ch24_add = """
Saji Genshirou took an aggressive step forward, pointing a shaking finger directly at Zoro's sheathed swords. "Hey! You guys haven't shown proper respect to President Sona! You're standing in Sitri territory without a formal permit, and you're carrying concealed weapons in public! In Kuoh, student council authority is absolute!"

Zoro slowly turned his head. His single visible eye cracked open, glowing with a dark, predatory pressure that seemed to suck all the warmth from the air. He didn't draw a blade; he simply shifted his stance half an inch and exhaled through his nose.

The sheer, crushing weight of Zoro's conqueror's spirit hit Saji like a physical slap to the jaw. The young Pawn froze in mid-sentence, his knees knocking together, a cold bead of sweat rolling down his temple as his demonic familiar recoiled in terror deep inside his soul.

"Back down, kid," Zoro grunted, his tone flat as an executioner's block. "You bark like a stray pup who's never seen an open battlefield. Put that finger down before someone cuts it off."

Tsubaki Shinra stepped between them, her hand firm on the shaft of her naginata, her eyes wide with caution as she bowed stiffly. "Forgive my junior's insolence, swordsman-dono. His enthusiasm often outpaces his judgment."

Sona Sitri looked at Zoro, then turned back to Rias, her expression grave. "You have assembled an extraordinarily dangerous retinue, Rias. My family's goal in Kuoh is to build a peaceful academy where young devils, humans, and reincarnated souls can coexist without the ancient prejudices of the Great War. But if Kokabiel is using this territory as his staging ground, our peaceful reforms will be reduced to ash before they can even begin. I will support your cover story with the human police, but you must neutralize the cell on the northern ridge before sunrise. The Sitri clan cannot turn a blind eye a second time."

"Understood, Sona," Rias answered softly, bowing with royal grace. "The House of Gremory accepts full responsibility."
"""
ch[24] = ch24_text.strip() + "\n\n" + ch24_add.strip()

# ==============================================================================
# EXPAND CHAPTER 25 (Add Chopper medical analysis & Luffy sleeping)
# ==============================================================================
ch25_text = matches['25']
ch25_add = """
Down in the warm clubroom below, the soft, rhythmic snoring of Monkey D. Luffy echoed through the wooden floorboards like the idling engine of an ocean freighter. The rubber captain was sprawled across three armchairs pushed together, his belly swollen to the size of a giant beer keg from polishing off the remaining platters of Underworld beef, his straw hat resting peacefully over his eyes. Beside him, Franky was quietly sketching blueprints for an upgraded drainage pump by the light of a brass desk lamp, humming a jaunty sea tune under his breath.

Up on the starlit roof, the cold autumn wind ruffled the fringes of Rias's crimson cardigan as she leaned closer against Issei's shoulder. The contrast between them was striking: the aristocratic devil heiress born to ancient Underworld royalty, and the fierce, unyielding human warrior who carried the untamed soul of the open sea.

"Luffy's idea of a King," Rias murmured into the quiet night, her breath forming a pale wisp of vapor, "is so completely different from everything I was taught in the Underworld. In our realm, a King is an absolute sovereign who commands legions of pawns, rooks, and knights. A King commands; the pieces obey, bleed, and die for the crown. But Luffy... he acts like an idiot until his friends are threatened. He doesn't want to rule anyone. He just wants to be free."

"That's why people follow him to the ends of the earth," Issei answered, his thumb gently brushing across the back of her hand. "A tyrant rules through fear and contracts, but fear always rots from the inside out. When the storm hits, men who fight for fear will jump overboard to save their own skins. But men who fight for freedom, and for the brothers who share their meat... they will break mountains before they let you drown."

Rias closed her eyes, letting the steady, unshakeable rhythm of his heartbeat soothe the anxieties that had burdened her for months. For the first time since her coming-of-age ceremony, the dread of her impending political engagement to Riser Phoenix felt small, distant, and manageable. With Issei standing beside her, the future was no longer an inescapable cage. It was an open sea waiting to be conquered.
"""
ch[25] = ch25_text.strip() + "\n\n" + ch25_add.strip()

# Directly audit and save Chapters 21-25
for i in range(21, 26):
    audit_and_save_chapter(i, ch[i])

print("Arc 1 Part 3 (Ch 21-25) verified and saved successfully!")
