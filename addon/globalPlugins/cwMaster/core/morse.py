"""International Morse Code tables, encoder, tokenizer, and decoder.

Implements ITU-R M.1677-1 International Morse Code (A-Z, 0-9, standard
punctuation), common amateur radio prosigns (AR, SK, BT, KN, AS, BK, SOS, HH),
and Latin accented characters commonly used in CW operation.
"""

from __future__ import annotations

import re
import unicodedata
from typing import Dict, Final, List

LETTERS_MORSE: Final[Dict[str, str]] = {
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
}

DIGITS_MORSE: Final[Dict[str, str]] = {
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
}

PUNCTUATION_MORSE: Final[Dict[str, str]] = {
    ".": ".-.-.-",
    ",": "--..--",
    "?": "..--..",
    "'": ".----.",
    "!": "-.-.--",
    "/": "-..-.",
    "(": "-.--.",
    ")": "-.--.-",
    "&": ".-...",
    ":": "---...",
    ";": "-.-.-.",
    "=": "-...-",
    "+": ".-.-.",
    "-": "-....-",
    "_": "..--.-",
    '"': ".-..-.",
    "$": "...-..-",
    "@": ".--.-.",
}

ACCENTED_MORSE: Final[Dict[str, str]] = {
    "À": ".--.-",
    "Å": ".--.-",
    "Ä": ".-.-",
    "Æ": ".-.-",
    "Ç": "-.-..",
    "Ć": "-.-..",
    "É": "..-..",
    "È": ".-..-",
    "Ñ": "--.--",
    "Ö": "---.",
    "Ø": "---.",
    "Ü": "..--",
    "ß": "...--..",
}

PROSIGNS: Final[Dict[str, str]] = {
    "AR": ".-.-.",
    "SK": "...-.-",
    "VA": "...-.-",
    "BT": "-...-",
    "KN": "-.--.",
    "AS": ".-...",
    "BK": "-...-.-",
    "SOS": "...---...",
    "HH": "........",
}

MORSE_CODE: Final[Dict[str, str]] = {
    **LETTERS_MORSE,
    **DIGITS_MORSE,
    **PUNCTUATION_MORSE,
    **ACCENTED_MORSE,
    " ": " ",
}

# Build deterministic reverse lookup prioritizing letters, digits, punctuation,
# unique prosigns, and accented Latin letters.
_REVERSE_MORSE: Dict[str, str] = {}
for _table in (LETTERS_MORSE, DIGITS_MORSE, PUNCTUATION_MORSE):
    for _ch, _code in _table.items():
        _REVERSE_MORSE.setdefault(_code, _ch)
for _prosign, _code in PROSIGNS.items():
    _REVERSE_MORSE.setdefault(_code, f"<{_prosign}>")
for _ch, _code in ACCENTED_MORSE.items():
    _REVERSE_MORSE.setdefault(_code, _ch)

REVERSE_MORSE: Final[Dict[str, str]] = dict(_REVERSE_MORSE)

_PROSIGN_RE = re.compile(r"<([A-Za-z]{2,4})>")


def _lookup_char(char: str, *, fold_accents: bool = True) -> str | None:
    """Resolve a single character to its Morse sequence or ``None`` if unsupported."""
    if char == "ß":
        return ACCENTED_MORSE["ß"]
    upper = char.upper()
    code = MORSE_CODE.get(upper)
    if code and code != " ":
        return code
    if fold_accents:
        decomposed = unicodedata.normalize("NFD", upper)
        base = "".join(c for c in decomposed if unicodedata.category(c) != "Mn")
        if len(base) == 1:
            folded = MORSE_CODE.get(base)
            if folded and folded != " ":
                return folded
    return None


def tokenize(text: str, *, fold_accents: bool = True) -> List[List[str]]:
    """Tokenize ``text`` into words of Morse code symbol strings.

    Recognizes bracketed prosigns such as ``<AR>``, ``<SK>``, ``<BT>``,
    ``<KN>``, and ``<AS>`` as single unbroken Morse sequences without
    inter-character spacing. Unsupported characters are skipped cleanly, and
    consecutive whitespace is collapsed into a single word boundary.

    Args:
        text: Input plain text (may include bracketed prosigns).
        fold_accents: If ``True``, accented Latin letters without dedicated CW
            codes (for example ``Á`` or ``Õ``) fold to their ASCII base letter.

    Returns:
        A list of words, where each word is a non-empty list of Morse strings
        containing only ``'.'`` and ``'-'``.
    """
    if not text:
        return []

    words: List[List[str]] = []
    for raw_word in text.split():
        word_codes: List[str] = []
        pos = 0
        length = len(raw_word)
        while pos < length:
            if raw_word[pos] == "<":
                match = _PROSIGN_RE.match(raw_word, pos)
                if match:
                    tag = match.group(1).upper()
                    prosign_code = PROSIGNS.get(tag)
                    if prosign_code is not None:
                        word_codes.append(prosign_code)
                        pos = match.end()
                        continue
            code = _lookup_char(raw_word[pos], fold_accents=fold_accents)
            if code is not None:
                word_codes.append(code)
            pos += 1
        if word_codes:
            words.append(word_codes)
    return words


def encode(text: str, *, fold_accents: bool = True) -> str:
    """Encode plain text into International Morse Code notation.

    Characters within a word are separated by a single space (``" "``) and
    words are separated by ``" / "``.

    Args:
        text: Input text to encode.
        fold_accents: Whether to fold unmapped accented Latin letters to ASCII.

    Returns:
        Encoded Morse string (empty string if no encodable characters exist).
    """
    words = tokenize(text, fold_accents=fold_accents)
    return " / ".join(" ".join(word) for word in words)


def decode(stream: str) -> str:
    """Decode International Morse Code notation back into uppercase text.

    Accepts ``" / "`` (or ``"/"`` surrounded by spaces), newlines, or runs of
    two or more spaces as word separators, and single spaces as character
    separators. Unknown sequences decode to ``"?"``.

    Args:
        stream: Morse code string containing dots, dashes, spaces, and optional
            slash word delimiters.

    Returns:
        Decoded text string.
    """
    if not stream or not stream.strip():
        return ""

    # Normalize slash word delimiters and multi-space / newline boundaries
    normalized = stream.strip().replace("\r\n", "\n").replace("\r", "\n")
    raw_words = re.split(r"\s*/\s*|\n+|\s{2,}", normalized)

    decoded_words: List[str] = []
    for raw_word in raw_words:
        raw_word = raw_word.strip()
        if not raw_word:
            continue
        chars: List[str] = []
        for token in raw_word.split():
            if not token:
                continue
            chars.append(REVERSE_MORSE.get(token, "?"))
        if chars:
            decoded_words.append("".join(chars))
    return " ".join(decoded_words)


def count_symbol_units(code: str) -> int:
    """Return the PARIS dot-unit length of a single Morse symbol sequence."""
    if not code:
        return 0
    total = 0
    for idx, elem in enumerate(code):
        if elem == ".":
            total += 1
        elif elem == "-":
            total += 3
        if idx < len(code) - 1:
            total += 1
    return total
