"""Unit tests for ITU-R M.1677-1 Morse code tables, encoding, tokenization, and decoding."""

from __future__ import annotations

import string
import pytest

from globalPlugins.cwMaster.core.morse import (
    ACCENTED_MORSE,
    DIGITS_MORSE,
    LETTERS_MORSE,
    MORSE_CODE,
    PROSIGNS,
    PUNCTUATION_MORSE,
    count_symbol_units,
    decode,
    encode,
    tokenize,
)


class TestMorseTables:
    """Verify completeness and ITU accuracy of Morse lookup tables."""

    def test_all_letters_a_to_z_present_and_unique(self):
        assert set(LETTERS_MORSE.keys()) == set(string.ascii_uppercase)
        assert len(set(LETTERS_MORSE.values())) == 26
        assert LETTERS_MORSE["A"] == ".-"
        assert LETTERS_MORSE["E"] == "."
        assert LETTERS_MORSE["T"] == "-"
        assert LETTERS_MORSE["Q"] == "--.-"
        assert LETTERS_MORSE["Z"] == "--.."

    def test_all_digits_0_to_9_present_and_five_elements(self):
        assert set(DIGITS_MORSE.keys()) == set(string.digits)
        for digit, code in DIGITS_MORSE.items():
            assert len(code) == 5, f"Digit {digit} should have 5 elements"
            assert set(code).issubset({".", "-"})
        assert DIGITS_MORSE["0"] == "-----"
        assert DIGITS_MORSE["5"] == "....."
        assert DIGITS_MORSE["9"] == "----."

    def test_required_itu_punctuation_present(self):
        required = list(".,?'!/()&:;=+-_\"$@")
        for ch in required:
            assert ch in PUNCTUATION_MORSE, f"Missing ITU punctuation {ch!r}"
            assert ch in MORSE_CODE
            assert set(PUNCTUATION_MORSE[ch]).issubset({".", "-"})

        assert PUNCTUATION_MORSE["."] == ".-.-.-"
        assert PUNCTUATION_MORSE[","] == "--..--"
        assert PUNCTUATION_MORSE["?"] == "..--.."
        assert PUNCTUATION_MORSE["/"] == "-..-."
        assert PUNCTUATION_MORSE["@"] == ".--.-."
        assert PUNCTUATION_MORSE["="] == "-...-"

    def test_common_prosigns_present(self):
        for tag in ("AR", "SK", "BT", "KN", "AS", "BK", "SOS", "HH"):
            assert tag in PROSIGNS
            assert set(PROSIGNS[tag]).issubset({".", "-"})
        assert PROSIGNS["AR"] == ".-.-."
        assert PROSIGNS["SK"] == "...-.-"
        assert PROSIGNS["BT"] == "-...-"
        assert PROSIGNS["KN"] == "-.--."
        assert PROSIGNS["AS"] == ".-..."

    def test_accented_cw_characters_present(self):
        assert ACCENTED_MORSE["É"] == "..-.."
        assert ACCENTED_MORSE["Ç"] == "-.-.."
        assert ACCENTED_MORSE["Ñ"] == "--.--"
        assert ACCENTED_MORSE["Ä"] == ".-.-"
        assert ACCENTED_MORSE["Ö"] == "---."
        assert ACCENTED_MORSE["Ü"] == "..--"
        assert ACCENTED_MORSE["À"] == ".--.-"


class TestEncodeTokenizeDecode:
    """Verify encoding, word boundaries, prosigns, accents, and decoding."""

    def test_encode_basic_words_and_spaces(self):
        assert encode("SOS") == "... --- ..."
        assert encode("CQ DE W1AW") == "-.-. --.- / -.. . / .-- .---- .- .--"
        assert encode("paris") == ".--. .- .-. .. ..."

    def test_encode_collapses_extra_whitespace_and_ignores_unsupported(self):
        assert encode("  CQ   \t\n  DX  ") == "-.-. --.- / -.. -..-"
        assert encode("A#B") == ".- -..."
        assert encode("") == ""
        assert encode("   ") == ""
        assert encode("###") == ""

    def test_encode_bracketed_prosigns_unbroken(self):
        assert encode("<AR>") == ".-.-."
        assert encode("73 <SK>") == "--... ...-- / ...-.-"
        assert encode("DE W1AW <KN>") == "-.. . / .-- .---- .- .-- / -.--."
        assert tokenize("<bt>") == [["-...-"]]
        assert tokenize("<SOS>") == [["...---..."]]

    def test_encode_accented_cw_and_folding(self):
        # Dedicated CW accents keep their authentic CW sequences
        assert encode("É") == "..-.."
        assert encode("Ç") == "-.-.."
        assert encode("Ñ") == "--.--"
        # Non-CW accented letters fold to ASCII base when fold_accents=True
        assert encode("ÁÕÊ", fold_accents=True) == ".- --- ."
        assert encode("ÁÕÊ", fold_accents=False) == ""

    def test_decode_round_trip_letters_digits_and_words(self):
        original = "CQ CQ DE W1AW 599 73"
        encoded = encode(original)
        assert decode(encoded) == original

    def test_decode_accepts_multiple_word_delimiter_styles(self):
        assert decode("-.-. --.- / -.. .") == "CQ DE"
        assert decode("-.-. --.-   -.. .") == "CQ DE"
        assert decode("-.-. --.- \n -.. .") == "CQ DE"
        assert decode("") == ""
        assert decode("   ") == ""

    def test_decode_unknown_sequence_and_unique_prosign(self):
        assert decode("...........") == "?"
        assert decode("...-.-") == "<SK>"

    def test_paris_symbol_unit_count_equals_31(self):
        words = tokenize("PARIS")
        assert len(words) == 1
        symbol_units = sum(count_symbol_units(code) for code in words[0])
        assert symbol_units == 31
        # Plus 4 inter-char gaps (12) + 1 word gap (7) = 50 total units per PARIS word
        assert symbol_units + 4 * 3 + 7 == 50
