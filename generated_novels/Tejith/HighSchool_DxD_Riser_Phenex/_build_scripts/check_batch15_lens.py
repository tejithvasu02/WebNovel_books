import re

banned = [
    'tapestry', 'testament', 'palpable', 'dance of', 'symphony',
    'shivers down', 'unbeknownst', 'little did they know',
    'hydraulic', 'kinetic', 'microscopic', 'massive', 'colossal',
    'suffocating', 'incandescent', 'concussive'
]

with open(r'C:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\generate_batch_15_complete.py', 'r', encoding='utf-8') as f:
    txt = f.read()

matches = re.findall(r'ch(\d+)_title = "(.*?)"\s+ch\1_content = """(.*?)"""', txt, re.DOTALL)
for num, title, body in matches:
    full = f"# Chapter {num}: {title}\n\n" + body.strip() + "\n"
    words = len(full.split())
    fb = [b for b in banned if re.search(r'\b' + re.escape(b) + r'\b', full, re.IGNORECASE)]
    print(f"Ch {num} ({title}): {words} words | Banned: {fb}")
