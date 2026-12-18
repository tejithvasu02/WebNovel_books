import os
import sys
import time
import json
import argparse
import requests
from typing import List, Dict, Any, Optional

# Ensure standard UTF-8 console output on Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass


class NovelGenerator:
    """
    Automated Multi-Chapter Novel Generator using Google Gemini API.
    Enforces strict canon anime characters, authentic lore fusion, rolling context,
    and automated book synopsis generation.
    """

    BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"

    STRICT_CANON_RULES = """
CRITICAL STORY RULES & RESTRICTIONS:
1. STRICT CANON ANIME CHARACTERS ONLY:
   - Every single character MUST be an authentic, recognized canon character from either High School DxD or One Piece.
   - PROTAGONIST: Must be a CANON anime character — ISSEI HYOUDOU, reimagined as a cunning, sharp-witted strategic prodigy who awakens Conqueror's Haki and an Ancient/Mythical Dragon Devil Fruit alongside Ddraig (Boosted Gear).
   - KEY CANON CAST:
     * DxD: Issei Hyoudou, Rias Gremory, Akeno Himejima, Asia Argento, Koneko Toujou, Kiba Yuuto, Xenovia Quarta, Rossweisse, Ravel Phoenix, Sirzechs Lucifer, Grayfia Lucifuge, Azazel, Michael, Vali Lucifer, Sona Sitri.
     * One Piece: Monkey D. Luffy, Roronoa Zoro, Nami, Nico Robin, Boa Hancock, Trafalgar D. Water Law, Silvers Rayleigh, Shanks, Edward Newgate (Whitebeard), Donquixote Doflamingo, Marshall D. Teach (Blackbeard), Fleet Admiral Sakazuki (Akainu), Kuzan, Borsalino, Five Elders (Gorosei), Imu.
   - ABSOLUTELY NO ORIGINAL CHARACTERS (NO OCs): Do NOT invent any original characters (no "Edward Vance", no random OC protagonists or captains).
2. ZERO CHINESE NAMES / ZERO CULTIVATION CLICHES:
   - Absolutely NO Chinese names (e.g. Lin, Chen, Wang, Li, Zhang, etc.).
   - Absolutely NO Chinese web novel or cultivation terms (NO qi, NO dantian, NO meridians, NO sects, NO young master, NO dao, NO face-slapping).
   - Use strictly authentic anime terms: Devil Fruits (Zoan, Logia, Paramecia), Haki (Observation, Armament, Conqueror's), Sacred Gears (Boosted Gear, Divine Dividing, Twilight Healing), Peerage Evil Pieces (King, Queen, Rook, Knight, Bishop, Pawn), Three Factions (Devils, Fallen Angels, Angels), World Government, Marines, Emperors (Yonko), Poneglyphs, Void Century, Biblical God.
3. HIGH-OCTANE PACING & STORY PROGRESSION (NO BORING PLOTS):
   - Fast-paced, high stakes, tactical battles, clever political intrigue between Underworld Houses and World Government/Marines.
   - Authentic light novel harem dynamics: playful banter, genuine romantic tension, deep loyalty, and peerage synergy.
   - Perfect cosmic lore fusion: The Void Century, Joy Boy, and Ancient Weapons are deeply intertwined with the Great War of the Three Factions and the Biblical God.
"""

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "gemini-3.5-flash-lite",
        output_dir: str = "generated_novels"
    ):
        resolved_key = api_key
        if not resolved_key and os.path.exists("api_key.txt"):
            try:
                with open("api_key.txt", "r", encoding="utf-8") as f:
                    resolved_key = f.read().strip()
            except Exception:
                pass
        if not resolved_key:
            resolved_key = os.environ.get("GEMINI_API_KEY")

        if not resolved_key:
            raise ValueError(
                "Gemini API key not found. Please provide it via api_key.txt, --api-key, or GEMINI_API_KEY env var."
            )

        self.api_key = resolved_key
        self.model = model
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def _call_gemini(self, prompt: str, max_tokens: int = 4096, temperature: float = 0.8, retries: int = 3) -> str:
        """
        Sends a generateContent request directly via Gemini REST API with retry handling.
        """
        url = f"{self.BASE_URL}/{self.model}:generateContent?key={self.api_key}"
        payload = {
            "contents": [
                {
                    "parts": [{"text": prompt}]
                }
            ],
            "generationConfig": {
                "temperature": temperature,
                "maxOutputTokens": max_tokens
            }
        }

        last_err = None
        for attempt in range(1, retries + 1):
            try:
                resp = requests.post(url, json=payload, timeout=90)
                if resp.status_code == 200:
                    data = resp.json()
                    candidates = data.get("candidates", [])
                    if candidates:
                        parts = candidates[0].get("content", {}).get("parts", [])
                        if parts:
                            return parts[0].get("text", "")
                    return ""
                else:
                    last_err = f"HTTP {resp.status_code}: {resp.text}"
            except Exception as e:
                last_err = str(e)

            if attempt < retries:
                time.sleep(2.0 * attempt)

        raise RuntimeError(f"Gemini API error after {retries} attempts: {last_err}")

    def generate_master_outline(
        self,
        fandom: str,
        core_premise: str,
        total_chapters: int = 200,
        story_bible: Optional[str] = None
    ) -> str:
        """
        Step 1: Generates the comprehensive 5-Arc master plan for up to 200 chapters.
        """
        print(f"\n[+] --- Step 1: Generating 200-Chapter Master Architecture for '{fandom}' ---")

        bible_section = f"\nAdditional Story Rules:\n{story_bible}\n" if story_bible else ""

        prompt = f"""
You are an elite light novel author and master story architect.
Create a comprehensive, epic, 5-Arc master outline for a 200-chapter crossover novel: {fandom}.

Core Premise: {core_premise}
Total Chapters: {total_chapters}
{self.STRICT_CANON_RULES}
{bible_section}

Outline Requirements:
1. Divide the 200 chapters into 5 Grand Story Arcs (approx 40 chapters per arc):
   - ARC 1 (Ch 1-40): Awakening in Kuoh & Crossing the Grand Line (Issei's cunning awakening of Haki & Dragon Fruit, Boosted Gear synergy, forming the initial peerage-crew with Rias, Akeno, and early One Piece allies).
   - ARC 2 (Ch 41-80): Underworld Rating Games & Grand Line Warlords (Alabasta / Rating Games, recruiting Nico Robin and Asia, deciphering Underworld Poneglyphs, clash with Riser and Crocodile).
   - ARC 3 (Ch 81-120): The Supernatural Schism & The Gates of Justice (Water 7 / Enies Lobby / Kokabiel Crisis, CP9 vs Gremory Peerage, Balance Breaker and Gear Fourth breakthroughs).
   - ARC 4 (Ch 121-160): The Summit War of Marineford & The Tri-Faction Accord (Khaos Brigade and World Government alliance, Marineford clash of Devils, Admirals, and Yonko, Issei rescuing comrades, Boa Hancock joining the alliance).
   - ARC 5 (Ch 161-200): The Void Century, The Fall of the Holy Land, and The Final Dawn (Invading Mary Geoise & Heaven, uncovering the cosmic link between Imu, the Ancient Kingdom, Joy Boy, and the Biblical God, the ultimate apocalyptic war, resolution and epilogue).

2. For each Arc, provide:
   - Arc Title & Dramatic Stakes
   - Key Canon Character Roles & Dynamics (Issei, Rias, Akeno, Robin, Hancock, Zoro, Luffy, Sirzechs, Azazel, etc.)
   - Major Milestones & Battle Climaxes
   - Chapter Breakdown: Milestone breakdown covering key chapter points across the arc.

Keep the tone mature, cunning, thrilling, and packed with high-level strategy and banter.
"""
        outline_text = self._call_gemini(prompt, max_tokens=8192, temperature=0.7)
        print("[✓] Master architecture generated successfully!")
        return outline_text

    def generate_book_synopsis(
        self,
        fandom: str,
        core_premise: str,
        master_outline: str
    ) -> str:
        """
        Generates a comprehensive, epic Book Synopsis summarizing the entire novel.
        """
        print("\n[+] --- Generating Full Book Synopsis & Lore Archive ---")
        prompt = f"""
You are an expert novel editor and lore archivist.
Based on the following master outline and premise, write a comprehensive, thrilling, multi-section Book Synopsis for the complete novel:

Fandom: {fandom}
Core Premise: {core_premise}
{self.STRICT_CANON_RULES}

Master Outline Reference:
{master_outline[:6000]}

Please format the Book Synopsis with the following detailed sections:
1. # Novel Title & Grand Hook
2. ## Core Premise & World Fusion (How Sacred Gears, Devil Fruits, Haki, and Underworld Magic operate together)
3. ## The Protagonist: Issei Hyoudou (The Red Dragon Strategist - powers, tactical genius, Conqueror's Haki, Dragon Fruit + Boosted Gear evolution)
4. ## The Grand Peerage & Harem Crew (Canon roles of Rias Gremory, Akeno Himejima, Asia Argento, Koneko Toujou, Xenovia Quarta, Nico Robin, Nami, Boa Hancock)
5. ## Major Factions & Key Antagonists (Underworld Devil Kings, Grigori, Heaven, World Government, Marines, Admirals, Khaos Brigade, Blackbeard, Imu)
6. ## The 5 Epic Story Arcs Breakdown (Comprehensive narrative flow from Arc 1 to Arc 5)
7. ## The Cosmic Secret: The Void Century and the Biblical God (The ancient truth revealed)
8. ## The Grand Climax & Resolution
"""
        synopsis_text = self._call_gemini(prompt, max_tokens=8192, temperature=0.7)
        print("[✓] Full book synopsis generated successfully!")
        return synopsis_text

    def generate_chapter(
        self,
        fandom: str,
        core_premise: str,
        master_outline: str,
        chapter_num: int,
        total_chapters: int,
        previous_context: str,
        target_words: int = 1000,
        story_bible: Optional[str] = None
    ) -> str:
        """
        Step 2: Generates a single long-form prose chapter using rolling context.
        """
        bible_section = f"\nStory Rules / Character Powers:\n{story_bible}\n" if story_bible else ""

        chapter_prompt = f"""
You are an expert web novel author specializing in immersive, high-pacing fanfiction.

Fandom: {fandom}
Core Premise: {core_premise}
{self.STRICT_CANON_RULES}
{bible_section}

Master Outline Reference:
{master_outline[:4000]}

Previous Chapter Context / Recaps (Events so far):
{previous_context}

Task: Write Chapter {chapter_num} of {total_chapters}.
Requirements:
- Target length: Minimum {target_words} words.
- Characters: STRICTLY CANON ANIME CHARACTERS ONLY.
  * Protagonist: Issei Hyoudou (cunning, tactical, ambitious, wielding Conqueror's Haki, Dragon Devil Fruit, and Boosted Gear).
  * Supporting: Rias Gremory, Akeno Himejima, Asia, Koneko, Kiba, Zoro, Luffy, Nami, Nico Robin, etc.
  * NO original characters (NO OCs), NO Chinese names, NO cultivation terms.
- Style: Engaging dialogue, sharp tactical minds, vivid combat choreography (Haki + Devil Fruits + Sacred Gears), and authentic light-novel romance/harem chemistry.
- Maintain continuity: Respect previous events, character development, and established power levels.
- Do not summarize or rush the ending of this chapter; write full, vivid prose scenes with cliffhangers or strong emotional/action beats.
- Start directly with the chapter title as a markdown header (# Chapter {chapter_num}: [Title]), followed by the narrative prose.
"""
        return self._call_gemini(chapter_prompt, max_tokens=8192, temperature=0.8)

    def summarize_chapter(self, chapter_text: str, chapter_num: int) -> str:
        """
        Step 3: Creates a 2-sentence recap of the chapter to feed forward in the rolling context.
        """
        summary_prompt = f"""
Summarize the key plot progression, character decisions, and ending status of this chapter in exactly 2 clear sentences.
Only use canon anime character names:

{chapter_text[:3000]}
"""
        summary = self._call_gemini(summary_prompt, max_tokens=256, temperature=0.3)
        return summary.strip()

    def run_pipeline(
        self,
        fandom: str = "High School DxD x One Piece",
        core_premise: str = "An epic fusion of High School DxD and One Piece where Sacred Gears and Devil Fruits collide.",
        total_chapters: int = 200,
        target_words: int = 1000,
        story_bible: Optional[str] = None,
        novel_title: Optional[str] = None,
        delay_seconds: float = 2.0,
        synopsis_only: bool = False
    ) -> Dict[str, Any]:
        """
        Complete end-to-end execution of the 4-step architecture with synopsis generation.
        """
        clean_title = novel_title or f"{fandom.replace(' ', '_')}_{total_chapters}_Chapters"
        novel_folder = os.path.join(self.output_dir, clean_title)
        chapters_folder = os.path.join(novel_folder, "chapters")
        os.makedirs(chapters_folder, exist_ok=True)

        outline_file = os.path.join(novel_folder, "master_outline.txt")
        synopsis_file = os.path.join(novel_folder, "synopsis.md")
        summaries_file = os.path.join(novel_folder, "chapter_summaries.json")
        full_novel_file = os.path.join(novel_folder, f"{clean_title}.txt")

        # 1. Load or Generate Master Outline
        if os.path.exists(outline_file):
            print(f"[+] Loading existing master outline from: {outline_file}")
            with open(outline_file, "r", encoding="utf-8") as f:
                master_outline = f.read()
        else:
            master_outline = self.generate_master_outline(
                fandom=fandom,
                core_premise=core_premise,
                total_chapters=total_chapters,
                story_bible=story_bible
            )
            with open(outline_file, "w", encoding="utf-8") as f:
                f.write(master_outline)

        # 2. Generate Book Synopsis
        if not os.path.exists(synopsis_file):
            synopsis_text = self.generate_book_synopsis(
                fandom=fandom,
                core_premise=core_premise,
                master_outline=master_outline
            )
            with open(synopsis_file, "w", encoding="utf-8") as f:
                f.write(synopsis_text)
        else:
            with open(synopsis_file, "r", encoding="utf-8") as f:
                synopsis_text = f.read()

        if synopsis_only:
            print(f"\n[✓] Master Outline and Book Synopsis ready in: {novel_folder}")
            return {
                "novel_folder": novel_folder,
                "master_outline": master_outline,
                "synopsis": synopsis_text
            }

        # 3. Load or Initialize Summaries for Rolling Context
        chapter_summaries = []
        if os.path.exists(summaries_file):
            try:
                with open(summaries_file, "r", encoding="utf-8") as f:
                    chapter_summaries = json.load(f)
            except Exception:
                pass

        print(f"\n[+] --- Step 2: Starting Sequential Chapter Generation (1 to {total_chapters}) ---")

        for ch_num in range(1, total_chapters + 1):
            ch_filename = os.path.join(chapters_folder, f"chapter_{ch_num:03d}.txt")

            # Resume: Skip already generated chapters
            if os.path.exists(ch_filename) and os.path.getsize(ch_filename) > 200:
                print(f"    -> Chapter {ch_num}/{total_chapters} already generated. Skipping.")
                continue

            print(f"\n[>] Writing Chapter {ch_num}/{total_chapters}...", end="", flush=True)

            # Build rolling context from last 3 chapter summaries
            if chapter_summaries:
                recent_recap = "\n".join(chapter_summaries[-3:])
                previous_context = f"Recap of most recent events:\n{recent_recap}"
            else:
                previous_context = "This is Chapter 1. Introduce Issei Hyoudou awakening his cunning intellect, Conqueror's Haki, and Dragon Devil Fruit alongside the Boosted Gear in Kuoh Academy as the worlds begin to merge."

            # Generate prose chapter
            chapter_text = self.generate_chapter(
                fandom=fandom,
                core_premise=core_premise,
                master_outline=master_outline,
                chapter_num=ch_num,
                total_chapters=total_chapters,
                previous_context=previous_context,
                target_words=target_words,
                story_bible=story_bible
            )

            # Save individual chapter
            with open(ch_filename, "w", encoding="utf-8") as f:
                f.write(chapter_text)

            word_count = len(chapter_text.split())
            print(f" Saved! (~{word_count} words).")

            # Generate summary to feed forward
            summary = self.summarize_chapter(chapter_text, ch_num)
            chapter_summaries.append(f"Chapter {ch_num} Summary: {summary}")

            # Save updated summaries
            with open(summaries_file, "w", encoding="utf-8") as f:
                json.dump(chapter_summaries, f, ensure_ascii=False, indent=2)

            # Append to merged complete book
            with open(full_novel_file, "a", encoding="utf-8") as f:
                f.write(f"\n\n{'=' * 60}\n\n{chapter_text}\n")

            time.sleep(delay_seconds)

        print(f"\n[✓] Novel Generation Complete!")
        print(f"    - Full Book File: {full_novel_file}")
        print(f"    - Book Synopsis: {synopsis_file}")
        print(f"    - Master Outline: {outline_file}")
        print(f"    - Individual Chapters: {chapters_folder}")

        return {
            "novel_folder": novel_folder,
            "full_novel_file": full_novel_file,
            "synopsis_file": synopsis_file,
            "total_generated": total_chapters
        }


