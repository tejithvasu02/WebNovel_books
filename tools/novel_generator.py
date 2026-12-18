import os
import sys
import time
import json
import re
import argparse
import requests
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Tuple

# Ensure standard UTF-8 console output on Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass


# ==============================================================================
# 1. BANNED AI CLICHÉS, FILLERS, AND TROPES (ANTI-AI BLACKLIST)
# ==============================================================================

BANNED_AI_PATTERNS = [
    # Pseudo-profound filler & clichés
    r"\ba testament to\b",
    r"\ba testament of\b",
    r"\ba stark reminder\b",
    r"\bshivers? ran down (?:his|her|their|my) spine\b",
    r"\bunspoken (?:understanding|agreement|bond|rule)\b",
    r"\blittle did (?:they|he|she|anyone) know\b",
    r"\bin that moment\b",
    r"\bin this moment\b",
    r"\bpalpable tension\b",
    r"\btension was palpable\b",
    r"\bthe silence was deafening\b",
    r"\bdeafening silence\b",
    r"\bthe air (?:was|hung) thick with\b",
    r"\blike a moth to a flame\b",
    r"\bdance of shadows\b",
    r"\blabyrinth of (?:thoughts|emotions|passageways)\b",
    r"\bonly time would tell\b",
    r"\bonly time will tell\b",
    r"\bas if on cue\b",
    r"\btruth be told\b",
    r"\bat the end of the day\b",
    r"\bcouldn't help but (?:feel|think|wonder|stare)\b",
    r"\bcould not help but (?:feel|think|wonder|stare)\b",
    r"\bfelt a (?:surge|wave|rush) of\b",
    r"\bwaves of nausea\b",
    r"\ba whirlwind of emotions\b",
    r"\bseared into (?:his|her|their|my) memory\b",
    r"\betched (?:in|on) (?:his|her|their) face\b",
    r"\bpin-drop silence\b",
    r"\ba roller ?coaster of emotions\b",
    r"\ba myriad of\b",
    r"\bunbeknownst to (?:them|him|her)\b",
    r"\bheavy with (?:meaning|significance|implication)\b",
    # Specific sensory & melodramatic stock clichés
    r"\bcopper-smelling(?: blood)?\b",
    r"\b(?:scent|smell) of ozone\b",
    r"\bunseen atmospheric pressure\b",
    r"\bprimal terror\b",
    # Expanded WebNovel / AI filler tells
    r"\bsmirked\b",
    r"\bdarkly\b",
    r"\bvisceral\b",
    r"\bpredatory\b",
    r"\beyes widened\b",
    r"\bshattered the silence\b",
    r"\bmassive\b",
    r"\bcolossal\b",
    r"\btapestry\b",
    r"\bsymphony\b",
]

# Replacement suggestions for minor automatic sanitization
CLICHE_REPLACEMENTS = {
    "a testament to": "proof of",
    "a stark reminder": "a reminder",
    "in that moment": "right then",
    "in this moment": "now",
    "the silence was deafening": "nobody spoke",
    "as if on cue": "right on time",
    "truth be told": "honestly",
    "at the end of the day": "ultimately",
}


# ==============================================================================
# 2. CHARACTER & GENDER REGISTRY (STRICT IMMUTABLE GENDER INTEGRITY)
# ==============================================================================

@dataclass
class CharacterProfile:
    name: str
    gender: str          # "male", "female", "non-binary"
    pronouns: List[str]  # e.g., ["he", "him", "his", "himself"]
    role: str            # e.g., "Protagonist", "Antagonist", "Rival", "Partner"
    voice_notes: str     # Speech habits, cadence, vocabulary quirks
    canon_traits: str    # Lore traits, physical description, powers/abilities

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "gender": self.gender,
            "pronouns": self.pronouns,
            "role": self.role,
            "voice_notes": self.voice_notes,
            "canon_traits": self.canon_traits,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CharacterProfile":
        return cls(
            name=data.get("name", "Unknown"),
            gender=data.get("gender", "unknown").lower(),
            pronouns=data.get("pronouns", []),
            role=data.get("role", "Cast Member"),
            voice_notes=data.get("voice_notes", "Natural spoken dialogue"),
            canon_traits=data.get("canon_traits", ""),
        )


