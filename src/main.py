"""
Main CLI for the sample project.

Usage:
    python src/main.py --input data/sample.txt --top 5 --output out/results.txt
"""
import argparse
from src.utils import read_lines, save_results
from src.helpers import tokenize_lines, word_counts, top_n
from typing import List, Tuple

def format_counts(counts: List[Tuple[str, int]]) -> List[str]:
    return [f"{w}\t{c}" for w, c in counts]

def run(input_path: str, top: int = 10, output_path: str = None):
    lines = read_lines(input_path)
    tokens = tokenize_lines(lines)
    counts = word_counts(tokens)
    topk = top_n(counts, top)
    formatted = format_counts(topk)
    if output_path:
        save_results(output_path, formatted)
    else:
        for line in formatted:
            print(line)
    return topk

def _cli():
    parser = argparse.ArgumentParser(description="Multi-file sample app: word counts")
    parser.add_argument("--input", required=True, help="Input text file")
    parser.add_argument("--top", type=int, default=10, help="Top N words to show")
    parser.add_argument("--output", help="Optional output file path")
    args = parser.parse_args()
    run(args.input, args.top, args.output)

if __name__ == "__main__":
    _cli()
