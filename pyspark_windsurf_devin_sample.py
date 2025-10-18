# Repository: pyspark-windsurf-devin-sample

This document contains the full contents of a small, self-contained PySpark project suitable for placing on GitHub. Copy each `### FILE: <path>` section into the corresponding file in your repo.

---

### FILE: README.md
```markdown
# PySpark Sample Project — Windsurf / Devin Test

Small, reproducible PySpark project that you can use to run quick tests in Windsurf and Devin.

## Contents
- `src/app.py` — simple PySpark job (word count example, parameterizable).
- `src/utils.py` — helper functions.
- `tests/test_app.py` — pytest-based unit tests that run with local Spark.
- `requirements.txt` — minimal dependencies.
- `.github/workflows/ci.yml` — GitHub Actions workflow to run tests.
- `Dockerfile` — optional container for running locally.

## Quick start (local)
1. Create a virtualenv and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the example job locally:

```bash
python -m src.app --input data/sample.txt --output out/result.txt
```

3. Run tests:

```bash
pytest -q
```

## Notes for Windsurf / Devin
- The job uses `SparkSession.builder.master("local[*]")` so it runs in local mode for quick tests.
- For RAG or vector store tests (Devin), extend `src/utils.py` to create embeddings from processed text and write to your vector store.

---
```

### FILE: requirements.txt
```text
pyspark>=3.3.0
pytest>=7.0
```

### FILE: .gitignore
```text
.venv/
__pycache__/
out/
*.pyc
```

### FILE: data/sample.txt
```text
hello world
hello winds
hello devin
hello world
windsurf devin project
```

### FILE: src/__init__.py
```python
# package marker
```

### FILE: src/app.py
```python
"""Simple PySpark word-count style job.

Example usage:
    python -m src.app --input data/sample.txt --output out/result.txt
"""
import argparse
from pathlib import Path
from pyspark.sql import SparkSession
from src.utils import normalize_text


def run(input_path: str, output_path: str, min_count: int = 1):
    spark = SparkSession.builder.master("local[*]").appName("pyspark-sample").getOrCreate()
    sc = spark.sparkContext

    lines = sc.textFile(input_path)

    words = (
        lines
        .flatMap(lambda l: l.split())
        .map(lambda w: normalize_text(w))
        .filter(lambda w: w != "")
    )

    counts = words.map(lambda w: (w, 1)).reduceByKey(lambda a, b: a + b)

    # filter by min_count and save
    filtered = counts.filter(lambda pair: pair[1] >= min_count)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    filtered.map(lambda kv: f"{kv[0]}\t{kv[1]}").saveAsTextFile(output_path)

    spark.stop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--min_count", type=int, default=1)
    args = parser.parse_args()

    run(args.input, args.output, args.min_count)
```

### FILE: src/utils.py
```python
import re

_clean_re = re.compile(r"[^a-z0-9]+")


def normalize_text(token: str) -> str:
    """Lowercase and remove non-alphanumeric characters.

    Keeps simple normalization suitable for tests; extend as needed.
    """
    if token is None:
        return ""
    s = token.lower().strip()
    s = _clean_re.sub("", s)
    return s
```

### FILE: tests/test_app.py
```python
import os
import shutil
from pathlib import Path
from pyspark.sql import SparkSession
from src.utils import normalize_text
from src import app


def setup_function():
    # ensure output dir removed before each test
    out = Path("out")
    if out.exists():
        shutil.rmtree(out)


def test_normalize_text():
    assert normalize_text("Hello!") == "hello"
    assert normalize_text("  Abc-123 ") == "abc123"
    assert normalize_text("") == ""


def test_run_wordcount(tmp_path):
    # create a temporary input file
    input_file = tmp_path / "input.txt"
    input_file.write_text("hello world\nhello world\nwind surf\n")
    output_dir = tmp_path / "outdir"

    # Run the app
    app.run(str(input_file), str(output_dir))

    # After Spark saves text file, results are in part-* files under output_dir
    parts = list(output_dir.glob("part-*"))
    assert len(parts) > 0

    # Read results and check counts
    content = "\n".join(p.read_text() for p in parts)
    # expected words: hello:2, world:2, wind:1, surf:1
    assert "hello\t2" in content
    assert "world\t2" in content
    assert "wind\t1" in content
    assert "surf\t1" in content


if __name__ == "__main__":
    setup_function()
    test_normalize_text()
    test_run_wordcount(Path("tmp_test"))
```

### FILE: .github/workflows/ci.yml
```yaml
name: CI

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v4
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt

    - name: Run tests
      run: pytest -q
```

### FILE: Dockerfile
```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt

ENTRYPOINT ["python", "-m", "src.app"]
```

---

End of repository contents. Save files into a GitHub repo named e.g. `pyspark-windsurf-devin-sample`. Adjust `requirements.txt` PySpark version to match your environment (Windsurf/Devin runtimes may provide their own Spark).
