"""Tests for src/validators.py."""

import pytest

from src.validators import (
    is_in_range,
    is_positive_integer,
    is_strong_password,
    is_valid_date,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    sanitize_string,
)


class TestIsPositiveInteger:
    def test_positive(self):
        assert is_positive_integer(5) is True

    def test_zero(self):
        assert is_positive_integer(0) is False

    def test_negative(self):
        assert is_positive_integer(-3) is False

    def test_float(self):
        assert is_positive_integer(3.5) is False

    def test_bool(self):
        assert is_positive_integer(True) is False

    def test_string(self):
        assert is_positive_integer("5") is False


class TestIsInRange:
    def test_in_range(self):
        assert is_in_range(5, 1, 10) is True

    def test_at_low_bound(self):
        assert is_in_range(1, 1, 10) is True

    def test_at_high_bound(self):
        assert is_in_range(10, 1, 10) is True

    def test_below_range(self):
        assert is_in_range(0, 1, 10) is False

    def test_above_range(self):
        assert is_in_range(11, 1, 10) is False

    def test_inverted_bounds_raises(self):
        with pytest.raises(ValueError, match="low must be <= high"):
            is_in_range(5, 10, 1)


class TestIsValidUrl:
    def test_http(self):
        assert is_valid_url("http://example.com") is True

    def test_https(self):
        assert is_valid_url("https://example.com") is True

    def test_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_with_port(self):
        assert is_valid_url("http://example.com:8080") is True

    def test_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_ftp(self):
        assert is_valid_url("ftp://example.com") is False


class TestIsValidIpv4:
    def test_valid(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_all_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_max(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_out_of_range(self):
        assert is_valid_ipv4("256.0.0.1") is False

    def test_too_few_octets(self):
        assert is_valid_ipv4("192.168.1") is False

    def test_leading_zeros(self):
        assert is_valid_ipv4("192.168.01.1") is False

    def test_non_numeric(self):
        assert is_valid_ipv4("192.168.a.1") is False


class TestIsValidDate:
    def test_valid(self):
        assert is_valid_date("2024-01-15") is True

    def test_invalid_format(self):
        assert is_valid_date("01/15/2024") is False

    def test_custom_format(self):
        assert is_valid_date("15/01/2024", "%d/%m/%Y") is True

    def test_invalid_date(self):
        assert is_valid_date("2024-13-01") is False

    def test_empty(self):
        assert is_valid_date("") is False


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("strong1!pass") is False

    def test_no_lowercase(self):
        assert is_strong_password("STRONG1!PASS") is False

    def test_no_digit(self):
        assert is_strong_password("Strong!Pass") is False

    def test_no_special(self):
        assert is_strong_password("Str0ngPass") is False


class TestIsValidPhone:
    def test_simple(self):
        assert is_valid_phone("1234567890") is True

    def test_with_country_code(self):
        assert is_valid_phone("+12345678901") is True

    def test_with_dashes(self):
        assert is_valid_phone("123-456-7890") is True

    def test_with_parentheses(self):
        assert is_valid_phone("(123) 456-7890") is True

    def test_too_short(self):
        assert is_valid_phone("12345") is False

    def test_letters(self):
        assert is_valid_phone("123-abc-7890") is False


class TestIsValidHexColor:
    def test_six_digit(self):
        assert is_valid_hex_color("#FF0000") is True

    def test_three_digit(self):
        assert is_valid_hex_color("#F00") is True

    def test_lowercase(self):
        assert is_valid_hex_color("#ff0000") is True

    def test_no_hash(self):
        assert is_valid_hex_color("FF0000") is False

    def test_wrong_length(self):
        assert is_valid_hex_color("#FF00") is False

    def test_invalid_chars(self):
        assert is_valid_hex_color("#GG0000") is False


class TestSanitizeString:
    def test_strip_whitespace(self):
        assert sanitize_string("  hello  ") == "hello"

    def test_collapse_spaces(self):
        assert sanitize_string("hello    world") == "hello world"

    def test_remove_html_chars(self):
        assert sanitize_string("<script>alert('xss')</script>") == "scriptalert(xss)/script"

    def test_combined(self):
        assert sanitize_string("  hello  <world>  ") == "hello world"
