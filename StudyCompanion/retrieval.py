"""Retrieval: find the sections that best match a search query."""

from collections import Counter

from .text_utils import tokenize

TITLE_WEIGHT = 3  # a match in the title counts more than one in the body


def score_section(query_terms, section):
    """Higher score = better match. A score of 0 means no match."""
    content_counts = Counter(tokenize(section["content"]))
    title_words = tokenize(section["title"])
    score = 0
    for term in query_terms:
        score += content_counts[term]
        score += TITLE_WEIGHT * title_words.count(term)
    return score


def search(documents, query, top_n=3):
    """Return up to top_n best sections across all documents.

    Each result says which document and section it came from.
    """
    query_terms = tokenize(query)
    if not query_terms:
        return []

    results = []
    for document in documents:
        for section in document["sections"]:
            score = score_section(query_terms, section)
            if score > 0:
                results.append({
                    "document": document["document"],
                    "section_id": section["id"],
                    "title": section["title"],
                    "content": section["content"],
                    "score": score,
                })

    results.sort(key=lambda r: r["score"], reverse=True)
    return results[:top_n]