class CharacterRegistry:
    """
    Maintains strict character gender, pronouns, traits, and dialogue voice
    to eliminate pronoun swapping and canon drift.
    """

    def __init__(self, characters: Optional[List[CharacterProfile]] = None):
        self.characters: Dict[str, CharacterProfile] = {}
        if characters:
            for ch in characters:
                self.add_character(ch)

    def add_character(self, profile: CharacterProfile):
        self.characters[profile.name.strip().lower()] = profile

    def get_character(self, name: str) -> Optional[CharacterProfile]:
        return self.characters.get(name.strip().lower())

    def format_for_prompt(self) -> str:
        if not self.characters:
            return "No predefined character registry. Maintain strict consistency with any introduced names and genders."

        lines = [
            "| Character Name | Gender | Allowed Pronouns | Story Role | Dialogue Voice & Mannerisms |",
            "|---|---|---|---|---|",
        ]
        for ch in self.characters.values():
            pronoun_str = "/".join(ch.pronouns) if ch.pronouns else ch.gender
            lines.append(
                f"| **{ch.name}** | {ch.gender.upper()} | `{pronoun_str}` | {ch.role} | {ch.voice_notes} |"
            )

        instructions = (
            "\n### IMMUTABLE GENDER & CHARACTER INTEGRITY RULES:\n"
            + "\n".join(lines)
            + "\n\nCRITICAL DIRECTIVE:\n"
            + "- GENDERS AND PRONOUNS ARE STRICTLY LOCKED. Never swap, invert, or confuse any character's pronouns.\n"
            + "- If a character is marked MALE, refer to him ONLY with he/him/his. Never use she/her.\n"
            + "- If a character is marked FEMALE, refer to her ONLY with she/her/hers. Never use he/him.\n"
            + "- Keep character knowledge, relationships, and canon abilities consistent at all times."
        )
        return instructions

    def lint_pronouns(self, text: str) -> List[str]:
        """
        Scans text for probable gender/pronoun collisions.
        """
        issues = []
        sentences = re.split(r"[.!?]+", text)
        for s in sentences:
            s_clean = s.strip()
            for ch in self.characters.values():
                # Check if character's name is in this sentence
                if re.search(rf"\b{re.escape(ch.name)}\b", s_clean, re.IGNORECASE):
                    # Check for opposite pronouns when no opposing character is present
                    if ch.gender == "female":
                        # Flag suspicious 'he / him / his' in the same sentence if no male character is named
                        has_other_male = any(
                            o.gender == "male" and re.search(rf"\b{re.escape(o.name)}\b", s_clean, re.IGNORECASE)
                            for o in self.characters.values()
                        )
                        if not has_other_male:
                            mismatches = re.findall(r"\b(he|him|his|himself)\b", s_clean, re.IGNORECASE)
                            if mismatches:
                                issues.append(
                                    f"Potential pronoun mismatch for female character '{ch.name}': "
                                    f"found male pronouns {mismatches} in: \"{s_clean[:80]}...\""
                                )
                    elif ch.gender == "male":
                        has_other_female = any(
                            o.gender == "female" and re.search(rf"\b{re.escape(o.name)}\b", s_clean, re.IGNORECASE)
                            for o in self.characters.values()
                        )
                        if not has_other_female:
                            mismatches = re.findall(r"\b(she|her|hers|herself)\b", s_clean, re.IGNORECASE)
                            if mismatches:
                                issues.append(
                                    f"Potential pronoun mismatch for male character '{ch.name}': "
                                    f"found female pronouns {mismatches} in: \"{s_clean[:80]}...\""
                                )
        return issues

    def save_to_file(self, path: str):
        data = [ch.to_dict() for ch in self.characters.values()]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    @classmethod
    def load_from_file(cls, path: str) -> "CharacterRegistry":
        if not os.path.exists(path):
            return cls()
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        profiles = [CharacterProfile.from_dict(d) for d in data]
        return cls(profiles)


# ==============================================================================
# 3. OUTLINE PARSER (PRECISE CHAPTER & ARC BEAT SLICING)
# ==============================================================================

class OutlineParser:
    """
    Parses a master outline into distinct Arcs and Chapters so every chapter
    gets its precise target beat rather than a truncated 4,000-character block.
    """

    def __init__(self, outline_text: str):
        self.outline_text = outline_text
        self.chapters: Dict[int, str] = {}
        self.arcs: List[Tuple[str, str]] = []
        self._parse()

    def _parse(self):
        # Look for chapter patterns like: Chapter 1:, Chapter 01:, **Chapter 1**, Ch. 1:
        pattern = re.compile(
            r"(?:^|\n)(?:###?\s*)?(?:Chapter|Ch\.?)\s*(\d+)[:\s\-–—]+([^\n]+(?:\n(?!(?:###?\s*)?(?:Chapter|Ch\.?)\s*\d+)[\s\S]*?)*)",
            re.IGNORECASE
        )
        matches = list(pattern.finditer(self.outline_text))
        for match in matches:
            ch_num = int(match.group(1))
            ch_content = match.group(0).strip()
            self.chapters[ch_num] = ch_content

        # Look for Arc definitions
        arc_pattern = re.compile(
            r"(?:^|\n)(?:###?\s*)?(Arc\s*\d+[^:\n]*[:\s\-–—]+[^\n]+)",
            re.IGNORECASE
        )
        for arc_match in arc_pattern.finditer(self.outline_text):
            self.arcs.append((arc_match.group(1).strip(), arc_match.group(0).strip()))

    def get_slice_for_chapter(self, ch_num: int, total_chapters: int) -> str:
        """
        Returns the specific outline context relevant to chapter `ch_num`.
        """
        context_parts = []

        # Target chapter outline
        if ch_num in self.chapters:
            context_parts.append(f"TARGET CHAPTER BEAT (MUST BE COVERED):\n{self.chapters[ch_num]}")
        else:
            # Fallback proportional slice if explicit chapter markers weren't parsed
            total_len = len(self.outline_text)
            start_ratio = max(0.0, (ch_num - 1) / total_chapters - 0.05)
            end_ratio = min(1.0, ch_num / total_chapters + 0.10)
            start_idx = int(start_ratio * total_len)
            end_idx = int(end_ratio * total_len)
            snippet = self.outline_text[start_idx:end_idx].strip()
            context_parts.append(f"RELEVANT OUTLINE SECTION FOR CHAPTER {ch_num}:\n{snippet}")

        # Next chapter preview to guide transition
        next_ch = ch_num + 1
        if next_ch in self.chapters and next_ch <= total_chapters:
            next_snippet = self.chapters[next_ch].split("\n")[0]
            context_parts.append(f"UPCOMING NEXT CHAPTER BEAT (BUILD TOWARDS THIS):\n{next_snippet}")

        return "\n\n".join(context_parts)


