import argparse
from pathlib import Path
from src.utils import read_lines


def sql_escape(s: str) -> str:
    return s.replace("'", "''")


def generate_sql(lines, table: str) -> str:
    stmts = []
    stmts.append(f"CREATE TABLE IF NOT EXISTS {table} (id INTEGER PRIMARY KEY, text TEXT);")
    stmts.append(f"DELETE FROM {table};")
    for idx, line in enumerate(lines, start=1):
        val = sql_escape(line)
        stmts.append(f"INSERT INTO {table} (id, text) VALUES ({idx}, '{val}');")
    return "\n".join(stmts) + "\n"


def main(input_path: str, output_path: str, table: str):
    lines = read_lines(input_path)
    sql = generate_sql(lines, table)
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(sql, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create SQL script from text lines.")
    parser.add_argument("--input", required=True, help="Path to input text file")
    parser.add_argument("--output", required=True, help="Path to output .sql file")
    parser.add_argument("--table", default="lines", help="Target table name")
    args = parser.parse_args()
    main(args.input, args.output, args.table)
