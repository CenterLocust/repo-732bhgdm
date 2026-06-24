"""String manipulation and validation utilities."""

import re
from typing import Dict, List, Optional


def _require_str(value: object, name: str = "input") -> str:
    if not isinstance(value, str):
        raise TypeError(f"Expected str for {name}, got {type(value).__name__}")
    return value


def reverse(s: str) -> str:
    _require_str(s, "s")
    return s[::-1]


def is_palindrome(s: str) -> bool:
    _require_str(s, "s")
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def word_count(s: str) -> int:
    _require_str(s, "s")
    if not s or not s.strip():
        return 0
    return len(s.split())


def word_frequency(s: str) -> Dict[str, int]:
    _require_str(s, "s")
    if not s or not s.strip():
        return {}
    words = s.lower().split()
    freq: Dict[str, int] = {}
    for word in words:
        cleaned = re.sub(r"[^\w]", "", word)
        if cleaned:
            freq[cleaned] = freq.get(cleaned, 0) + 1
    return freq


def capitalize_words(s: str) -> str:
    _require_str(s, "s")
    return " ".join(word.capitalize() for word in s.split())


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    _require_str(s, "s")
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(s) <= max_length:
        return s
    if max_length <= len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def slugify(s: str) -> str:
    _require_str(s, "s")
    s = s.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def is_valid_email(email: str) -> bool:
    _require_str(email, "email")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def extract_numbers(s: str) -> List[float]:
    _require_str(s, "s")
    return [float(n) for n in re.findall(r"-?\d+\.?\d*", s)]


def caesar_cipher(text: str, shift: int) -> str:
    _require_str(text, "text")
    if not isinstance(shift, int) or isinstance(shift, bool):
        raise TypeError(f"Expected int for shift, got {type(shift).__name__}")
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)


def levenshtein_distance(s1: str, s2: str) -> int:
    _require_str(s1, "s1")
    _require_str(s2, "s2")
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)
    prev_row = list(range(len(s2) + 1))
    for i, c1 in enumerate(s1):
        curr_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = prev_row[j + 1] + 1
            deletions = curr_row[j] + 1
            substitutions = prev_row[j] + (c1 != c2)
            curr_row.append(min(insertions, deletions, substitutions))
        prev_row = curr_row
    return prev_row[-1]