# ==============================================================================
# 4. ANTI-AI PROSE LINTER & SANITIZER
# ==============================================================================

class ProseLinter:
    """
    Scans generated prose for AI clichés, repetitive dead-horse themes,
    and pronoun inconsistencies.
    """

    @staticmethod
    def detect_cliches(text: str) -> List[Tuple[str, str]]:
        found = []
        for pat in BANNED_AI_PATTERNS:
            matches = re.finditer(pat, text, re.IGNORECASE)
            for m in matches:
                found.append((m.group(0), pat))
        return found

    @staticmethod
    def auto_sanitize_cliches(text: str) -> str:
        cleaned = text
        for cliche, replacement in CLICHE_REPLACEMENTS.items():
            pattern = re.compile(rf"\b{re.escape(cliche)}\b", re.IGNORECASE)
            cleaned = pattern.sub(replacement, cleaned)
        return cleaned

    @staticmethod
    def check_repetitive_phrases(text: str, max_repeats: int = 2) -> List[str]:
        """
        Flags key thematic phrases that are repeated too frequently in one chapter.
        """
        warnings = []
        # Extract 4-to-6 word phrases
        words = re.findall(r"\b[A-Za-z'-]+\b", text.lower())
        if len(words) < 50:
            return warnings

        phrase_counts: Dict[str, int] = {}
        for n in [4, 5]:
            for i in range(len(words) - n + 1):
                phrase = " ".join(words[i : i + n])
                # Skip trivial grammatical sequences
                if phrase.startswith(("of the", "in the", "to the", "at the", "and the", "on the")):
                    continue
                phrase_counts[phrase] = phrase_counts.get(phrase, 0) + 1

        for phrase, count in phrase_counts.items():
            if count > max_repeats and len(phrase) > 20:
                warnings.append(f"Repetitive phrase detected ({count}x): \"{phrase}\"")

        return warnings[:5]

    @staticmethod
    def detect_negative_triads(text: str) -> List[str]:
        """
        Detects repetitive 'He didn't X. He didn't Y.' patterns.
        """
        issues = []
        pattern = re.compile(
            r"((?:(?:He|She|They|[A-Z][a-z]+) (?:didn't|did not) [^.!?\n]+[.!?]\s*){2,})",
            re.IGNORECASE
        )
        for m in pattern.finditer(text):
            issues.append(f"Negative triad pattern: \"{m.group(0).strip()[:70]}...\"")
        return issues

    @staticmethod
    def check_paragraph_rhythm(text: str) -> List[str]:
        """
        Checks for excessive isolated single-sentence paragraphs.
        """
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip() and not p.startswith("#")]
        single_sentence_count = 0
        for p in paragraphs:
            sents = [s for s in re.split(r"[.!?]+", p) if s.strip()]
            if len(sents) == 1:
                single_sentence_count += 1
        if single_sentence_count > 4 and single_sentence_count / max(1, len(paragraphs)) > 0.4:
            return [f"Choppy paragraph rhythm: {single_sentence_count}/{len(paragraphs)} paragraphs are isolated single sentences"]
        return []


# ==============================================================================
# 5. CORE NOVEL GENERATOR (HUMAN FICTION ENGINE)
# ==============================================================================

