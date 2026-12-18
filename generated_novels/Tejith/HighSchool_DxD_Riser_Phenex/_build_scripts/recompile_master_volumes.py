import os, json
from pathlib import Path

novel_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex")
chapters_dir = novel_dir / "chapters"

# Define 10 Arcs
ARCS = [
    (1, 1, 20, "HighSchool_DxD_Riser_Phenex_Arc01_Ch01_20.md", "Arc 1: The Rebirth of Fire (Chapters 1-20)"),
    (2, 21, 42, "HighSchool_DxD_Riser_Phenex_Arc02_Ch21_42.md", "Arc 2: Forging the Anvil (Chapters 21-42)"),
    (3, 43, 64, "HighSchool_DxD_Riser_Phenex_Arc03_Ch43_64.md", "Arc 3: The Rating Game of Destiny (Chapters 43-64)"),
    (4, 65, 92, "HighSchool_DxD_Riser_Phenex_Arc04_Ch65_92.md", "Arc 4: The Northern Hearth & Underworld Summit (Chapters 65-92)"),
    (5, 93, 118, "HighSchool_DxD_Riser_Phenex_Arc05_Ch93_118.md", "Arc 5: The Kokabiel Crisis & The Tri-Faction Accord (Chapters 93-118)"),
    (6, 119, 144, "HighSchool_DxD_Riser_Phenex_Arc06_Ch119_144.md", "Arc 6: The Hero Faction Clash & The Young Devils Gathering (Chapters 119-144)"),
    (7, 145, 168, "HighSchool_DxD_Riser_Phenex_Arc07_Ch145_168.md", "Arc 7: The Khaos Brigade Offensive & Kyuubi Alliance (Chapters 145-168)"),
    (8, 169, 192, "HighSchool_DxD_Riser_Phenex_Arc08_Ch169_192.md", "Arc 8: The Hades Conspiracy & Underworld Civil War (Chapters 169-192)"),
    (9, 193, 214, "HighSchool_DxD_Riser_Phenex_Arc09_Ch193_214.md", "Arc 9: The Beast of the Apocalypse & Tri-Hexa Awakening (Chapters 193-214)"),
    (10, 215, 235, "HighSchool_DxD_Riser_Phenex_Arc10_Ch215_235.md", "Arc 10: The Sovereign Sun King & Grand Finale (Chapters 215-235)"),
]

def recompile_master_volumes():
    print("--- RECOMPILING ALL 10 MASTER VOLUMES ---")
    volume_stats = []
    
    for arc_num, start_ch, end_ch, filename, title in ARCS:
        vol_file = novel_dir / filename
        vol_lines = [f"# High School DxD: Riser Phenex\n## {title}\n\n"]
        total_vol_words = 0
        
        for ch in range(start_ch, end_ch + 1):
            ch_file = chapters_dir / f"chapter_{ch:03d}.md"
            if not ch_file.exists():
                print(f"ERROR: Missing chapter file {ch_file}")
                return
            content = ch_file.read_text(encoding="utf-8").strip()
            ch_words = len(content.split())
            total_vol_words += ch_words
            vol_lines.append(content)
            vol_lines.append("\n\n---\n\n")
            
        full_vol_text = "".join(vol_lines).strip()
        vol_file.write_text(full_vol_text, encoding="utf-8")
        actual_words = len(full_vol_text.split())
        volume_stats.append({
            "arc": arc_num,
            "filename": filename,
            "chapters": f"Ch {start_ch}-{end_ch}",
            "words": actual_words
        })
        print(f"Arc {arc_num:02d} ({filename}): {actual_words:,} words across {end_ch - start_ch + 1} chapters.")
        
    return volume_stats

if __name__ == "__main__":
    recompile_master_volumes()
