with open(r'C:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\expand_and_save_batch16.py', 'r', encoding='utf-8') as f:
    txt = f.read()

import re
raw_matches = re.findall(r'ch(\d+)_title = "(.*?)"\s+ch\1_content = """(.*?)"""', txt, re.DOTALL)
matches = {num: (title, body) for num, title, body in raw_matches}

# extract extra_paragraphs dict from the script
import ast
extra_code = re.search(r'extra_paragraphs = (\{.*?\n\})', txt, re.DOTALL).group(1)
# execute it
local_scope = {}
exec(f"extras = {extra_code}", {}, local_scope)
extras = local_scope['extras']

for num_str, (title, base_text) in matches.items():
    extra = extras.get(num_str, "").strip()
    full_content = f"# Chapter {num_str}: {title}\n\n" + base_text.strip() + "\n\n" + extra
    words = len(full_content.split())
    print(f"Ch {num_str}: {words} words")
