import glob
import re

banned = [
    'massive', 'colossal', 'kinetic', 'concussive', 'pneumatic', 'hydraulic',
    'titanic', 'suffocating', 'fathomless', 'abyss', 'incandescent', 'vulcanized',
    'palpable', 'tapestry', 'symphony', 'testament', 'supersonic', 'thermonuclear',
    'microscopic', 'monomolecular', 'in a fraction of a second',
    'copper-smelling blood', 'scent of ozone', 'unseen atmospheric pressure',
    'primal terror', 'stark reminder', 'shivers ran down', 'in that moment',
    'the silence was deafening', 'little did he know', 'dance of shadows'
]

files = sorted(glob.glob(r'c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters\*.md'))
found_any = False
for f in files:
    content = open(f, 'r', encoding='utf-8').read().lower()
    for b in banned:
        matches = re.findall(rf'\b{re.escape(b)}\b', content)
        if matches:
            print(f'Found "{b}" in {f}: {len(matches)} times')
            found_any = True
if not found_any:
    print(f'ALL CLEAN! Zero banned words found across {len(files)} chapters.')
