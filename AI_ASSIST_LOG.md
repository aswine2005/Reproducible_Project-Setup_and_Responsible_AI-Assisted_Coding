# AI-Assisted Coding Log

This project was drafted with ChatGPT as the AI coding assistant. The prompts below capture the task request in three focused parts; they are paraphrased rather than verbatim transcripts. I reviewed the output and made the decisions recorded here.

## Prompt 1: Define the tool

> Build a small Python command-line text-statistics tool that reports word count, top words, and average word length. Keep it easy to run from a clean project checkout.

- **What the assistant produced:** A Python package with a reusable analysis function and an `argparse` command-line entry point.
- **What I changed or rejected, and why:** I kept the analysis logic separate from CLI parsing so tests can check it without simulating terminal input. I defined token rules explicitly: Unicode letters form words, internal apostrophes are retained, digits and punctuation are excluded, and ranking ties use alphabetical order for repeatable output.
- **How I verified it:** I ran the CLI against `examples/sample.txt` and compared its displayed counts and average with a hand calculation. I also ran the automated test suite described below.

## Prompt 2: Handle invalid input

> Add clear errors for missing, unreadable, empty, and no-word files. Validate the top-word limit and keep output deterministic.

- **What the assistant produced:** File checks, UTF-8 decoding, a positive-integer parser for `--top`, deterministic word ranking, and human-readable errors through `argparse`.
- **What I changed or rejected, and why:** I made empty or whitespace-only input report “input file is empty,” and punctuation-only input report “input file contains no words.” I added a JSON output option as a useful extension for scripts, while preserving the readable default.
- **How I verified it:** CLI tests check missing files, empty files, symbol-only files, invalid `--top`, human output, and JSON output.

## Prompt 3: Make setup reproducible and reviewable

> Add a virtual-environment setup, pinned test dependency, environment check, tests, README, and a responsible-use note. Include how the AI output was checked.

- **What the assistant produced:** `requirements.txt`, `env_check.py`, pytest tests, `.gitignore`, setup/run instructions, a sample output, and this log.
- **What I changed or rejected, and why:** The application has no runtime dependency beyond Python's standard library, so I did not add a data-science package. I pinned pytest as the test dependency and kept the tool usable without network access after Python is installed. The environment checker reports the local package and Python versions as well as pytest.
- **How I verified it:** I ran the test suite, checked the environment report, and ran the sample CLI command. See the verification record at the end of this file.

## Responsible use

I would never paste API keys, passwords, access tokens, private keys, customer records, personal information, confidential source code, or unreleased business data into an AI assistant. I use synthetic or redacted examples when asking for help.

I treat generated code as a draft. I read the diff, check behavior and edge cases against the requirements, run tests and the documented sample command, inspect dependency pins, and avoid trusting generated claims about security or compatibility without checking them. I keep human review responsible for accepting changes.

## Verification record

- `.venv/bin/python -m pytest -q` — 15 tests passed.
- `.venv/bin/python env_check.py` — Python 3.12.0, local package 1.0.0, pytest 9.2.0, iniconfig 2.3.1, packaging 26.4, pluggy 1.7.0, and Pygments 2.21.0.
- `.venv/bin/python main.py examples/sample.txt --top 5` — output matched the README sample (13 words and 4.77 average letters per word).
