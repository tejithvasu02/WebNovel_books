import os, json, re
from collections import Counter
from pathlib import Path

ROOT = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex")
CH_DIR = ROOT / "chapters"
SUMMARIES_PATH = ROOT / "chapter_summaries.json"
TRACKER_PATH = ROOT / "story_tracker.md"
FULL_NOVEL_PATH = ROOT / "HighSchool_DxD_Riser_Phenex_Full_Novel.txt"

BANNED_WORDS = [
    r"\bmassive\b", r"\bcolossal\b", r"\bkinetic\b", r"\bconcussive\b",
    r"\bpneumatic\b", r"\bhydraulic\b", r"\btitanic\b", r"\bsuffocating\b",
    r"\bfathomless\b", r"\babyss\b", r"\bincandescent\b", r"\bvulcanized\b",
    r"\bpalpable\b", r"\btapestry\b", r"\bsymphony\b", r"\btestament\b",
    r"\bkaleidoscope\b", r"\bundeniable\b", r"\bunspoken\b", r"\bunbidden\b",
    r"\bsupersonic\b", r"\bthermonuclear\b", r"\bmicroscopic\b", r"\bmonomolecular\b",
    r"\bunbeknownst\b", r"\blittle did (he|she|they) know\b",
    r"\bin a fraction of a second\b", r"\bcopper-smelling blood\b",
    r"\bscent of ozone\b", r"\bunseen atmospheric pressure\b",
    r"\bprimal terror\b", r"\bstark reminder\b", r"\bshivers? (ran )?down\b",
    r"\bin that moment\b", r"\bthe silence was deafening\b", r"\bdance of\b",
    r"\borb(s)?\b",
]

ARCS = [
    (1, 1, 20, "HighSchool_DxD_Riser_Phenex_Arc01_Ch01_20.md", "Arc 1: Awakening & The Kuoh Settlement"),
    (2, 21, 42, "HighSchool_DxD_Riser_Phenex_Arc02_Ch21_42.md", "Arc 2: The Underworld Training Arc"),
    (3, 43, 64, "HighSchool_DxD_Riser_Phenex_Arc03_Ch43_64.md", "Arc 3: Kokabiel's Fall & The Three Factions Summit"),
    (4, 65, 92, "HighSchool_DxD_Riser_Phenex_Arc04_Ch65_92.md", "Arc 4: The Hero Faction & Kyoto Expedition"),
    (5, 93, 118, "HighSchool_DxD_Riser_Phenex_Arc05_Ch93_118.md", "Arc 5: The Agreas Crisis & Runic Awakening"),
    (6, 119, 144, "HighSchool_DxD_Riser_Phenex_Arc06_Ch119_144.md", "Arc 6: Rating Game Ascent & The Dragon King Spars"),
    (7, 145, 168, "HighSchool_DxD_Riser_Phenex_Arc07_Ch145_168.md", "Arc 7: The Hades Shadow & Tartarus Crucible"),
    (8, 169, 192, "HighSchool_DxD_Riser_Phenex_Arc08_Ch169_192.md", "Arc 8: Trihexa & The Great Red Benchmark"),
    (9, 193, 214, "HighSchool_DxD_Riser_Phenex_Arc09_Ch193_214.md", "Arc 9: Azazel Cup & World Cup Ascent"),
    (10, 215, 237, "HighSchool_DxD_Riser_Phenex_Arc10_Ch215_237.md", "Arc 10: ExE, Regalzeva & Transcendent Coronation (with Epilogues)"),
]


def check_banned(text):
    return [b for b in BANNED_WORDS if re.search(b, text, re.IGNORECASE)]


