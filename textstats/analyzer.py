"""Pure text-analysis functions, independent of the command-line interface."""

from collections import Counter
from dataclasses import dataclass
import re


# Words are runs of Unicode letters. An internal straight or curly apostrophe
# is retained (for example, "can't"). Hyphenated terms are separate words.
_WORD_PATTERN = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*", flags=re.UNICODE)


@dataclass(frozen=True)
class TextStatistics:
    """Computed values; average length is None when there are no words."""

    word_count: int
    top_words: tuple[tuple[str, int], ...]
    average_word_length: float | None


def analyze_text(text: str, top_n: int = 5) -> TextStatistics:
    """Count words, rank frequent words, and average their letter lengths.

    Matching is Unicode-aware and case-insensitive for ranking. Punctuation,
    digits, and underscores do not count as words. Apostrophes inside a word
    are kept in its displayed spelling but excluded from its length.

    Args:
        text: Text content to analyze.
        top_n: Maximum number of ranked words to return; must be positive.

    Raises:
        TypeError: If ``text`` is not a string or ``top_n`` is not an integer.
        ValueError: If ``top_n`` is zero or negative.
    """

    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if isinstance(top_n, bool) or not isinstance(top_n, int):
        raise TypeError("top_n must be an integer")
    if top_n < 1:
        raise ValueError("top_n must be greater than zero")

    words = _WORD_PATTERN.findall(text)
    if not words:
        return TextStatistics(word_count=0, top_words=(), average_word_length=None)

    counts = Counter(word.casefold() for word in words)
    ranked_words = tuple(
        sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:top_n]
    )
    total_letters = sum(character.isalpha() for word in words for character in word)
    average_length = total_letters / len(words)

    return TextStatistics(
        word_count=len(words),
        top_words=ranked_words,
        average_word_length=average_length,
    )
