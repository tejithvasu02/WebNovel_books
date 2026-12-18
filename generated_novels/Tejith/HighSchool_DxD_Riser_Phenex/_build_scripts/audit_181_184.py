import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\expand_and_save_batch18.py", "r", encoding="utf-8") as f:
    text = f.read()

from expand_and_save_batch18 import base_dict, expansions

for num_str in ["181", "182", "183", "184"]:
    title, base_text = base_dict[num_str]
    extra = expansions.get(num_str, "").strip()
    full = f"# Chapter {int(num_str)}: {title}\n\n" + base_text + "\n\n" + extra
    words = len(full.split())
    banned = [b for b in BANNED_WORDS if re.search(r"\b" + re.escape(b) + r"\b", full, re.IGNORECASE)]
    print(f"Chapter {num_str}: {words} words | Banned: {banned}")
