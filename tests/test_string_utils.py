"""Tests for src/string_utils.py."""

import pytest

from src.string_utils import (
    caesar_cipher,
    capitalize_words,
    extract_numbers,
    is_palindrome,
    is_valid_email,
    levenshtein_distance,
    reverse,
    slugify,
    truncate,
    word_count,
    word_frequency,
)


class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"


class TestIsPalindrome:
    def test_simple(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_with_punctuation(self):
        assert is_palindrome("Was it a car or a cat I saw?") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty(self):
        assert is_palindrome("") is True


class TestWordCount:
    def test_basic(self):
        assert word_count("hello world") == 2

    def test_empty(self):
        assert word_count("") == 0

    def test_whitespace_only(self):
        assert word_count("   ") == 0

    def test_multiple_spaces(self):
        assert word_count("one  two  three") == 3


class TestWordFrequency:
    def test_basic(self):
        result = word_frequency("the cat and the dog")
        assert result["the"] == 2
        assert result["cat"] == 1

    def test_empty(self):
        assert word_frequency("") == {}

    def test_case_insensitive(self):
        result = word_frequency("Hello hello HELLO")
        assert result["hello"] == 3

    def test_punctuation_stripped(self):
        result = word_frequency("hello, world!")
        assert result["hello"] == 1
        assert result["world"] == 1


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty(self):
        assert capitalize_words("") == ""


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="~") == "hello wo~"

    def test_max_length_less_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_negative_max_length_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            truncate("hello", -1)

    def test_zero_max_length(self):
        assert truncate("hello", 0) == ""


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World! How are you?") == "hello-world-how-are-you"

    def test_multiple_spaces(self):
        assert slugify("hello   world") == "hello-world"

    def test_already_slug(self):
        assert slugify("hello-world") == "hello-world"


class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.co.uk") is True

    def test_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_no_domain(self):
        assert is_valid_email("user@") is False

    def test_no_tld(self):
        assert is_valid_email("user@example") is False


class TestExtractNumbers:
    def test_integers(self):
        assert extract_numbers("I have 3 cats and 2 dogs") == [3.0, 2.0]

    def test_floats(self):
        assert extract_numbers("Price: 12.99 tax: 1.5") == [12.99, 1.5]

    def test_negative(self):
        assert extract_numbers("Temperature is -5 degrees") == [-5.0]

    def test_no_numbers(self):
        assert extract_numbers("no numbers here") == []


class TestCaesarCipher:
    def test_basic(self):
        assert caesar_cipher("abc", 1) == "bcd"

    def test_wrap_around(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_uppercase(self):
        assert caesar_cipher("ABC", 1) == "BCD"

    def test_mixed(self):
        assert caesar_cipher("Hello, World!", 13) == "Uryyb, Jbeyq!"

    def test_negative_shift(self):
        assert caesar_cipher("bcd", -1) == "abc"

    def test_non_alpha_preserved(self):
        assert caesar_cipher("123!@#", 5) == "123!@#"


class TestLevenshteinDistance:
    def test_same(self):
        assert levenshtein_distance("abc", "abc") == 0

    def test_insertion(self):
        assert levenshtein_distance("abc", "abcd") == 1

    def test_deletion(self):
        assert levenshtein_distance("abcd", "abc") == 1

    def test_substitution(self):
        assert levenshtein_distance("abc", "axc") == 1

    def test_empty_strings(self):
        assert levenshtein_distance("", "") == 0

    def test_one_empty(self):
        assert levenshtein_distance("abc", "") == 3

    def test_complex(self):
        assert levenshtein_distance("kitten", "sitting") == 3