class NovelGenerator:
    """
    Automated multi-chapter novel generator engineered for human-grade prose:
    - High information velocity (kills dead horse repetition)
    - Subtextual, asymmetrical dialogue
    - Strict character gender/pronoun integrity
    - Section-aware outline slicing
    - Active anti-cliché linting and quality control
    """

    BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "gemini-3.5-flash-lite",
        output_dir: str = "generated_novels",
        character_registry: Optional[CharacterRegistry] = None
    ):
        resolved_key = api_key
        if not resolved_key and os.path.exists("api_key.txt"):
            try:
                with open("api_key.txt", "r", encoding="utf-8") as f:
                    resolved_key = f.read().strip()
            except Exception:
                pass
        if not resolved_key:
            # Check parent directory as well
            parent_key = os.path.join(os.path.dirname(__file__), "api_key.txt")
            if os.path.exists(parent_key):
                try:
                    with open(parent_key, "r", encoding="utf-8") as f:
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
        self.character_registry = character_registry or CharacterRegistry()
        os.makedirs(self.output_dir, exist_ok=True)

    FALLBACK_MODELS = [
        "gemini-3.5-flash-lite",
        "gemini-3.1-flash-lite",
        "gemini-3.5-flash",
        "gemini-flash-lite-latest",
    ]

    def _call_gemini(
        self,
        prompt: str,
        max_tokens: int = 8192,
        temperature: float = 0.85,
        retries: int = 5
    ) -> str:
        """
        Sends request directly via Gemini REST API with retry handling,
        exponential backoff, and automatic model fallback on quota exhaustion.
        """
        models_to_try = [self.model] + [m for m in self.FALLBACK_MODELS if m != self.model]

        for current_model in models_to_try:
            url = f"{self.BASE_URL}/{current_model}:generateContent?key={self.api_key}"
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {
                    "temperature": temperature,
                    "maxOutputTokens": max_tokens,
                }
            }

            for attempt in range(1, retries + 1):
                try:
                    resp = requests.post(url, json=payload, timeout=90)
                    if resp.status_code == 200:
                        self.model = current_model  # Stick to working model
                        data = resp.json()
                        candidates = data.get("candidates", [])
                        if candidates:
                            parts = candidates[0].get("content", {}).get("parts", [])
                            if parts:
                                return parts[0].get("text", "")
                        return ""
                    elif resp.status_code == 429:
                        err_text = resp.text
                        if "RESOURCE_EXHAUSTED" in err_text or "free_tier_requests" in err_text:
                            print(f"\n[!] Model {current_model} quota reached. Switching to next model in pool...")
                            break  # Break attempt loop to try next model in models_to_try
                        time.sleep(8.0 * attempt)
                        continue
                    else:
                        time.sleep(3.0 * attempt)
                except Exception as e:
                    time.sleep(3.0 * attempt)

        raise RuntimeError(f"All Gemini models in fallback pool failed for prompt.")

    # --------------------------------------------------------------------------
    # Step 1: Master Outline Architecture
    # --------------------------------------------------------------------------
    def generate_master_outline(
        self,
        title: str,
        fandom: str,
        premise: str,
        total_chapters: int,
        story_bible: str
    ) -> str:
        print(f"\n[+] --- Step 1: Architecting Non-Repetitive Master Plan for '{title}' ({total_chapters} Chapters) ---")

        char_prompt = self.character_registry.format_for_prompt()

        prompt = f"""
You are an award-winning human novelist and narrative architect.
Design a cohesive, multi-arc master outline for the following book:

Title: {title}
Fandom / Universe: {fandom}
Core Premise: {premise}
Total Chapters: {total_chapters}

Story Bible & Canon Rules:
{story_bible}

Character & Gender Registry:
{char_prompt}

### MASTER ARCHITECTURE RULES:
1. NON-REPETITIVE PLOT PROGRESSION (KILL THE DEAD HORSE):
   - Every single arc and chapter must introduce a concrete change in circumstance, an irreversible choice, a newly discovered truth, or a shift in leverage.
   - Do NOT recycle the same argument, suspicion, emotional realization, or obstacle across multiple arcs.
   - Plant mysteries and clues early; pay them off with surprising yet logical consequences.
2. FIVE-ARC ESCALATION:
   - Divide the book into 5 distinct dramatic arcs that scale the stakes from personal/local to systemic/high-stakes.
3. CHAPTER-BY-CHAPTER SPECIFICATION:
   - For every single chapter from Chapter 1 to Chapter {total_chapters}, provide:
     - Chapter number and evocative working title
     - The concrete event / scene (where it takes place, who is present)
     - The specific conflict or revelation (what changes by the end of the chapter)
     - The ending hook that compels reading the next chapter
4. STRICT CHARACTER GENDER & VOICE ADHERENCE:
   - Keep all named characters true to their assigned genders, pronouns, and canon roles.
"""
        outline = self._call_gemini(prompt, max_tokens=8192, temperature=0.75)
        print("[✓] Master architecture generated successfully!")
        return outline

    # --------------------------------------------------------------------------
    # Step 2: Book Synopsis & Lore Archive
    # --------------------------------------------------------------------------
    def generate_book_synopsis(
        self,
        title: str,
        fandom: str,
        premise: str,
        master_outline: str,
        story_bible: str
    ) -> str:
        print("\n[+] --- Generating Comprehensive Book Synopsis & Lore Archive ---")
        char_prompt = self.character_registry.format_for_prompt()

        prompt = f"""
You are a senior literary editor. Write an engaging, multi-section book synopsis and lore bible
for the following work:

Title: {title}
Fandom / Universe: {fandom}
Premise: {premise}
Story Bible:
{story_bible}

Characters & Genders:
{char_prompt}

Master Outline Reference:
{master_outline[:6000]}

Include:
1. Hook & Core Theme (without moralizing)
2. Character Profiles with strict genders, canon roles, and relationship dynamics
3. The World & Rules of Magic/Technology/Society
4. The 5-Arc Story Summary (covering the complete narrative from inciting incident to resolution)
"""
        synopsis = self._call_gemini(prompt, max_tokens=8192, temperature=0.7)
        print("[✓] Book synopsis created successfully!")
        return synopsis

    # --------------------------------------------------------------------------
    # Step 3: Human-Grade Chapter Prose Generation
    # --------------------------------------------------------------------------
    def generate_chapter(
        self,
        title: str,
        fandom: str,
        premise: str,
        chapter_outline_slice: str,
        chapter_num: int,
        total_chapters: int,
        recent_context: str,
        target_words: int = 1200,
        story_bible: Optional[str] = None
    ) -> str:
        char_prompt = self.character_registry.format_for_prompt()

        prompt = f"""
You are a master fiction author writing Chapter {chapter_num} of {total_chapters} for:
Title: {title}
Fandom / Universe: {fandom}

STORY BIBLE & RULES:
{story_bible or 'Maintain established lore and continuity.'}

{char_prompt}

CURRENT CHAPTER OUTLINE DIRECTIVE:
{chapter_outline_slice}

RECENT CHAPTER CONTINUITY (What just happened physically):
{recent_context}

TARGET WORD COUNT: At least {target_words} words of complete, immersive prose.

================================================================================
CRITICAL CRAFT DIRECTIVES — WRITE LIKE A HUMAN AUTHOR (ZERO AI TROPES):
================================================================================

1. THE "HUMANIZE & DE-AI" RULES:
   - ELIMINATE NEGATIVE TRIADS: Strictly ban and remove all "He didn't X. He didn't Y." sentence patterns. State directly what characters actually do.
   - FIX PARAGRAPH RHYTHM: Combine choppy single-sentence paragraphs into fuller, natural narrative paragraphs (3–6 sentences). Save isolated one-line paragraphs for at most 1–2 dramatic key moments in the entire chapter.
   - FIX CONTINUITY & REPETITION: Remove duplicate descriptions (never repeat phrases like "his knuckles were" or describe injuries twice in adjacent lines). Ensure timeline transitions flow seamlessly through narrative prose rather than artificial bold headers like '**Ten Years Later.**'.
   - BAN STOCK CLICHÉS & SENSORY TELLS:
     * Absolute ban on: "copper-smelling blood", "scent of ozone", "unseen atmospheric pressure", "primal terror", "a testament to", "stark reminder", "shivers ran down", "unspoken agreement", "little did they know", "in that moment", "palpable tension", "silence was deafening", "air was thick with", "like a moth to a flame", "dance of shadows", "only time would tell", "as if on cue", "truth be told", "at the end of the day", "couldn't help but", "felt a wave of".
     * Replace with grounded, specific physical details: the sting of brine, the thud of oak, bruised cartilage, salt crusting on skin.
   - GROUND THE PROSE: Write with natural human pacing and vivid action rather than melodramatic "movie trailer" voiceover narration. NO broad philosophical conclusions at the end of the chapter. End on concrete actions, sudden interruptions, physical discoveries, or immediate choices.

2. THE "IN-CHARACTER VOICE" RULES (AUTHENTIC EIICHIRO ODA'S ONE PIECE):
   - MONKEY D. LUFFY:
     * At age 7: Blunt, emotional, stubborn, and childishly simple. He rejects the fruit not to deliver a polished philosophical lecture about "shortcuts," but because he saw the ocean take Shanks' arm, hated watching someone he loved get hurt by the water, and furiously refuses to ever be helpless in the sea again.
     * At age 17: Carefree, slightly goofy, blunt, and matter-of-fact about his strength. He laughs easily ("Shishishi!"), speaks simply, and doesn't monologue about theories.
   - RED-HAIRED SHANKS: Understated, warm, dry humor, genuinely surprised when Luffy slams the chest shut.
   - VICE ADMIRAL GARP: Rough, comedic, stubborn, bellowing with tough-love laughter. He forces Luffy to punch unarmored warship hulls because that's how real brawlers build bones—not by dropping endgame wiki terminology.
   - PACING & CHOREOGRAPHY: Show action with sharp, punchy choreography that lets the physical impact speak for itself, without explaining anime power systems like an encyclopedia.

3. THE "GROUNDED POWER-SCALING" RULES:
   - EARNED PROGRESSION: At the start of the journey (Foosha Village / East Blue), Luffy has terrifying raw physical strength, dense bone density from punching warship hulls, and an instinctive, unconscious burst of Conqueror's Haki that freezes/stuns the Lord of the Coast before a crushing physical punch knocks it cold across the water.
   - DO NOT have 17-year-old Luffy effortlessly split the ocean down to the dry seabed in Chapter 1. Leave plenty of headroom to awaken conscious Ryuo emission and advanced conqueror's infusion during his life-and-death clashes across the Grand Line and New World.
   - SHOW, DON'T TELL: Replace wiki buzzwords ("Supreme King's Haki", "Yonko", "advanced Ryuo") with visceral descriptions of impact and reaction.

4. GENDER & PRONOUN INTEGRITY:
   - Every character's gender is fixed. Check pronouns carefully before finishing.
   - Never use 'he/him' for female characters or 'she/her' for male characters.

5. ZERO DEVIL FRUITS FOR THE STRAW HAT CREW:
   - Luffy never ate the rubber fruit and is 100% human muscle and bone. NEVER use "Gomu Gomu" attack names or describe stretching limbs. His attacks are pure physical martial arts and Garp-taught warship punching techniques (*Warship Impact*, *Meteor Strike*, *Iron Knuckle*, *Titan Breaker*).
   - All crew members are natural swimmers who dominate in the water and are immune to Seastone paralysis.

OUTPUT FORMAT:
Begin with:
# Chapter {chapter_num}: [Evocative Chapter Title]

Followed directly by the narrative prose.
"""
        raw_chapter = self._call_gemini(prompt, max_tokens=8192, temperature=0.85)
        return raw_chapter

    # --------------------------------------------------------------------------
    # Step 4: Focused 2-Sentence Plot Summary (Rolling Context)
    # --------------------------------------------------------------------------
    def summarize_chapter(self, chapter_text: str, chapter_num: int) -> str:
        prompt = f"""
Summarize the concrete physical plot events and immediate status of this chapter in exactly 2 clear sentences.
Focus strictly on: Where are the characters physically, what new discovery or decision occurred, and what immediate problem exists.
DO NOT include thematic reflections or emotional analysis.

Chapter Text:
{chapter_text[:3500]}
"""
        summary = self._call_gemini(prompt, max_tokens=256, temperature=0.2)
        return summary.strip()

    # --------------------------------------------------------------------------
    # Step 5: End-to-End Pipeline
    # --------------------------------------------------------------------------
    def run_pipeline(
        self,
        title: str,
        fandom: str,
        premise: str,
        total_chapters: int = 50,
        target_words: int = 1200,
        story_bible: str = "",
        delay_seconds: float = 2.0,
        synopsis_only: bool = False,
        rewrite_existing: bool = False,
        repair_short_chapters: bool = False
    ) -> Dict[str, Any]:
        clean_title = re.sub(r"[^\w\-_]", "_", title.strip())
        novel_folder = os.path.join(self.output_dir, clean_title)
        chapters_folder = os.path.join(novel_folder, "chapters")
        os.makedirs(chapters_folder, exist_ok=True)

        outline_file = os.path.join(novel_folder, "master_outline.txt")
        synopsis_file = os.path.join(novel_folder, "synopsis.md")
        summaries_file = os.path.join(novel_folder, "chapter_summaries.json")
        characters_file = os.path.join(novel_folder, "character_registry.json")
        full_novel_file = os.path.join(novel_folder, f"{clean_title}.txt")

        # Save or load character registry
        if os.path.exists(characters_file):
            self.character_registry = CharacterRegistry.load_from_file(characters_file)
            print(f"[+] Loaded {len(self.character_registry.characters)} registered characters from {characters_file}")
        elif self.character_registry.characters:
            self.character_registry.save_to_file(characters_file)
            print(f"[+] Saved {len(self.character_registry.characters)} characters to {characters_file}")

        # 1. Master Outline
        if os.path.exists(outline_file):
            print(f"[+] Loading existing master outline from: {outline_file}")
            with open(outline_file, "r", encoding="utf-8") as f:
                master_outline = f.read()
        else:
            master_outline = self.generate_master_outline(
                title=title,
                fandom=fandom,
                premise=premise,
                total_chapters=total_chapters,
                story_bible=story_bible
            )
            with open(outline_file, "w", encoding="utf-8") as f:
                f.write(master_outline)

        # Parse outline into section-aware slices
        outline_parser = OutlineParser(master_outline)

        # 2. Synopsis
        if not os.path.exists(synopsis_file):
            synopsis_text = self.generate_book_synopsis(
                title=title,
                fandom=fandom,
                premise=premise,
                master_outline=master_outline,
                story_bible=story_bible
            )
            with open(synopsis_file, "w", encoding="utf-8") as f:
                f.write(synopsis_text)
        else:
            with open(synopsis_file, "r", encoding="utf-8") as f:
                synopsis_text = f.read()

        if synopsis_only:
            print(f"\n[✓] Architecture and Synopsis ready in: {novel_folder}")
            return {
                "novel_folder": novel_folder,
                "master_outline": master_outline,
                "synopsis": synopsis_text
            }

        # 3. Chapter Summaries for rolling context
        chapter_summaries = []
        if os.path.exists(summaries_file):
            try:
                with open(summaries_file, "r", encoding="utf-8") as f:
                    chapter_summaries = json.load(f)
            except Exception:
                pass

        print(f"\n[+] --- Step 3: Commencing Human-Style Prose Generation (1 to {total_chapters}) ---")

        for ch_num in range(1, total_chapters + 1):
            ch_filename = os.path.join(chapters_folder, f"chapter_{ch_num:03d}.txt")

            # Check if chapter already exists and meets standards
            if os.path.exists(ch_filename) and os.path.getsize(ch_filename) > 200 and not rewrite_existing:
                with open(ch_filename, "r", encoding="utf-8") as f:
                    existing_text = f.read()
                word_count = len(existing_text.split())
                if not repair_short_chapters or word_count >= target_words:
                    print(f"    -> Chapter {ch_num}/{total_chapters} already generated ({word_count} words). Skipping.")
                    if len(chapter_summaries) < ch_num:
                        summary = self.summarize_chapter(existing_text, ch_num)
                        chapter_summaries.append(f"Chapter {ch_num}: {summary}")
                        with open(summaries_file, "w", encoding="utf-8") as f:
                            json.dump(chapter_summaries, f, ensure_ascii=False, indent=2)
                    continue

            print(f"\n[>] Writing Chapter {ch_num}/{total_chapters}...", end="", flush=True)

            # Rolling context: only the last 2 chapters to avoid recap bloat
            recent_recap = ""
            if chapter_summaries:
                recent_recap = "\n".join(chapter_summaries[-2:])
            else:
                recent_recap = "Opening chapter. Establish the immediate scene, characters, and inciting complication."

            # Exact outline slice for this chapter
            outline_slice = outline_parser.get_slice_for_chapter(ch_num, total_chapters)

            # Generate chapter prose with resilient retry handling
            chapter_text = None
            for gen_attempt in range(1, 6):
                try:
                    chapter_text = self.generate_chapter(
                        title=title,
                        fandom=fandom,
                        premise=premise,
                        chapter_outline_slice=outline_slice,
                        chapter_num=ch_num,
                        total_chapters=total_chapters,
                        recent_context=recent_recap,
                        target_words=target_words,
                        story_bible=story_bible
                    )
                    if chapter_text and len(chapter_text.strip()) > 200:
                        break
                except Exception as ex:
                    print(f" [Warning: attempt {gen_attempt} failed: {ex}. Waiting 15s...]", end="", flush=True)
                    time.sleep(15.0)

            if not chapter_text or len(chapter_text.strip()) <= 200:
                print(f" [Error: Skipping chapter {ch_num} due to persistent failures.]")
                continue

            # Linting and quality check
            chapter_text = ProseLinter.auto_sanitize_cliches(chapter_text)
            cliches_found = ProseLinter.detect_cliches(chapter_text)
            pronoun_issues = self.character_registry.lint_pronouns(chapter_text)
            repetitive = ProseLinter.check_repetitive_phrases(chapter_text)
            negative_triads = ProseLinter.detect_negative_triads(chapter_text)
            rhythm_issues = ProseLinter.check_paragraph_rhythm(chapter_text)

            word_count = len(chapter_text.split())

            # Retry if significantly below word count
            if word_count < int(target_words * 0.85):
                print(f" (Expanding {word_count}w -> {target_words}w)...", end="", flush=True)
                expansion_prompt = (
                    f"Write the complete, unabridged narrative prose for Chapter {ch_num}.\n"
                    f"Your current draft is only {word_count} words, but we require a full chapter of at least {target_words} words.\n"
                    f"Expand the scene with immersive sensory environment, punchy choreography, and sharp character dialogue.\n"
                    f"Do NOT provide commentary, bullet points, or advice. Return ONLY the complete story prose beginning with '# Chapter {ch_num}:'.\n\n"
                    f"Outline requirement:\n{outline_slice}\n\nDraft so far:\n{chapter_text}"
                )
                try:
                    expanded_text = self._call_gemini(expansion_prompt, max_tokens=8192, temperature=0.85)
                    expanded_text = ProseLinter.auto_sanitize_cliches(expanded_text)
                    exp_words = len(expanded_text.split())
                    if exp_words > word_count:
                        chapter_text = expanded_text
                        word_count = exp_words
                except Exception as expand_err:
                    print(f" [Expansion call skipped: {expand_err}]", end="", flush=True)

            # Save individual chapter
            with open(ch_filename, "w", encoding="utf-8") as f:
                f.write(chapter_text)

            # Report quality notes
            status_notes = []
            if cliches_found:
                status_notes.append(f"{len(cliches_found)} cliches flagged")
            if pronoun_issues:
                status_notes.append(f"{len(pronoun_issues)} pronoun checks flagged")
            if repetitive:
                status_notes.append(f"{len(repetitive)} repetitive phrases flagged")
            if negative_triads:
                status_notes.append(f"{len(negative_triads)} negative triads flagged")
            if rhythm_issues:
                status_notes.append(f"{len(rhythm_issues)} paragraph rhythm issues flagged")

            note_str = f" [{', '.join(status_notes)}]" if status_notes else ""
            print(f" Saved! (~{word_count} words){note_str}.")

            # Update rolling summary
            summary = self.summarize_chapter(chapter_text, ch_num)
            summary_entry = f"Chapter {ch_num}: {summary}"
            if len(chapter_summaries) >= ch_num:
                chapter_summaries[ch_num - 1] = summary_entry
            else:
                chapter_summaries.append(summary_entry)

            with open(summaries_file, "w", encoding="utf-8") as f:
                json.dump(chapter_summaries, f, ensure_ascii=False, indent=2)

            # Incrementally assemble full novel file
            with open(full_novel_file, "w", encoding="utf-8") as fnf:
                for c_idx in range(1, total_chapters + 1):
                    cf_path = os.path.join(chapters_folder, f"chapter_{c_idx:03d}.txt")
                    if os.path.isfile(cf_path):
                        with open(cf_path, "r", encoding="utf-8") as cf_in:
                            c_body = cf_in.read()
                        if c_idx > 1:
                            fnf.write(f"\n\n{'=' * 60}\n\n")
                        fnf.write(c_body)

            time.sleep(delay_seconds)

        # Assemble full compiled novel
        with open(full_novel_file, "w", encoding="utf-8") as f:
            for ch_num in range(1, total_chapters + 1):
                ch_filename = os.path.join(chapters_folder, f"chapter_{ch_num:03d}.txt")
                if os.path.isfile(ch_filename):
                    with open(ch_filename, "r", encoding="utf-8") as ch_f:
                        content = ch_f.read()
                    if ch_num > 1:
                        f.write(f"\n\n{'=' * 60}\n\n")
                    f.write(content)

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


