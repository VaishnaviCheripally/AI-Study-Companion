"""Reading files: turns a file on disk into plain text.

This module only READS. Splitting the text into sections happens in
processor.py. Keeping the two jobs apart makes each easier to change.
"""

from pathlib import Path

SUPPORTED_EXTENSIONS = {".txt", ".md", ".pdf"}


def list_supported_files(folder):
    """Return all supported note files in a folder, sorted by name."""
    folder = Path(folder)
    if not folder.is_dir():
        return []
    return sorted(
        f for f in folder.iterdir() if f.suffix.lower() in SUPPORTED_EXTENSIONS
    )


def read_document(path):
    """Return the text of a TXT, MD, or PDF file.

    Raises:
        FileNotFoundError: the file does not exist.
        ValueError: unsupported file type, or no text could be found.
        RuntimeError: a PDF was given but pypdf is not installed.
    """
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    extension = path.suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '{extension}'. "
            f"Supported: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )

    if extension == ".pdf":
        text = _read_pdf(path)
    else:
        # utf-8-sig also handles files saved with a BOM by Windows editors
        text = path.read_text(encoding="utf-8-sig")

    if not text.strip():
        raise ValueError(f"No text found in: {path.name}")
    return text


def _read_pdf(path):
    """Extract text from every page of a PDF."""
    try:
        from pypdf import PdfReader
    except ImportError:
        raise RuntimeError(
            "PDF support needs the pypdf package. "
            "Run: pip install -r requirements.txt"
        )
    reader = PdfReader(str(path))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(pages)
