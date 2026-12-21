"""Small text helpers shared by the processing and search code."""

import re

# Simple words that do not help when matching a search query.
STOP_WORDS = {
    "the", "a", "an", "is", "are", "was", "were", "be", "been", "and", "or",
    "of", "to", "in", "on", "for", "with", "as", "at", "by", "from", "that",
    "this", "it", "its", "can", "will", "so", "such", "do", "does", "not",
    "no", "they", "their", "them", "you", "your", "we", "our", "has", "have",
    "into", "than", "then", "also", "which", "who", "what", "when", "while",
    "but", "if", "use", "used", "uses", "one", "many", "each", "other",
    "how", "why", "explain", "about", "tell", "me",
}


def tokenize(text):
    """Turn text into lowercase meaningful words.

    A very simple stemming step removes a plural "s" so that "lists"
    and "list" match each other.
    """
    words = re.findall(r"[a-z']+", text.lower())
    tokens = []
    for word in words:
        if len(word) <= 2 or word in STOP_WORDS:
            continue
        if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
            word = word[:-1]
        tokens.append(word)
    return tokens
