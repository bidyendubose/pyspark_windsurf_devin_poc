"""
Helper functions for basic text processing and simple analytics.
"""
from collections import Counter
from typing import Iterable, List, Tuple
from src.utils import normalize_token

def tokenize_lines(lines: Iterable[str]) -> List[str]:
    """
    Split lines into normalized tokens.
    """
    tokens = []
    for line in lines:
        for raw in line.split():
            tok = normalize_token(raw)
            if tok:
                tokens.append(tok)
    return tokens

def word_counts(tokens: Iterable[str]) -> List[Tuple[str, int]]:
    """
    Return a list of (word, count) sorted by descending count then alphabetically.
    """
    cnt = Counter(tokens)
    items = sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))
    return items

def top_n(counts: Iterable[Tuple[str, int]], n: int = 10) -> List[Tuple[str, int]]:
    """
    Return top-n items from counts (already a list of tuples).
    """
    return list(counts)[:n]
