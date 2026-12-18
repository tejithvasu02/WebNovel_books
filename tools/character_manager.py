import os
import sys
import json
import argparse
from typing import List, Dict, Any

# Ensure standard UTF-8 console output on Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass


def create_character(
    name: str,
    gender: str,
    pronouns: List[str],
    role: str,
    voice_notes: str = "",
    canon_traits: str = "",
    current_state: str = "",
    relationship_stage: str = ""
) -> Dict[str, Any]:
    gender_norm = gender.strip().lower()
    if not pronouns:
        if gender_norm == "male":
            pronouns = ["he", "him", "his", "himself"]
        elif gender_norm == "female":
            pronouns = ["she", "her", "hers", "herself"]
        else:
            pronouns = ["they", "them", "theirs", "themselves"]

    return {
        "name": name.strip(),
        "gender": gender_norm,
        "pronouns": pronouns,
        "role": role.strip(),
        "voice_notes": voice_notes.strip() or "Distinct, natural spoken human dialogue",
        "canon_traits": canon_traits.strip(),
        "current_state": current_state.strip(),
        "relationship_stage": relationship_stage.strip(),
    }


def save_registry(characters: List[Dict[str, Any]], filepath: str):
    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(characters, f, ensure_ascii=False, indent=2)
    print(f"[✓] Saved {len(characters)} characters to: {filepath}")


def load_registry(filepath: str) -> List[Dict[str, Any]]:
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(description="Character & Gender Registry Manager")
    parser.add_argument("--file", default="characters.json", help="Path to character registry JSON")
    parser.add_argument("--add", action="store_true", help="Add a new character")
    parser.add_argument("--name", help="Character full name")
    parser.add_argument("--gender", choices=["male", "female", "non-binary"], help="Character gender")
    parser.add_argument("--pronouns", nargs="+", help="Explicit pronouns (e.g. he him his)")
    parser.add_argument("--role", default="Main Cast", help="Character story role")
    parser.add_argument("--voice", default="", help="Voice habits, cadence, vocabulary quirks")
    parser.add_argument("--traits", default="", help="Canon traits, physical appearance, abilities")
    parser.add_argument("--state", default="", help="Current arc state (level, gear, injuries, location)")
    parser.add_argument("--relationship", default="", help="Current relationship/rivalry stage with protagonist")
    parser.add_argument("--list", action="store_true", help="List all characters in registry")

    args = parser.parse_args()

    characters = load_registry(args.file)

    if args.add:
        if not args.name or not args.gender:
            print("[!] Error: --name and --gender are required to add a character.")
            sys.exit(1)
        new_char = create_character(
            name=args.name,
            gender=args.gender,
            pronouns=args.pronouns or [],
            role=args.role,
            voice_notes=args.voice,
            canon_traits=args.traits,
            current_state=args.state,
            relationship_stage=args.relationship,
        )
        # Check if already exists; if so, update
        updated = False
        for i, c in enumerate(characters):
            if c["name"].lower() == args.name.lower():
                characters[i] = new_char
                updated = True
                break
        if not updated:
            characters.append(new_char)

        save_registry(characters, args.file)

    elif args.list:
        print(f"\nCharacters in '{args.file}' ({len(characters)} total):")
        print("-" * 75)
        for c in characters:
            pronouns = "/".join(c.get("pronouns", []))
            print(f"- {c['name']} [{c['gender'].upper()} | {pronouns}] ({c['role']})")
            if c.get("voice_notes"):
                print(f"  Voice: {c['voice_notes']}")
            if c.get("canon_traits"):
                print(f"  Lore:  {c['canon_traits']}")
            if c.get("current_state"):
                print(f"  State: {c['current_state']}")
            if c.get("relationship_stage"):
                print(f"  Rel:   {c['relationship_stage']}")
        print("-" * 75)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

