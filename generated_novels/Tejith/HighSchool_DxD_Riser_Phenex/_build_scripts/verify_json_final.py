import json

path = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapter_summaries.json"
with open(path, "r", encoding="utf-8") as f:
    data = json.load(f)

ch_list = data["chapters"]
print("Total entries in data['chapters']:", len(ch_list))
under_1000 = [c for c in ch_list if c["word_count"] < 1000]
print("Entries with word_count < 1000:", len(under_1000))
print("Min word_count:", min(c["word_count"] for c in ch_list))
print("Max word_count:", max(c["word_count"] for c in ch_list))
print("Total words in file header:", data["total_words"])
print("Sum of chapter word counts:", sum(c["word_count"] for c in ch_list))
print("Keys in root dict:", list(data.keys()))