# ==============================================================================
# 6. COMMAND-LINE INTERFACE
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(description="Human-Grade Multi-Chapter Novel Generator")
    parser.add_argument("--title", required=True, help="Novel project title")
    parser.add_argument("--fandom", default="Original Fiction", help="Fandom or universe name")
    parser.add_argument("--premise", required=True, help="Core premise and plot conflict")
    parser.add_argument("--chapters", type=int, default=20, help="Total number of chapters")
    parser.add_argument("--words", type=int, default=1200, help="Target minimum words per chapter")
    parser.add_argument("--model", default="gemini-3.5-flash-lite", help="Gemini model name (e.g., gemini-3.5-flash-lite, gemini-3.5-flash)")
    parser.add_argument("--api-key", default=None, help="Gemini API key")
    parser.add_argument("--output-dir", default="generated_novels", help="Directory for novel project output")
    parser.add_argument("--story-bible", default="", help="Detailed story bible, magic/world rules, or canon notes")
    parser.add_argument("--character-file", default=None, help="Path to character registry JSON file")
    parser.add_argument("--synopsis-only", action="store_true", help="Generate master outline and synopsis only")
    parser.add_argument("--rewrite-existing", action="store_true", help="Regenerate existing chapter files instead of skipping them")
    parser.add_argument("--repair-short-chapters", action="store_true", help="Regenerate existing chapters below target word count")

    args = parser.parse_args()

    character_reg = CharacterRegistry()
    if args.character_file and os.path.exists(args.character_file):
        character_reg = CharacterRegistry.load_from_file(args.character_file)

    story_bible_text = args.story_bible
    if story_bible_text and os.path.isfile(story_bible_text):
        with open(story_bible_text, "r", encoding="utf-8") as f:
            story_bible_text = f.read()

    try:
        generator = NovelGenerator(
            api_key=args.api_key,
            model=args.model,
            output_dir=args.output_dir,
            character_registry=character_reg
        )
        generator.run_pipeline(
            title=args.title,
            fandom=args.fandom,
            premise=args.premise,
            total_chapters=args.chapters,
            target_words=args.words,
            story_bible=story_bible_text,
            synopsis_only=args.synopsis_only,
            rewrite_existing=args.rewrite_existing,
            repair_short_chapters=args.repair_short_chapters,
        )
    except Exception as e:
        print(f"\n[!] Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
