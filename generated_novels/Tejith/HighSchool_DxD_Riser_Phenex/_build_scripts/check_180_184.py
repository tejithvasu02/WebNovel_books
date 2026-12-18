import os, re
import sys
sys.path.insert(0, r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts")

from expand_and_save_batch18 import base_dict, expansions, BANNED_WORDS

for num_str in ["180", "181", "182", "183", "184"]:
    title, base_text = base_dict[num_str]
    extra = expansions.get(num_str, "").strip()
    full = f"# Chapter {int(num_str)}: {title}\n\n" + base_text + "\n\n" + extra
    words = len(full.split())
    banned = [b for b in BANNED_WORDS if re.search(r"\b" + re.escape(b) + r"\b", full, re.IGNORECASE)]
    print(f"Chapter {num_str} ({title}): {words} words | Banned: {banned}")
