"""Notes Analyzer - Week 1 of the AI Study Companion.

Reads a TXT notes file, shows statistics, the most common meaningful
words, and lets the user search for a keyword.
"""

import re
import sys
from collections import Counter
from pathlib import Path

NOTES_DIR = Path(__file__).parent / "notes"

# Simple words that are not useful as "top terms".
STOP_WORDS = {
    "the", "a", "an", "is", "are", "was", "were", "be", "been", "and", "or",
    "of", "to", "in", "on", "for", "with", "as", "at", "by", "from", "that",
    "this", "it", "its", "can", "will", "so", "such", "do", "not", "no",
    "they", "their", "them", "you", "your", "we", "our", "has", "have",
    "into", "than", "then", "also", "which", "who", "what", "when", "while",
    "but", "if", "use", "used", "uses", "one", "many", "each", "other",
}


# ---------- Loading ----------

def load_notes(path):
    """Return the text of a notes file.

    Raises FileNotFoundError if the file is missing and ValueError if it
    is empty, so the caller can show a clear message.
    """
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError(f"File is empty: {path}")
    return text


def list_notes_files(folder=NOTES_DIR):
    """Return a sorted list of .txt files in the notes folder."""
    if not folder.is_dir():
        return []
    return sorted(folder.glob("*.txt"))


def display_name(path):
    """cloud_computing.txt -> 'Cloud Computing'."""
    return Path(path).stem.replace("_", " ").title()


# ---------- Analysis ----------

def split_sections(text):
    """Split text into sections (paragraphs separated by blank lines)."""
    parts = re.split(r"\n\s*\n", text.strip())
    return [p.strip() for p in parts if p.strip()]


def get_statistics(text):
    """Return word, line, and section counts."""
    return {
        "words": len(text.split()),
        "lines": len(text.splitlines()),
        "sections": len(split_sections(text)),
    }


def get_top_words(text, n=10):
    """Return the n most common meaningful words as (word, count) pairs."""
    words = re.findall(r"[a-z']+", text.lower())
    meaningful = [w for w in words if len(w) > 2 and w not in STOP_WORDS]
    return Counter(meaningful).most_common(n)


def search_keyword(text, keyword):
    """Return the sections that contain the keyword (case-insensitive)."""
    keyword = keyword.strip().lower()
    if not keyword:
        return []
    return [s for s in split_sections(text) if keyword in s.lower()]


# ---------- Display ----------

def show_statistics(name, text):
    stats = get_statistics(text)
    print(f"\nDocument: {name}")
    print(f"Words: {stats['words']:,}")
    print(f"Lines: {stats['lines']:,}")
    print(f"Sections: {stats['sections']}")


def show_top_words(text, n=10):
    print("\nTop terms:")
    for word, count in get_top_words(text, n):
        print(f"  {word} {count}")


def show_search_results(text, keyword):
    matches = search_keyword(text, keyword)
    if not keyword.strip():
        print("Please enter a search term.")
    elif not matches:
        print(f"No sections found for '{keyword}'.")
    else:
        print(f"\n{len(matches)} matching section(s) found.")
        for i, section in enumerate(matches, start=1):
            print(f"\n--- Match {i} ---\n{section}")


# ---------- User interaction ----------

def choose_file():
    """Let the user pick a listed file or type a path. Returns (name, text) or None."""
    files = list_notes_files()
    print("\nNOTES ANALYZER")
    for i, f in enumerate(files, start=1):
        print(f"{i}. {display_name(f)}")
    choice = input("Select notes (number, or type a file path): ").strip()

    if choice.isdigit() and 1 <= int(choice) <= len(files):
        path = files[int(choice) - 1]
    elif choice:
        path = Path(choice)
    else:
        print("No selection made.")
        return None

    try:
        return display_name(path), load_notes(path)
    except (FileNotFoundError, ValueError, UnicodeDecodeError) as error:
        print(f"Error: {error}")
        return None


def analysis_menu(name, text):
    """Loop that lets the user explore one document."""
    show_statistics(name, text)
    show_top_words(text)
    while True:
        term = input("\nSearch term (press Enter to go back): ")
        if not term.strip():
            return
        show_search_results(text, term)


def main():
    while True:
        selected = choose_file()
        if selected:
            analysis_menu(*selected)
        again = input("\nAnalyze another file? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
        sys.exit(0)