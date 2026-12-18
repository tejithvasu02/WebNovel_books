---
description: Workspace standards for generating, structuring, and formatting new novels
alwaysApply: true
---

# Novel Generation Standards (Workspace Automation Rule)

Whenever the user starts or writes a new novel/book in `generated_novels/<Creator>/<Book_Title>/`, ALWAYS follow these standards automatically without asking the user to repeat them:

## 0. Pre-Flight Check (Avoid Past Mistakes)
* Before outlining a new book, check `BOOKS_CATALOG.md` and `BOOK_RULES.md` to avoid repeating premises, power systems, or past pacing/formatting mistakes.
* Whenever a new editorial, formatting, or prose correction is made, log it in `BOOK_RULES.md` or `BOOKS_CATALOG.md` so future books benefit automatically.

## 1. Folder & File Structure
* Create the project under `generated_novels/<Creator>/<Book_Title>/`:
  * `STORY_BIBLE.md` — Standardized Name & Lore Localization Table, Power System, Anti-Repetition Rules, and Master Arc Roadmap.
  * `CHAPTER_LOG.json` — Sequential state ledger (`chapter`, `title`, `location`, `active_arc`, `power_tier`, `key_characters`, `plot_thread_resolved`, `next_hook`).
  * `BEAT_SHEET_XXX_YYY.md` — 5-chapter beat sheets before writing chapters.
  * `chapters/` — **Every chapter MUST be saved as a separate `.txt` file** (`chapter_001.txt`, `chapter_002.txt`, etc.). Never put the whole book into a single file unless explicitly requested.
  * `covers/` — Store all cover images (`cover_*.jpg`) here.
  * `volumes/` — Store compiled arc/volume `.md` files here.

## 2. Chapter Length, Formatting & Pacing
* **Strict Word Count:** **1,000 – 1,200 words** per chapter (never under 1,000 words).
* **Pure Human-Written Prose (NO Symbols/Brackets/Markdown/Emojis):** Inside `.txt` chapter files, write clean, natural novel prose. Do NOT use markdown (`#`, `**`, `*`, `` ` ``), brackets (`[...]`, `{...}`), HTML comments (`<!-- ... -->`), or emojis. Render Ddraig's voice and System notifications naturally in prose or dialogue.
* **Anti-AI Prose & Scene Pacing:**
  * Ban "Not X, not Y, just Z" triads, excessive em-dashes (`—`), and adverb spam ("said coldly/calmly").
  * Ground scenes in physical sensation (sweat, burnt fabric, ringing ears, exhaustion, real wounds/costs), not just glowing auras.
  * Stick to **1–2 scenes max per chapter** so fights and dialogue breathe.
* **Opening Hook:** Start *in media res* (mid-action, mid-dialogue, or immediate tension). Never open with waking up in bed or info-dumping backstory.
* **Mid-Chapter Escalation:** Introduce a complication, counter-move, or canonical twist.
* **Closing Cliffhanger:** End on a sharp decision, unexpected arrival, or tactical trap snapping shut.

## 3. Naming & Localization (STRICT)
* Use ONLY authentic Japanese and Western anime/novel names.
* **ZERO Chinese names, Pinyin, or machine-translated phonetic spellings.**

## 4. Anti-Repetition & Continuity Engine
* **One-Beat Rule:** Never repeat a scene, confrontation, bloodline test, or system notification that already occurred.
* **Compressed System Prompts:** Keep system notifications under 3 lines; no full stat dumps unless a major tier breakthrough occurs.
* **State Ledger:** Update `CHAPTER_LOG.json` after every chapter (do **not** append `<!-- LEDGER: ... -->` HTML comments to `.txt` chapter files).
