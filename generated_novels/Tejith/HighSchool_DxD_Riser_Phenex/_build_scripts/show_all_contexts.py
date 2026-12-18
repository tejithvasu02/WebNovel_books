from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

def show_context(ch_num, search_term, lines_before=3, lines_after=3):
    ch_file = chapters_dir / f"chapter_{ch_num:03d}.md"
    lines = ch_file.read_text(encoding="utf-8").splitlines()
    print(f"\n==================== CH {ch_num} : '{search_term}' ====================")
    for idx, l in enumerate(lines):
        if search_term.lower() in l.lower():
            start = max(0, idx - lines_before)
            end = min(len(lines), idx + lines_after + 1)
            for j in range(start, end):
                prefix = ">>> " if j == idx else "    "
                print(f"{prefix}[{j}] {lines[j]}")

# Batch 1-60 remaining
show_context(48, "decorative ornaments")
show_context(48, "standard dwarven")
show_context(48, "overpowering a Rook")
show_context(58, "champion's tunnel")

# Batch 71-110
show_context(73, "Crucible currents")
show_context(75, "spinning chambers")
show_context(92, "gymnasium")
show_context(106, "Traitors")

# Batch 111-140
show_context(114, "precipice between")
show_context(115, "bone-axe")
show_context(116, "ledger")
show_context(118, "unlocked slots")
show_context(118, "folio")
show_context(119, "It arrived as a dry")
show_context(126, "Crucible slots")
show_context(129, "five chambers")
show_context(129, "sixth movement")
show_context(131, "Conceptual Resonance")
show_context(131, "Slot 2")
show_context(132, "Ash Sifter")
show_context(135, "Crucible slots")
show_context(137, "Karlamine remained")
show_context(138, "integrated slots")
