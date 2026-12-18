import os
import re

CHAPTERS_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_Iron_Will\chapters"

def run_checks():
    all_passed = True
    errors = []

    # 1. Header checks
    for i in range(1, 201):
        fpath = os.path.join(CHAPTERS_DIR, f"chapter_{i:03d}.txt")
        if not os.path.exists(fpath):
            errors.append(f"Missing chapter file: chapter_{i:03d}.txt")
            all_passed = False
            continue
        with open(fpath, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
        if not lines:
            errors.append(f"Chapter {i} is empty!")
            all_passed = False
            continue
        l1 = lines[0]
        if not re.match(rf"^# Chapter {i}: .+", l1):
            errors.append(f"Chapter {i} Line 1 does not match expected header format! Got: {l1}")
            all_passed = False

    # 2. Check banned words
    massive_count = 0
    colossal_count = 0
    for i in range(1, 201):
        fpath = os.path.join(CHAPTERS_DIR, f"chapter_{i:03d}.txt")
        with open(fpath, "r", encoding="utf-8") as f:
            text = f.read()
        m_matches = re.findall(r'\bmassive\b', text, re.I)
        if m_matches:
            errors.append(f"Chapter {i} contains 'massive': {m_matches}")
            massive_count += len(m_matches)
            all_passed = False
        c_matches = re.findall(r'\bcolossal\b', text, re.I)
        if c_matches:
            errors.append(f"Chapter {i} contains 'colossal': {c_matches}")
            colossal_count += len(c_matches)
            all_passed = False

    # 3. Check typos
    checks = [
        (87, '"Straw Hat?!"', '"M-Straw Hat?!"'),
        (89, 'While Luffy devoured', 'While Luffy devours'),
        (120, 'Luffy planted his bare feet', 'Luffy plant his bare feet'),
        (152, 'ever dared attempt', 'ever dared attempted'),
        (180, 'Zoro smirked', 'Zoro smirks'),
        (193, 'circular dais', 'circular dias'),
        (85, 'at Sabaody a few days ago', 'at Sabaody yesterday'),
        (90, 'snipping the stone wall mounts anchoring their Seastone chains', 'snipping the Seastone locks'),
        (91, 'commandeer the Marine battleship', None),
        (100, '*Hiken!*', '*Hissatsu: Hiken!*'),
        (103, "he's my captain", "he’s my crew's sworn ally"),
        (103, "rendezvoused with Bepo", None),
        (104, 'Crimson hair drifted in the smoke, and three jagged scars crossed his left eye.', 'weathered straw hat dangling from his hip'),
        (105, '"Chopper..."', None),
        (105, '"Robin..."', None),
        (105, '"Brook..."', None),
        (106, "placing Rayleigh's Vivre Card fragment", "placing his Vivre Card fragment"),
        (108, "A year and a half after the fall of Marineford, Silvers Rayleigh packed his small leather satchel", "phantom white feline"),
        (108, "snowfield of Impel Down", "executioners' blades"),
        (109, "Swallowed Pride on Kuraigana", None),
        (109, "iron-boned captain's crew", "rubber-boned captain's crew"),
        (110, "Revolution, Medicine, and the Soul King's Blade", None),
        (110, "Nico Robin", None),
        (110, "Tony Tony Chopper", None),
        (110, "Soul King", None),
        (112, "Grove 42", "Grove 17"),
        (112, "All ten of them have arrived", "All seven of them have arrived"),
        (114, "iron-skull", "rubber-brain"),
        (115, "Chopper, Robin, Franky, and Brook", None),
        (125, "infiltrate Doflamingo's SAD", None),
        (136, "GET YOUR FILTHY BOOT OFF MY CREWMATE!", "GET YOUR FILTHY BOOT OFF MY ALLY!"),
        (149, "Chopper, and Brook stood on the cliffside", None),
        (161, "stolen from the treasure vault", None),
        (165, "honoring Pedro's selfless sacrifice", None),
        (167, "Chopper, Robin, Franky, Brook", None),
        (175, "Chopper holding his rumble sphere", None),
        (175, "Twelve souls", "Nine warriors. Zero Devil Fruits"),
        (176, "Zoro drew Enma", "Zoro drew Shusui"),
        (177, "Soul Solid", "Nine warriors. Zero Devil Fruits"),
        (181, "and the cursed blade Enma", "and the black blade Shusui"),
        (189, "TO OUR NEW CREWMATE!", "TO THE NINE STRAW HATS!"),
        (191, "with Enma and Wado Ichimonji", "with Enma and Shusui"),
        (197, "and drew Enma", "and drew Shusui"),
        (199, "toppled the Empty Throne", None),
        (199, "at Chopper, at Robin", None),
        (200, "Red-Haired Shanks stood at the forecastle of the Red Force", None),
        (200, "Twelve souls. One shared, immortal dream.", "Nine souls. Zero Devil Fruits"),
    ]

    for ch, must_have, must_not_have in checks:
        fpath = os.path.join(CHAPTERS_DIR, f"chapter_{ch:03d}.txt")
        with open(fpath, "r", encoding="utf-8") as f:
            c = f.read()
        if must_have and must_have not in c:
            errors.append(f"Chapter {ch} MISSING required text: '{must_have}'")
            all_passed = False
        if must_not_have and must_not_have in c:
            errors.append(f"Chapter {ch} STILL CONTAINS forbidden text: '{must_not_have}'")
            all_passed = False

    print(f"Total check errors: {len(errors)}")
    for e in errors[:30]:
        print("  -", e)
    if not errors:
        print("ALL VERIFICATION CHECKS PASSED WITH 100% SUCCESS!")

if __name__ == "__main__":
    run_checks()
