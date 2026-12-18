from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_file_end(ch_num, lines_count=20):
    p = chapters_dir / f"chapter_{ch_num:03d}.md"
    lines = p.read_text(encoding="utf-8").splitlines()
    print(f"=== END OF CH {ch_num} ===")
    for j in range(max(0, len(lines) - lines_count), len(lines)):
        print(f"[{j}] {lines[j]}")

def dump_file_start(ch_num, lines_count=20):
    p = chapters_dir / f"chapter_{ch_num:03d}.md"
    lines = p.read_text(encoding="utf-8").splitlines()
    print(f"=== START OF CH {ch_num} ===")
    for j in range(min(lines_count, len(lines))):
        print(f"[{j}] {lines[j]}")

dump_file_end(106, 25)
dump_range = lambda ch, term: [print(f"[{i}] {l}") for i, l in enumerate((chapters_dir / f"chapter_{ch:03d}.md").read_text(encoding="utf-8").splitlines()) if term.lower() in l.lower()]

print("--- CH 114 ---")
dump_range(114, "precipice")
print("--- CH 115 ---")
dump_range(115, "bone-axe")
print("--- CH 116 ---")
dump_range(116, "ledger")
print("--- CH 118 ---")
dump_range(118, "unlocked slots")
dump_range(118, "four slots")
dump_range(118, "silent")
print("--- CH 119 ---")
dump_file_start(119, 15)
print("--- CH 126 ---")
dump_range(126, "Crucible slots")
print("--- CH 129 ---")
dump_range(129, "five chambers")
dump_range(129, "sixth movement")
print("--- CH 131 ---")
dump_range(131, "Slot")
dump_range(131, "Divine Piercing")
print("--- CH 132 ---")
dump_range(132, "Slot 3")
print("--- CH 135 ---")
dump_range(135, "Crucible slots")
print("--- CH 137 ---")
dump_file_end(137, 20)
print("--- CH 138 ---")
dump_range(138, "integrated slots")
