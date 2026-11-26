"""Argument parsing, file validation, and output formatting."""

import argparse
import json
from pathlib import Path
from typing import Sequence

from textstats.analyzer import TextStatistics, analyze_text


def positive_integer(value: str) -> int:
    """Argparse type that accepts only positive integers."""

    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("must be a positive integer") from error
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="textstats",
        description="Count words, list the most frequent words, and average word length.",
    )
    parser.add_argument("input_file", type=Path, help="UTF-8 text file to analyze")
    parser.add_argument(
        "--top",
        type=positive_integer,
        default=5,
        metavar="N",
        help="number of frequent words to show (default: 5)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="write machine-readable JSON instead of the human-readable report",
    )
    return parser


def format_human_report(path: Path, stats: TextStatistics, top_n: int) -> str:
    average = (
        "N/A"
        if stats.average_word_length is None
        else f"{stats.average_word_length:.2f} characters"
    )
    lines = [
        f"File: {path}",
        f"Word count: {stats.word_count}",
        f"Average word length: {average}",
        f"Top {top_n} words:",
    ]
    if stats.top_words:
        lines.extend(f"  {word}: {count}" for word, count in stats.top_words)
    else:
        lines.append("  (none)")
    return "\n".join(lines)


def format_json_report(path: Path, stats: TextStatistics) -> str:
    payload = {
        "file": str(path),
        "word_count": stats.word_count,
        "average_word_length": (
            None
            if stats.average_word_length is None
            else round(stats.average_word_length, 2)
        ),
        "top_words": [
            {"word": word, "count": count} for word, count in stats.top_words
        ],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    input_path: Path = args.input_file

    if not input_path.exists():
        parser.error(f"input file not found: {input_path}")
    if not input_path.is_file():
        parser.error(f"input path is not a file: {input_path}")

    try:
        text = input_path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        parser.error(f"input file is not valid UTF-8 text: {input_path}")
    except OSError as error:
        detail = error.strerror or str(error)
        parser.error(f"cannot read input file {input_path}: {detail}")

    if not text.strip():
        parser.error(f"input file is empty: {input_path}")

    stats = analyze_text(text, top_n=args.top)
    if stats.word_count == 0:
        parser.error(f"input file contains no words: {input_path}")

    if args.json:
        print(format_json_report(input_path, stats))
    else:
        print(format_human_report(input_path, stats, args.top))
    return 0
