import argparse
import json
from pathlib import Path
from src.utils import read_lines

hello
def main(input_path: str, output_path: str):
    lines = read_lines(input_path)
    records = [{"id": i + 1, "text": line} for i, line in enumerate(lines)]
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create JSON from text lines.")
    parser.add_argument("--input", required=True, help="Path to input text file")
    parser.add_argument("--output", required=True, help="Path to output .json file")
    args = parser.parse_args()
    main(args.input, args.output)
