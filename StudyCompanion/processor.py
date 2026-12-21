"""Processing: turns plain text into labeled sections.

Result shape (one dictionary per document):

    {
        "document": "cloud_computing.txt",
        "sections": [
            {"id": 1, "title": "PaaS - Platform as a Service", "content": "..."},
            ...
        ],
    }
"""

import re

# Sections longer than this are cut into smaller chunks.
MAX_WORDS_PER_SECTION = 200


def process_document(name, text):
    """Split text into sections and return the structured representation."""
    # Make sure Markdown headings (# Title) sit in their own paragraph,
    # even when there is no blank line before or after them.
    text = re.sub(r"^(#{1,6} .*)$", r"\n\1\n", text, flags=re.MULTILINE)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]

    sections = []
    current_title = None
    current_body = []

    for paragraph in paragraphs:
        if _is_heading(paragraph):
            _add_section(sections, current_title, current_body)
            current_title = paragraph.lstrip("#").strip()
            current_body = []
        else:
            current_body.append(paragraph)
    _add_section(sections, current_title, current_body)

    return {"document": name, "sections": sections}


def _is_heading(paragraph):
    """A heading is a Markdown '#' line, or a short single line with no
    sentence-ending punctuation (like 'PaaS - Platform as a Service')."""
    if paragraph.startswith("#"):
        return True
    return (
        "\n" not in paragraph
        and len(paragraph) <= 70
        and not paragraph.endswith((".", "!", "?", ":", ","))
    )


def _add_section(sections, title, body):
    """Store a finished section, splitting it if it is too long."""
    if not body:
        return
    content = "\n\n".join(body)
    title = title or f"Section {len(sections) + 1}"

    chunks = _split_long(content)
    for part, chunk in enumerate(chunks, start=1):
        chunk_title = title if len(chunks) == 1 else f"{title} (part {part})"
        sections.append(
            {"id": len(sections) + 1, "title": chunk_title, "content": chunk}
        )


def _split_long(content, max_words=MAX_WORDS_PER_SECTION):
    """Cut very long content into fixed-size chunks of words."""
    words = content.split()
    if len(words) <= max_words:
        return [content]
    return [
        " ".join(words[i:i + max_words]) for i in range(0, len(words), max_words)
    ]
