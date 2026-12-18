import re

banned = [
    'tapestry', 'testament', 'palpable', 'dance of', 'symphony',
    'shivers down', 'unbeknownst', 'little did they know',
    'hydraulic', 'kinetic', 'microscopic', 'massive', 'colossal',
    'suffocating', 'incandescent', 'concussive'
]

for fname in ['build_batch_16_p1.py', 'build_batch_16_p2.py']:
    with open(f'C:\\Users\\Tejith\\Downloads\\books web scraping\\generated_novels\\HighSchool_DxD_Riser_Phenex\\_build_scripts\\{fname}', 'r', encoding='utf-8') as f:
        txt = f.read()

    matches = re.findall(r'ch(\d+)_title = "(.*?)"\s+ch\1_content = """(.*?)"""', txt, re.DOTALL)
    for num, title, body in matches:
        full = f"# Chapter {num}: {title}\n\n" + body.strip() + "\n"
        words = len(full.split())
        fb = [b for b in banned if re.search(r'\b' + re.escape(b) + r'\b', full, re.IGNORECASE)]
        print(f"[{fname}] Ch {num} ({title}): {words} words | Banned: {fb}")