def run_full_pipeline():
    total_chapters = 237
    print(f"=== STEP 1: AUDITING ALL {total_chapters} CHAPTERS ===")

    chapter_words = {}
    errors = []
    smirk_chapters = []

    for ch_num in range(1, total_chapters + 1):
        f = CH_DIR / f"chapter_{ch_num:03d}.txt"
        if not f.exists():
            errors.append(f"Missing file: chapter_{ch_num:03d}.txt")
            continue
        txt = f.read_text(encoding="utf-8")
        words = len(txt.split())
        chapter_words[ch_num] = words

        if words < 1000:
            errors.append(f"Ch {ch_num:03d}: Only {words} words (< 1000)")

        banned_found = check_banned(txt)
        if banned_found:
            errors.append(f"Ch {ch_num:03d}: Banned words/tropes found -> {banned_found}")

        if re.search(r"\b(sixteen|16)\s+(devils|retainers|pieces|combatants)\b", txt, re.I):
            errors.append(f"Ch {ch_num:03d}: Invalid 16-piece count")

        if re.search(r"\bSairorg\b", txt):
            errors.append(f"Ch {ch_num:03d}: Misspelled Sairorg")

        paras = [p.strip() for p in txt.split("\n\n") if len(p.strip()) > 40]
        dups = [p[:50] for p, c in Counter(paras).items() if c > 1]
        if dups:
            errors.append(f"Ch {ch_num:03d}: Duplicate paragraphs -> {dups}")

        smirks = len(re.findall(r"\bsmirk(s|ed|ing)?\b", txt, re.I))
        if smirks > 1:
            errors.append(f"Ch {ch_num:03d}: Multiple smirks ({smirks})")
        if smirks:
            smirk_chapters.append(ch_num)

    for a, b in zip(smirk_chapters, smirk_chapters[1:]):
        if b - a < 3:
            errors.append(f"Smirk frequency < 3 chapters apart: Ch {a} and Ch {b}")

    if errors:
        print(f"AUDIT FAILED with {len(errors)} errors:")
        for e in errors[:25]:
            print("  ", e)
        return False

    total_novel_words = sum(chapter_words.values())
    avg_words = total_novel_words / len(chapter_words)
    min_ch = min(chapter_words, key=chapter_words.get)
    max_ch = max(chapter_words, key=chapter_words.get)

    print(f"AUDIT PASSED: All {total_chapters} chapters clean!")
    print(f"Total Words: {total_novel_words:,}")
    print(f"Average Words/Chapter: {avg_words:.1f}")
    print(f"Minimum: {chapter_words[min_ch]:,} words (Ch {min_ch:03d})")
    print(f"Maximum: {chapter_words[max_ch]:,} words (Ch {max_ch:03d})")

    print(f"\n=== STEP 2: RECOMPILING ALL 10 MASTER VOLUMES & FULL NOVEL ===")
    vol_stats = []
    full_novel_chunks = ["# High School DxD: Riser Phenex — Complete Edition (Chapters 1–237)\n\n"]
    for arc_num, start_ch, end_ch, filename, title in ARCS:
        vol_file = ROOT / filename
        vol_lines = [f"# High School DxD: Riser Phenex\n## {title} (Chapters {start_ch}–{end_ch})\n\n"]
        full_novel_chunks.append(f"================================================================================\n{title} (Chapters {start_ch}–{end_ch})\n================================================================================\n\n")
        for ch in range(start_ch, end_ch + 1):
            ch_txt = (CH_DIR / f"chapter_{ch:03d}.txt").read_text(encoding="utf-8").strip()
            vol_lines.append(ch_txt)
            vol_lines.append("\n\n---\n\n")
            full_novel_chunks.append(ch_txt)
            full_novel_chunks.append("\n\n---\n\n")
        full_vol_txt = "".join(vol_lines).strip() + "\n"
        vol_file.write_text(full_vol_txt, encoding="utf-8")
        vol_w = len(full_vol_txt.split())
        vol_stats.append({
            "arc": arc_num,
            "filename": filename,
            "range": f"Ch {start_ch:03d}–{end_ch:03d}",
            "title": title,
            "words": vol_w,
        })
        print(f"Compiled Arc {arc_num:02d}: {filename} -> {vol_w:,} words across {end_ch - start_ch + 1} chapters.")

    full_novel_txt = "".join(full_novel_chunks).strip() + "\n"
    FULL_NOVEL_PATH.write_text(full_novel_txt, encoding="utf-8")
    print(f"Compiled Full Novel: {FULL_NOVEL_PATH.name} -> {len(full_novel_txt.split()):,} words across {total_chapters} chapters.")

    print(f"\n=== STEP 3: SYNCHRONIZING CHAPTER_SUMMARIES.JSON ===")
    old_data = json.loads(SUMMARIES_PATH.read_text(encoding="utf-8"))
    existing_chapters = old_data.get("chapters", [])
    chapters_by_num = {ch["chapter_number"]: ch for ch in existing_chapters if isinstance(ch, dict) and "chapter_number" in ch}

    new_chapters_list = []
    for ch_num in range(1, total_chapters + 1):
        ch_file = CH_DIR / f"chapter_{ch_num:03d}.txt"
        content = ch_file.read_text(encoding="utf-8")
        first_line = content.split("\n")[0]
        m = re.search(r"^#\s*Chapter\s*\d+:\s*(.*)", first_line)
        title = m.group(1).strip() if m else chapters_by_num.get(ch_num, {}).get("title", f"Chapter {ch_num}")

        arc_name = "Unknown Arc"
        for _, s, e, _, name in ARCS:
            if s <= ch_num <= e:
                arc_name = name
                break

        entry = {
            "chapter_number": ch_num,
            "title": title,
            "word_count": chapter_words[ch_num],
            "arc": arc_name,
        }
        if ch_num in chapters_by_num and "summary" in chapters_by_num[ch_num]:
            entry["summary"] = chapters_by_num[ch_num]["summary"]
        new_chapters_list.append(entry)

    clean_json = {
        "total_chapters": len(new_chapters_list),
        "total_words": total_novel_words,
        "average_words_per_chapter": round(total_novel_words / len(new_chapters_list), 1),
        "arcs": 10,
        "chapters": new_chapters_list,
    }
    SUMMARIES_PATH.write_text(json.dumps(clean_json, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Synchronized chapter_summaries.json -> {total_novel_words:,} total words across {len(new_chapters_list)} chapters.")

    print(f"\n=== STEP 4: UPDATING STORY_TRACKER.MD ===")
    tracker_lines = [
        "# Story Tracker: High School DxD: Riser Phenex\n\n",
        "## Global Novel Status\n",
        "- **Overall Status:** Complete (100% Finished, V4 Polished & Epilogues Included)\n",
        f"- **Total Chapters:** {total_chapters} / {total_chapters}\n",
        f"- **Total Word Count:** {total_novel_words:,} words\n",
        f"- **Average Word Count per Chapter:** {avg_words:.1f} words\n",
        f"- **Minimum Word Count:** {chapter_words[min_ch]:,} words (Chapter {min_ch:03d})\n",
        f"- **Maximum Word Count:** {chapter_words[max_ch]:,} words (Chapter {max_ch:03d})\n",
        f"- **Banned AI Clichés / Buzzwords:** 0 across all {total_chapters} chapters (Full Engine + Style Bible Audit)\n",
        "- **Canon Evil Pieces Integrity:** 15 Retainers (1 Queen, 2 Knights, 2 Rooks, 2 Bishops, 8 Pawns) + 1 King = 16 Total (100% Strict Canon)\n",
        "- **Crucible Architecture:** 6 Chambers / 6 Slots (Slot 1 Ancestral Phenex Flame, Slot 2 Heat-Absorption Core, Slot 3 Ember-Sight, Slot 4 Ash Extraction & Runic Solar Matrix, Slot 5 Reality-Anchor Flame from Ophis Ouroboros essence, Slot 6 Crown of the Sol Phoenix)\n\n",
        "---\n\n",
        "## Arc Breakdown & Master Volumes\n\n",
        "| Arc | Chapters | Title | Word Count | Status | Master Volume File |\n",
        "| :--- | :--- | :--- | :--- | :--- | :--- |\n",
    ]

    for v in vol_stats:
        clean_title = v["title"].split(": ")[1] if ": " in v["title"] else v["title"]
        tracker_lines.append(f"| **Arc {v['arc']}** | {v['range']} | {clean_title} | {v['words']:,} | Complete (PASS) | `{v['filename']}` |\n")

    tracker_lines.append(f"\n**Grand Total:** {total_chapters} Chapters | {total_novel_words:,} Words | 100% Verified Quality Standards\n")
    TRACKER_PATH.write_text("".join(tracker_lines), encoding="utf-8")
    print("Updated story_tracker.md successfully!")
    print("\nALL 237 CHAPTERS AUDITED, RECOMPILED, AND SYNCHRONIZED SUCCESSFULLY!")
    return True


if __name__ == "__main__":
    ok = run_full_pipeline()
    raise SystemExit(0 if ok else 1)
