# AI Study Companion

A five-week project that grows from a small Python script into an AI-powered
web app for studying your own notes.

## Week 1: Notes Analyzer

A command-line tool that reads a TXT notes file and shows:

- word, line, and section counts
- the most common meaningful words
- keyword search that returns matching sections

### Requirements

- Python 3.10 or newer (no extra packages yet)

### How to run

```bash
python analyzer.py
```

1. Pick a notes file by number, or type the path to your own `.txt` file.
2. Read the statistics and top terms.
3. Type a search term to see matching sections. Press Enter to go back.

### Project structure

```
ai-study-companion/
  notes/
    python_basics.txt
    cloud_computing.txt
  analyzer.py
  README.md
  .gitignore
```

### Error handling

- Missing file: a clear message is shown instead of a crash.
- Empty file: a clear message is shown.
- Empty search: the user is asked to enter a term.
