#!/usr/bin/env python3
"""anki-medical: Auto-create Anki flashcards for medical English vocabulary.

Front: English term (from MeSH)
Back:  Korean meaning (Papago → DeepL fallback)

Usage:
    python anki_medical.py                        # 20 disease terms
    python anki_medical.py --count 10             # 10 terms
    python anki_medical.py --query anatomy        # different category
    python anki_medical.py --deck "My Deck"       # custom deck name
"""

import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv

from sources.mesh_api import fetch_terms
from translate import papago, deepl
from anki import connect as anki_connect

# Load .env from the project root (same directory as this script)
load_dotenv(Path(__file__).parent / ".env")

DEFAULT_DECK = "Medical English"
DEFAULT_COUNT = 20
DEFAULT_QUERY = "disease"


def translate_with_fallback(text: str) -> str:
    """Try Papago first; fall back to DeepL on any error.

    Args:
        text: English text to translate.

    Returns:
        Korean translation string.

    Raises:
        RuntimeError: If both translators fail.
    """
    try:
        return papago.translate(text)
    except Exception as papago_err:
        print(f"  [warn] Papago failed ({papago_err}), trying DeepL...")
        try:
            return deepl.translate(text)
        except Exception as deepl_err:
            raise RuntimeError(
                f"Both translators failed for '{text}': "
                f"Papago={papago_err}, DeepL={deepl_err}"
            ) from deepl_err


def run(count: int, query: str, deck: str) -> None:
    """Fetch terms, translate, and add to Anki.

    Args:
        count: Number of terms to process.
        query: MeSH search query / category.
        deck: Anki deck name.
    """
    print(f"Fetching {count} MeSH terms for query: '{query}'...")
    terms = fetch_terms(query=query, limit=count)

    if not terms:
        print("No terms returned from MeSH API. Exiting.")
        sys.exit(1)

    print(f"Fetched {len(terms)} terms. Adding to deck '{deck}'...\n")

    added = skipped = failed = 0

    for term in terms:
        try:
            if anki_connect.card_exists(front=term, deck=deck):
                print(f"  [skip]  {term}")
                skipped += 1
                continue

            korean = translate_with_fallback(term)
            note_id = anki_connect.add_card(front=term, back=korean, deck=deck)
            print(f"  [added] {term}  →  {korean}  (id={note_id})")
            added += 1
        except Exception as exc:
            print(f"  [error] {term}: {exc}")
            failed += 1

    print(f"\nDone. Added: {added}, Skipped: {skipped}, Failed: {failed}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Auto-generate Anki cards for medical English vocabulary."
    )
    parser.add_argument(
        "--count",
        type=int,
        default=DEFAULT_COUNT,
        help=f"Number of terms to fetch (default: {DEFAULT_COUNT})",
    )
    parser.add_argument(
        "--query",
        default=DEFAULT_QUERY,
        help=f"MeSH search query / category (default: '{DEFAULT_QUERY}')",
    )
    parser.add_argument(
        "--deck",
        default=DEFAULT_DECK,
        help=f"Anki deck name (default: '{DEFAULT_DECK}')",
    )
    args = parser.parse_args()
    run(count=args.count, query=args.query, deck=args.deck)


if __name__ == "__main__":
    main()
