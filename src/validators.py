"""Input validation utilities."""

import re
from datetime import datetime
from typing import Any, Optional


def is_positive_integer(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def is_in_range(value: float, low: float, high: float) -> bool:
    if low > high:
        raise ValueError("low must be <= high")
    return low <= value <= high


def is_valid_url(url: str) -> bool:
    if not isinstance(url, str):
        raise TypeError(f"Expected str, got {type(url).__name__}")
    pattern = re.compile(
        r"^https?://"
        r"(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+"
        r"[a-zA-Z]{2,}"
        r"(?::\d{1,5})?"
        r"(?:/[^\s]*)?$"
    )
    return bool(pattern.match(url))


def is_valid_ipv4(ip: str) -> bool:
    if not isinstance(ip, str):
        raise TypeError(f"Expected str, got {type(ip).__name__}")
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == "0":
            return False
    return True


def is_valid_date(date_str: str, fmt: str = "%Y-%m-%d") -> bool:
    if not isinstance(date_str, str):
        raise TypeError(f"Expected str for date_str, got {type(date_str).__name__}")
    if not isinstance(fmt, str):
        raise TypeError(f"Expected str for fmt, got {type(fmt).__name__}")
    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def is_strong_password(password: str) -> bool:
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_phone(phone: str) -> bool:
    if not isinstance(phone, str):
        raise TypeError(f"Expected str, got {type(phone).__name__}")
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    pattern = r"^\+?\d{7,15}$"
    return bool(re.match(pattern, cleaned))


def is_valid_hex_color(color: str) -> bool:
    if not isinstance(color, str):
        raise TypeError(f"Expected str, got {type(color).__name__}")
    return bool(re.match(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$", color))


def sanitize_string(s: str) -> str:
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    s = s.strip()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"[<>&\"']", "", s)
    return s
