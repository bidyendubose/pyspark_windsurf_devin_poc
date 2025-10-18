"""
Utility functions: normalization and simple I/O.
"""
Bidyendu Bose
from pathlib import Path
import re
from typing import List

_clean_re = re.compile(r"[^a-z0-9]+")

def normalize_token(token: str) -> str:
    """
    Lowercase a token and strip non-alphanumeric characters.
    Returns empty string for None or tokens that become empty.
    """
    if not token:
        return ""
    s = token.lower().strip()
    s = _clean_re.sub("", s)
    return s

def read_lines(path: str) -> List[str]:
    """
    Read lines from a text file and return a list of stripped lines.
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Input file not found: {path}")
    return [line.rstrip("\n") for line in p.read_text().splitlines()]

def save_results(path: str, lines: List[str]) -> None:
    """
    Save a list of lines to a file (overwrites).
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines))
