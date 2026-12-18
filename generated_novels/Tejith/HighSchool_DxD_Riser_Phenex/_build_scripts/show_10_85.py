from pathlib import Path
chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def dump_surrounding(ch_num, term, count=10):
    lines = (chapters_dir / f"chapter_{ch_num:03d}.md").read_text(encoding="utf-8").splitlines()
    for i, l in enumerate(lines):
        if term.lower() in l.lower():
            for j in range(max(0, i-count), min(len(lines), i+count+1)):
                print(f"[{j}] {lines[j]}")

print("=== CH 10 ===")
dump_surrounding(10, "Lady Phenex")
print("=== CH 85 ===")
dump_surrounding(85, "five chambers")
