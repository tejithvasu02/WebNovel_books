# master_audit_and_compile.py
import os
import sys
import re
import argparse
from collections import Counter

# Ensure standard UTF-8 console output on Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS_DIR)

try:
    from novel_generator import BANNED_AI_PATTERNS
except ImportError:
    BANNED_AI_PATTERNS = [
        r"\ba testament to\b",
        r"\bthe silence was deafening\b",
        r"\bonly time would tell\b",
        r"\bsmirked\b",
        r"\bdarkly\b",
        r"\bvisceral\b",
        r"\bpredatory\b",
    ]

ENDING_REFLECTION_TELLS = [
    r"\bonly time would tell\b",
    r"\bthe real (?:test|battle|journey) had only just begun\b",
    r"\bnothing would ever be the same\b",
    r"\bthings were about to change\b",
]


def check_repetitive_starters(content: str, threshold: int = 5) -> list:
    """Flag consecutive or overly frequent identical sentence starters (LitHarness tell)."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", content) if s.strip()]
    starters = [s.split()[0].lower().strip("\"'“‘") for s in sentences if s.split()]
    counts = Counter(starters)
    return [(word, count) for word, count in counts.items() if count >= threshold and len(word) > 2]


def main():
    parser = argparse.ArgumentParser(description="Universal Novel Audit & Master Compiler")
    parser.add_argument("--dir", required=True, help="Path to the novel project directory")
    parser.add_argument("--chapters-dir", default="chapters", help="Subdirectory containing chapters (default: chapters)")
    parser.add_argument("--chapters", type=int, required=True, help="Total expected chapter count")
    parser.add_argument("--min-words", type=int, default=1200, help="Strict minimum words per chapter (default: 1200)")
    parser.add_argument("--ext", default="txt", help="Chapter file extension without dot (default: txt)")
    parser.add_argument("--title", default="Compiled Novel", help="Novel title for the compiled header")
    parser.add_argument("--output", default="", help="Optional output filename inside --dir")
    args = parser.parse_args()

    base_dir = os.path.abspath(args.dir)
    chapters_dir = os.path.join(base_dir, args.chapters_dir)
    output_file = args.output or os.path.join(base_dir, f"{re.sub(r'[^A-Za-z0-9_]+', '_', args.title)}_Full_Novel.txt")

    print("=" * 70)
    print(f"MASTER AUDIT: {args.title} ({args.chapters} CHAPTERS | MIN {args.min_words} WORDS)")
    print("=" * 70)

    missing = []
    under_min = []
    banned_found = []
    ending_tells = []
    starter_warnings = []
    total_words = 0

    for i in range(1, args.chapters + 1):
        filename = f"chapter_{i:03d}.{args.ext}"
        filepath = os.path.join(chapters_dir, filename)

        if not os.path.exists(filepath):
            missing.append(filename)
            continue

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        words = len(content.split())
        total_words += words

        if words < args.min_words:
            under_min.append((i, words))

        for pattern in BANNED_AI_PATTERNS:
            if re.search(pattern, content, re.I):
                banned_found.append((i, pattern))

        tail = content[-400:] if len(content) > 400 else content
        for tell in ENDING_REFLECTION_TELLS:
            if re.search(tell, tail, re.I):
                ending_tells.append((i, tell))

        rep = check_repetitive_starters(content)
        if rep:
            starter_warnings.append((i, rep))

    print(f"Total Chapters Checked: {args.chapters}")
    print(f"Missing Chapters: {len(missing)}")
    if missing:
        print(f"  Missing files: {missing[:10]}")

    print(f"Chapters Under {args.min_words} Words: {len(under_min)}")
    if under_min:
        print(f"  Under minimum: {under_min[:10]}")

    print(f"Banned AI Patterns Found: {len(banned_found)}")
    if banned_found:
        print(f"  Matches: {banned_found[:10]}")

    print(f"Chapter-Ending Reflection Tells: {len(ending_tells)}")
    if ending_tells:
        print(f"  Ending tells: {ending_tells[:10]}")

    print(f"Repetitive Sentence-Starter Warnings: {len(starter_warnings)}")
    if starter_warnings:
        print(f"  Sample warnings: {starter_warnings[:5]}")

    avg_words = total_words / args.chapters if args.chapters > 0 else 0
    print(f"Total Manuscript Word Count: {total_words:,} words")
    print(f"Average Words Per Chapter: {avg_words:.1f} words")
    print("=" * 70)

    if not missing and not under_min and not banned_found:
        print("ALL CHAPTERS PASS STRICT WORD COUNT & PROSE REQUIREMENTS!")
        print(f"Compiling into master file: {output_file} ...")

        with open(output_file, "w", encoding="utf-8") as out:
            out.write("=" * 80 + "\n")
            out.write(f"{args.title.upper()}\n")
            out.write(f"Total Words: {total_words:,} words across {args.chapters} chapters\n")
            out.write("=" * 80 + "\n\n")

            for i in range(1, args.chapters + 1):
                filepath = os.path.join(chapters_dir, f"chapter_{i:03d}.{args.ext}")
                with open(filepath, "r", encoding="utf-8") as ch_f:
                    ch_content = ch_f.read()
                out.write(ch_content.strip() + "\n\n")
                out.write("-" * 80 + "\n\n")

        print(f"SUCCESS: Master compilation written to {output_file} ({os.path.getsize(output_file):,} bytes)")
    else:
        print("AUDIT FAILED! Resolve issues before compilation.")


if __name__ == "__main__":
    main()
