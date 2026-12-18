# Workspace Overview & Project Directory

Welcome to the organized workspace. All novel projects, tools, datasets, and archives have been structured into clean, modular directories.

---

## 📁 Directory Structure

```text
books web scraping/
│
├── .venv/                                # Python virtual environment
├── dataset_fanfiction/                   # Collected scraping datasets and raw fanfiction data
├── tools/                                # Core production tools and generator engines
│   ├── character_manager.py              # Character registry, stats, and relationship tracking
│   ├── dataset_collector.py              # Web scraping & dataset ingestion engine
│   ├── master_audit_and_compile.py       # Audits 200 chapters and compiles full master novels
│   └── novel_generator.py                # Core dataclass-driven novel generation engine
│
├── generated_novels/                     # Active novel projects & master manuscripts
│   │
│   ├── HighSchool_DxD_Riser_Phenex/      # Riser Phenex Reincarnation Novel Project
│   │   ├── chapters/                     # Chapter drafts & arc files
│   │   ├── _build_scripts/               # Generation & audit scripts
│   │   ├── HighSchool_DxD_Riser_Phenex_Ch01_05.md  # Fully rewritten human prose (Ch. 1–5)
│   │   ├── HighSchool_DxD_Riser_Phenex_Full_Novel.txt # Full manuscript outline (235 chapters)
│   │   ├── master_story_bible.md         # Master 10-arc roadmap, Nirvana Crucible & guardrails
│   │   ├── style_and_lore_bible.md       # Anti-AI rules, Evil Piece math & human prose cadence
│   │   ├── story_tracker.md              # Live status: 10 arcs, Crucible slots & peerage roster
│   │   ├── chapter_summaries.json        # Structured JSON summaries for all 235 chapters
│   │   └── engine_phenex.py              # Validation and generation engine for Phenex novel
│   │
│   ├── One_Piece_x_HighSchool_DxD/       # One Piece x DxD: The Azure Sovereign (Completed)
│   │   ├── revised_chapters/             # All 200 individual chapters (1,000+ words each)
│   │   ├── chapters/                     # Original draft chapters
│   │   ├── _build_scripts/               # Archived generation, expansion & patch scripts
│   │   ├── One_Piece_x_HighSchool_DxD_Revised_Full_Novel.txt # Compiled master novel (219,338 words)
│   │   ├── One_Piece_x_HighSchool_DxD.txt# Original 200-chapter reference text
│   │   ├── continuity_tracker.md         # Live continuity, power progression & arc ledger
│   │   ├── BOOK_RULES.md                 # Prose style constraints and banned clichés
│   │   ├── chapter_summaries.json        # 200-chapter roadmap & structural beats
│   │   ├── chapter_titles.json           # Master list of all 200 chapter titles
│   │   ├── master_outline.txt            # High-level narrative arcs
│   │   ├── synopsis.md                   # Novel premise and thematic summary
│   │   └── engine_revision.py            # Quality audit rules and validation engine
│   │
│   ├── One_Piece_Devil_Thief/            # 250-Chapter One Piece Project
│   │   ├── chapters/                     # Individual chapter files
│   │   ├── One_Piece_Devil_Thief.txt     # Complete novel manuscript
│   │   └── master_outline_200.json       # Structural outline
│   │
│   └── One_Piece_Iron_Will/              # 200-Chapter One Piece Project
│       ├── chapters/                     # Individual chapter files
│       ├── One_Piece_Iron_Will.txt       # Complete novel manuscript
│       └── character_registry.json       # Character database
│
├── _legacy_archive/                      # Clean storage for one-off and legacy files
│   ├── build_scripts/                    # 70+ legacy one-off builders, scrapers, and patches
│   └── transcripts/                      # Raw audio/video source transcripts
│
├── BOOK_RULES.md                         # Global fiction rules and style constraints
├── writing_guidelines.md                 # Universal writing standards & prompt templates
└── api_key.txt                           # Local environment key configuration
```

---

## 📖 Novel Projects Summary

### 1. High School DxD: Riser Phenex
- **Protagonist:** Riser Phenex (Transmigrator with aristocratic pride, loyalty to peerage, and tactical depth).
- **Core Power System:** The Nirvana Crucible (Ash Extraction, Flame Tempering, Crucible Ascendance, hard slot limits).
- **Status:**
  - **Chapters 1–5:** 100% human prose (1,300–1,940 words each), strict Evil Piece math (15 retainers), zero LitRPG brackets.
  - **Chapters 6–235:** Structured narrative outline compiled in `HighSchool_DxD_Riser_Phenex_Full_Novel.txt`.
  - **Continuity Tracking:** Real-time Crucible slot tracking and peerage gear upgrades maintained in `story_tracker.md` and `master_story_bible.md`.

### 2. One Piece x High School DxD: The Azure Sovereign
- **Protagonist:** Issei Hyoudou (Azure Dragon powers + grounded One Piece Haki progression).
- **Status:** **100% Complete & Verified.**
  - **All 200 Chapters** rewritten in immersive, grounded human prose in `revised_chapters/`.
  - **Total Word Count:** 219,338 words (average 1,096.7 words/chapter).
  - **Quality Audit:** Zero banned AI clichés, strict power scaling, earned victories.
  - **Full Book Compilation:** `One_Piece_x_HighSchool_DxD_Revised_Full_Novel.txt`.

### 3. One Piece: Devil Thief
- Complete 250-chapter manuscript (1.53 MB) in `One_Piece_Devil_Thief.txt`.

### 4. One Piece: Iron Will
- Complete 200-chapter manuscript (1.20 MB) in `One_Piece_Iron_Will.txt`.

---

## 🛠️ How to Run Core Tools

### Auditing & Compiling Novels
Run the master audit script to verify chapter counts, word counts ($\ge$ 1,000 words), check for banned AI phrases, and recompile the master file:
```powershell
python "tools/master_audit_and_compile.py"
```

### Novel Generation Engine
The modular generator dataclass engine is located in `tools/novel_generator.py` and can be imported across any novel script:
```python
from tools.novel_generator import NovelGenerator, ChapterSpec
```
