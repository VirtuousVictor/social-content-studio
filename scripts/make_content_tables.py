#!/usr/bin/env python3
"""Convert one UTF-8 TSV or JSON worksheet to CSV. See --help for input modes."""
from __future__ import annotations
import csv
from pathlib import Path
import runpy
import sys

# Resolve the sibling by path, including in isolated Python and when loaded with runpy.
_table = runpy.run_path(str(Path(__file__).resolve().with_name("table_io.py")))
read_tsv = _table["read_tsv"]


def write_csv(rows, path):
    with Path(path).open("w", encoding="utf-8-sig", newline="") as handle:
        csv.writer(handle).writerows(rows)


def _checked(sheets, path):
    if len(sheets) != 1:
        raise ValueError("CSV requires one table. Use XLSX for multiple sheets.")
    rows = sheets[0][1]
    write_csv(rows, path)
    previous = csv.field_size_limit()
    try:
        csv.field_size_limit(max(previous, max(len(cell) for row in rows for cell in row)))
        with path.open(encoding="utf-8-sig", newline="") as handle:
            if list(csv.reader(handle, strict=True)) != rows:
                raise ValueError("CSV read-back differs from the input.")
    finally:
        csv.field_size_limit(previous)


def main(argv=None):
    return _table["export"](_checked, "CSV", argv)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(str(error))
