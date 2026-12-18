import json

with open(r'c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapter_summaries.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for c in data['chapters']:
    if 65 <= c['chapter_number'] <= 92:
        print(f"=== CH {c['chapter_number']:03d}: {c['title']} ===")
        print(c.get('summary', ''))
        print()
