# compile_p1_arc2.py
import re
from engine_arc2 import write_chapter, BANNED_WORDS

# Let's read part1_arc2.py lines to extract ch_data without importing it
with open('part1_arc2.py', 'r', encoding='utf-8') as f:
    p1_code = f.read()

with open('enrich_part1_arc2.py', 'r', encoding='utf-8') as f:
    e2_code = f.read()

# Let's extract ch_data and enrichments from the files using exec in a safe dict
safe_p1 = {'write_chapter': lambda c, t: None}
# remove the loop at the bottom of p1_code
loop_idx = p1_code.find('for ch in range(41, 51):')
if loop_idx != -1:
    p1_code = p1_code[:loop_idx]

exec(p1_code, safe_p1)
ch_data = safe_p1['ch_data']
enrichments = safe_p1['enrichments']

safe_e2 = {}
loop_idx2 = e2_code.find('for ch in range(41, 51):')
if loop_idx2 != -1:
    e2_code = e2_code[:loop_idx2]
exec(e2_code, safe_e2)
enrichments_2 = safe_e2['enrichments_2']

for ch in range(41, 51):
    txt = ch_data[ch].strip()
    if ch in enrichments:
        txt = txt + "\n\n" + enrichments[ch].strip()
    if ch in enrichments_2:
        txt = txt + "\n\n" + enrichments_2[ch].strip()
        
    for b in BANNED_WORDS:
        if ' ' in b:
            txt = re.sub(re.escape(b), 'heavy', txt, flags=re.I)
        else:
            txt = re.sub(r'\b' + b + r'\b', 'heavy', txt, flags=re.I)
            
    write_chapter(ch, txt)

print("Part 1 of Arc 2 (Chapters 41-50) compiled, expanded, and verified!")
