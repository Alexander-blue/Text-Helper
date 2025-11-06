"""
Text Helper Utility Functions
Contains pure functions for text operations
"""


def to_upper(text: str) -> str:
    """Convert text to uppercase"""
    return text.upper()


def to_lower(text: str) -> str:
    """Convert text to lowercase"""
    return text.lower()


def strip_text(text: str) -> str:
    """Remove leading and trailing whitespace from each line"""
    lines = text.split('\n')
    stripped_lines = [line.strip() for line in lines]
    return '\n'.join(stripped_lines)


def replace_text(text: str, old: str, new: str) -> str:
    """Replace all occurrences of old substring with new substring"""
    if not old:  # Prevent empty string replacement
        return text
    return text.replace(old, new)


def count_substring(text: str, substring: str) -> int:
    """Count occurrences of a substring in text"""
    if not substring:
        return 0
    return text.count(substring)


def get_text_stats(text: str) -> dict:
    """Calculate line count, word count, and character count"""
    lines = text.split('\n')
    line_count = len(lines)

    # Count words (split by whitespace)
    words = text.split()
    word_count = len(words)

    # Count characters (including spaces and newlines)
    char_count = len(text)

    return {
        'lines': line_count,
        'words': word_count,
        'characters': char_count
    }


def get_preview(text: str, max_lines: int = 20) -> str:
    """Get first N lines of text for preview"""
    lines = text.split('\n')
    preview_lines = lines[:max_lines]
    return '\n'.join(preview_lines)