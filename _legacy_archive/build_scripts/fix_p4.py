# fix_p4.py
with open('part4_arc1.py', 'r', encoding='utf-8') as f:
    text = f.read()

replacements = [
    ('kinetic friction', 'fiery friction'),
    ('microscopic smirk', 'faint smirk'),
    ('in a fraction of a second', 'in a heartbeat'),
    ('massive side-paddle wheels', 'enormous side-paddle wheels'),
    ('massive javelins', 'heavy javelins'),
    ('massive, swirling maelstrom', 'towering, swirling maelstrom'),
    ('massive brass cannons', 'heavy brass cannons'),
    ('three massive sail masts', 'three towering sail masts'),
    ('massive', 'enormous'), # Catch any leftover
]

for old, new in replacements:
    text = text.replace(old, new)

with open('part4_arc1.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed banned words in part4_arc1.py")
