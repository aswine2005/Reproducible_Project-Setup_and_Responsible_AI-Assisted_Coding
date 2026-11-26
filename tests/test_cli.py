import json
from pathlib import Path

import pytest

from textstats.cli import main


def test_cli_prints_human_report(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    input_file = tmp_path / "notes.txt"
    input_file.write_text("Red blue red.", encoding="utf-8")

    result = main([str(input_file), "--top", "1"])

    assert result == 0
    output = capsys.readouterr().out
    assert "Word count: 3" in output
    assert "Average word length: 3.33 characters" in output
    assert "red: 2" in output


def test_cli_writes_json_report(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    input_file = tmp_path / "notes.txt"
    input_file.write_text("one two two", encoding="utf-8")

    main([str(input_file), "--json", "--top", "2"])
    output = json.loads(capsys.readouterr().out)

    assert output["word_count"] == 3
    assert output["average_word_length"] == 3.0
    assert output["top_words"] == [
        {"word": "two", "count": 2},
        {"word": "one", "count": 1},
    ]


def test_cli_reports_missing_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    missing = tmp_path / "missing.txt"

    with pytest.raises(SystemExit) as error:
        main([str(missing)])

    assert error.value.code == 2
    assert "input file not found" in capsys.readouterr().err


def test_cli_reports_empty_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    empty = tmp_path / "empty.txt"
    empty.write_text("", encoding="utf-8")

    with pytest.raises(SystemExit) as error:
        main([str(empty)])

    assert error.value.code == 2
    assert "input file is empty" in capsys.readouterr().err


def test_cli_rejects_file_without_words(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    symbols_only = tmp_path / "symbols.txt"
    symbols_only.write_text("123 !!!", encoding="utf-8")

    with pytest.raises(SystemExit) as error:
        main([str(symbols_only)])

    assert error.value.code == 2
    assert "input file contains no words" in capsys.readouterr().err


def test_cli_rejects_non_positive_top_count(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    input_file = tmp_path / "notes.txt"
    input_file.write_text("hello", encoding="utf-8")

    with pytest.raises(SystemExit) as error:
        main([str(input_file), "--top", "0"])

    assert error.value.code == 2
    assert "must be a positive integer" in capsys.readouterr().err
