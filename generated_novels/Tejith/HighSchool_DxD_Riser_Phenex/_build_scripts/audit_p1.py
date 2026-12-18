import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_batch_17_p1.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's extract ch165 through ch169
raw_matches = re.findall(r'ch(\d+)_title\s*=\s*"(.*?)"\s+ch\1_content\s*=\s*"""(.*?)"""', code, re.DOTALL)
for num, title, body in raw_matches:
    full = f"# Chapter {num}: {title}\n\n" + body.strip() + "\n"
    words = len(full.split())
    banned = [b for b in BANNED_WORDS if re.search(r"\b" + re.escape(b) + r"\b", full, re.IGNORECASE)]
    print(f"Chapter {num} ({title}): {words} words | Banned: {banned}")
