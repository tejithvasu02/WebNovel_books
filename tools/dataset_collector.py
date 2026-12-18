import os
import sys
import json
import argparse
from typing import Optional, List, Dict, Any
from tqdm import tqdm

# Ensure UTF-8 console output
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass


class FanfictionDatasetCollector:
    """
    Downloads, streams, filters, and formats bulk fanfiction and webnovel datasets
    from Hugging Face archives into clean local training/context files.
    """

    AVAILABLE_DATASETS = {
        "webnovels": "Smiling/webnovels-en",
        "fanfiction": "roborovski/fanfiction_dataset",
        "hp_fanfic": "roborovski/hp_fanfiction_dataset",
    }

    def __init__(self, output_dir: str = "dataset_fanfiction"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def download_and_filter(
        self,
        dataset_name: str = "webnovels",
        target_count: int = 100,
        min_words: int = 500,
        fandom_filter: Optional[str] = None,
        save_individual: bool = True
    ) -> Dict[str, Any]:
        """
        Streams fanfictions/webnovels from Hugging Face with quality and fandom filtering.
        """
        from datasets import load_dataset

        repo_id = self.AVAILABLE_DATASETS.get(dataset_name, dataset_name)
        print(f"\n[+] Connecting to Hugging Face dataset: '{repo_id}'...")
        print(f"[+] Target count: {target_count} books/stories | Min words: {min_words}")
        if fandom_filter:
            print(f"[+] Fandom / Keyword filter: '{fandom_filter}'")

        try:
            # Stream dataset so we don't need to download tens of gigabytes at once
            ds = load_dataset(repo_id, split="train", streaming=True)
        except Exception as e:
            print(f"[!] Failed to stream '{repo_id}': {e}")
            print("[+] Trying non-streaming fallback...")
            ds = load_dataset(repo_id, split="train")

        stories_dir = os.path.join(self.output_dir, "stories")
        os.makedirs(stories_dir, exist_ok=True)
        jsonl_path = os.path.join(self.output_dir, "corpus.jsonl")

        collected = 0
        total_words = 0
        pbar = tqdm(total=target_count, desc="Collecting stories")

        with open(jsonl_path, "a", encoding="utf-8") as jsonl_file:
            for item in ds:
                # Extract text content
                text = ""
                title = item.get("title") or item.get("name") or f"story_{collected + 1}"
                
                # Different dataset schemas
                for text_field in ["text", "content", "story", "chapter_text", "body"]:
                    if text_field in item and item[text_field]:
                        text = str(item[text_field]).strip()
                        break

                if not text:
                    # check if any dictionary value is long text
                    for val in item.values():
                        if isinstance(val, str) and len(val.split()) > min_words:
                            text = val.strip()
                            break

                word_count = len(text.split())
                if word_count < min_words:
                    continue

                # Apply fandom/keyword filter if provided
                if fandom_filter:
                    f_lower = fandom_filter.lower()
                    if f_lower not in text.lower() and f_lower not in str(title).lower():
                        continue

                collected += 1
                total_words += word_count

                record = {
                    "id": collected,
                    "title": title,
                    "word_count": word_count,
                    "text": text,
                    "fandom": fandom_filter or "general"
                }

                # Write to corpus.jsonl
                jsonl_file.write(json.dumps(record, ensure_ascii=False) + "\n")

                # Optionally save individual clean TXT file
                if save_individual:
                    safe_title = "".join(c for c in title if c.isalnum() or c in " _-")[:60].strip() or f"story_{collected:05d}"
                    txt_path = os.path.join(stories_dir, f"{collected:05d}_{safe_title}.txt")
                    with open(txt_path, "w", encoding="utf-8") as f:
                        f.write(f"# {title}\nWords: {word_count}\n\n{text}")

                pbar.update(1)
                if collected >= target_count:
                    break

        pbar.close()
        print(f"\n[✓] Successfully collected {collected} stories ({total_words:,} words total)!")
        print(f"    - Corpus JSONL: {jsonl_path}")
        print(f"    - Individual Stories: {stories_dir}")

        return {
            "collected_count": collected,
            "total_words": total_words,
            "jsonl_path": jsonl_path,
            "stories_dir": stories_dir
        }


def main():
    parser = argparse.ArgumentParser(description="Hugging Face Fanfiction & Webnovel Dataset Collector")
    parser.add_argument("--dataset", choices=["webnovels", "fanfiction", "hp_fanfic"], default="fanfiction", help="Dataset source")
    parser.add_argument("--count", type=int, default=10, help="Number of stories to download (e.g. 100, 1000, 10000)")
    parser.add_argument("--min-words", type=int, default=500, help="Minimum word count per story")
    parser.add_argument("--fandom", type=str, default=None, help="Filter by fandom/keyword (e.g. 'One Piece', 'Naruto')")
    parser.add_argument("--out", type=str, default="dataset_fanfiction", help="Output directory")

    args = parser.parse_args()
    collector = FanfictionDatasetCollector(output_dir=args.out)
    collector.download_and_filter(
        dataset_name=args.dataset,
        target_count=args.count,
        min_words=args.min_words,
        fandom_filter=args.fandom
    )


if __name__ == "__main__":
    main()
