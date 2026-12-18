import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"

def check_item(ch_num, search_regex, label):
    path = os.path.join(CH_DIR, f"chapter_{ch_num:03d}.md")
    if not os.path.exists(path):
        print(f"[MISSING] Ch {ch_num}")
        return
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    m = re.findall(search_regex, text, re.IGNORECASE)
    print(f"Ch {ch_num:03d} [{label}]: {len(m)} occurrences -> {m[:3]}")

print("Checking V3 audit items in current chapter files:")
check_item(10, r"Lady Phenex.*?(?:silver-haired|Grayfia)", "Ch 10 Grayfia description under Lady Phenex")
check_item(24, r"violin\s+case", "Ch 24 violin case")
check_item(36, r"third\s+slot.*?Ash\s+Extraction", "Ch 36 third slot Ash Extraction")
check_item(41, r"two\s+days", "Ch 41 two days")
check_item(44, r"(?:heavy\s+Pawn|Phenex\s+Pawn)", "Ch 44 Siris as Pawn")
check_item(46, r"Phenex\s+Pawn", "Ch 46 Siris as Pawn")
check_item(47, r"Pawns\s+shouldn't\s+have", "Ch 47 Siris as Pawn")
check_item(48, r"(?:unpromoted\s+Pawn|Pawn\s+used|leave\s+his\s+Pawns)", "Ch 48 Siris as Pawn")
check_item(49, r"single\s+Phenex\s+Pawn", "Ch 49 Siris as Pawn")
check_item(50, r"black\s+hair", "Ch 50 Yubelluna black hair")
check_item(51, r"four\s+to\s+zero", "Ch 51 four to zero")
check_item(56, r"He withdrew his hand from her sternum", "Ch 56 duplicate sentence")
check_item(58, r"champion'?s\s+tunnel", "Ch 58 champion tunnel")
check_item(59, r"spared\s+by\s+a\s+King", "Ch 59 closing quote")
check_item(60, r"Asia\s+Argento\s+and\s+the\s+Phenex\s+medical\s+staff", "Ch 60 Asia instead of Mihae")
check_item(73, r"four\s+Crucible\s+currents", "Ch 73 four currents")
check_item(75, r"four\s+spinning\s+chambers", "Ch 75 four chambers")
check_item(85, r"Ember-Sight", "Ch 85 Ember-Sight in list")
check_item(92, r"gymnasium", "Ch 92 gymnasium")
check_item(114, r"precipice\s+between\s+high-class", "Ch 114 high-class threshold")
check_item(115, r"bone-axe\s+of\s+an\s+Asgardian", "Ch 115 Asgardian frost-golem")
check_item(118, r"four\s+unlocked\s+slots|four\s+slots", "Ch 118 four slots")
check_item(126, r"four\s+integrated\s+Crucible\s+slots", "Ch 126 four slots")
check_item(129, r"sixth\s+movement", "Ch 129 sixth movement")
check_item(132, r"Slot\s+3.*?(?:Ash\s+Sifter|pellet)", "Ch 132 Slot 3 Ash Sifter")
check_item(135, r"four\s+Crucible\s+slots", "Ch 135 four Crucible slots")
check_item(138, r"four\s+integrated\s+slots", "Ch 138 four integrated slots")
