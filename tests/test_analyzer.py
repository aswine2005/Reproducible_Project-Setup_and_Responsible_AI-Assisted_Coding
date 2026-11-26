import pytest

from textstats.analyzer import analyze_text


def test_counts_words_and_ignores_punctuation_and_numbers() -> None:
    stats = analyze_text("Hello, world! 2026 _draft")

    assert stats.word_count == 3
    assert stats.top_words == (("draft", 1), ("hello", 1), ("world", 1))


def test_top_words_are_case_insensitive_and_ties_are_alphabetical() -> None:
    stats = analyze_text("Banana apple BANANA Apple pear", top_n=3)

    assert stats.top_words == (("apple", 2), ("banana", 2), ("pear", 1))


def test_average_word_length_counts_letters_but_not_apostrophes() -> None:
    stats = analyze_text("I can't stop.")

    assert stats.word_count == 3
    assert stats.average_word_length == pytest.approx(3.0)


def test_unicode_words_are_supported() -> None:
    stats = analyze_text("CAFÉ café 東京")

    assert stats.word_count == 3
    assert stats.top_words == (("café", 2), ("東京", 1))


def test_empty_text_returns_zero_statistics() -> None:
    stats = analyze_text("")

    assert stats.word_count == 0
    assert stats.top_words == ()
    assert stats.average_word_length is None


@pytest.mark.parametrize("text", ["!!! ...", "123 _ --"])
def test_text_without_words_returns_zero_statistics(text: str) -> None:
    assert analyze_text(text).word_count == 0


def test_top_n_must_be_a_positive_integer() -> None:
    with pytest.raises(ValueError, match="greater than zero"):
        analyze_text("hello", top_n=0)
    with pytest.raises(TypeError, match="must be an integer"):
        analyze_text("hello", top_n=True)


def test_text_must_be_a_string() -> None:
    with pytest.raises(TypeError, match="text must be a string"):
        analyze_text(None)  # type: ignore[arg-type]
