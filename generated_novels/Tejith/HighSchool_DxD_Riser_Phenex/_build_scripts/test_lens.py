import re

with open(r'C:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\patch_151_to_154.py', 'r', encoding='utf-8') as f:
    txt = f.read()

matches = re.findall(r'ch(\d+)_title = "(.*?)"\s+ch\1_content = """(.*?)"""', txt, re.DOTALL)
for num, title, body in matches:
    full = f"# Chapter {num}: {title}\n\n" + body.strip() + "\n"
    words = len(full.split())
    print(f"Ch {num}: {words} words")