def main():
    parser = argparse.ArgumentParser(description="Automated 200-Chapter Novel Generator (Gemini)")
    parser.add_argument("--fandom", default="High School DxD x One Piece", help="Fandom or universe")
    parser.add_argument("--premise", default="An epic fusion of High School DxD and One Piece where Sacred Gears and Devil Fruits collide.", help="Core premise")
    parser.add_argument("--chapters", type=int, default=200, help="Total number of chapters")
    parser.add_argument("--words", type=int, default=1000, help="Target minimum words per chapter")
    parser.add_argument("--model", default="gemini-3.5-flash-lite", help="Gemini model name")
    parser.add_argument("--api-key", default=None, help="Gemini API key")
    parser.add_argument("--title", default="One_Piece_x_HighSchool_DxD", help="Novel project title")
    parser.add_argument("--synopsis-only", action="store_true", help="Generate master outline and book synopsis only")

    args = parser.parse_args()

    try:
        generator = NovelGenerator(api_key=args.api_key, model=args.model)
        generator.run_pipeline(
            fandom=args.fandom,
            core_premise=args.premise,
            total_chapters=args.chapters,
            target_words=args.words,
            novel_title=args.title,
            synopsis_only=args.synopsis_only
        )
    except Exception as e:
        print(f"\n[!] Error: {e}")


if __name__ == "__main__":
    main()
