import pytest
from main import count_vowels


#  Только гласные
def test_only_vowels():
    assert count_vowels("aeiou") == 5
    assert count_vowels("AEIOU") == 5
    assert count_vowels("aEiOu") == 5


#  Без гласных
def test_no_vowels():
    assert count_vowels("bcdfg") == 0
    assert count_vowels("XYZ") == 0
    assert count_vowels("") == 0


# Смешанные строки
@pytest.mark.parametrize("text, expected", [
    ("hello", 2),
    ("Python", 1),
    ("PyTest Framework", 4),
    ("OpenAI", 4),
    ("I love programming", 6),
])
def test_mixed_strings(text, expected):
    assert count_vowels(text) == expected