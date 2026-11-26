# Text Statistics CLI

A reproducible Python project that counts words, shows the most frequent words, and calculates average word length for a UTF-8 text file. The application uses only the Python standard library; pytest is pinned for the test suite.

## Project structure

```text
day3_task/
├── .gitignore
├── AI_ASSIST_LOG.md
├── README.md
├── env_check.py
├── examples/
│   └── sample.txt
├── main.py
├── requirements.txt
├── tests/
│   ├── test_analyzer.py
│   └── test_cli.py
└── textstats/
    ├── __init__.py
    ├── __main__.py
    ├── analyzer.py
    └── cli.py
```

## Requirements and setup

Use Python 3.10 or later. The test dependency is pinned in `requirements.txt` (`pytest==9.2.0`); the tool itself has no third-party runtime dependencies. On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python env_check.py
```

On Windows PowerShell:

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python env_check.py
```

`env_check.py` prints the Python interpreter, local `textstats` package, and installed pytest versions. pytest 9.2.0 lists Python 3.10 and later as supported on its package page. [PyPI: pytest 9.2.0](https://pypi.org/project/pytest/9.2.0/)

## Run the tool

From the project root, pass a UTF-8 text file. The default report shows the five most frequent words:

```bash
python main.py examples/sample.txt
```

Choose a different number of top words with `--top N`, or request JSON for scripts and other tools:

```bash
python main.py examples/sample.txt --top 3
python -m textstats examples/sample.txt --top 5 --json
```

Words are Unicode letter sequences. An apostrophe inside a word is retained, but punctuation is excluded from average word length. Hyphenated terms count as separate words. Frequency ties are sorted alphabetically, making reports repeatable. Missing files, non-UTF-8 files, empty files, files with no words, and invalid `--top` values produce clear command-line errors.

## Sample output

For the included `examples/sample.txt`:

```text
File: examples/sample.txt
Word count: 13
Average word length: 4.77 characters
Top 5 words:
  count: 2
  python: 2
  text: 2
  can: 1
  easier: 1
```

## Run tests

With the virtual environment active:

```bash
python -m pytest -q
```

The tests cover punctuation, case-insensitive counts, stable tie ordering, Unicode words, average length, empty and no-word input, invalid function arguments, CLI output, JSON output, missing and empty files, and invalid `--top` values.

## Responsible AI-assisted coding

See [AI_ASSIST_LOG.md](AI_ASSIST_LOG.md) for three prompt excerpts, what the assistant generated, what was changed or rejected, verification steps, and responsible-use practices. Never paste secrets, customer data, or confidential material into an assistant; review and verify generated code before relying on it.
