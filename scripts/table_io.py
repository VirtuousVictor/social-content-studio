"""Shared, lossless input and staged output for the two standalone table exporters."""
from __future__ import annotations
import argparse
import csv
import json
from pathlib import Path
import tempfile

DEFAULT_SHEET = 'Content Table'


def check_rows(rows):
    if not isinstance(rows, list) or not rows or not isinstance(rows[0], list) or not rows[0]:
        raise ValueError('Input has no rows or lacks a header.')
    width = len(rows[0])
    for number, row in enumerate(rows, 1):
        if not isinstance(row, list) or len(row) != width:
            raise ValueError(f'Row {number}: inconsistent column counts, expected {width}.')
        for col, value in enumerate(row, 1):
            if not isinstance(value, str):
                raise ValueError(f'Row {number}, column {col}: use text or an empty string.')
    return rows


def read_tsv(path, mode='auto'):
    """Keep legacy comments outside records. Let csv handle quoted physical continuations."""
    if mode not in ('auto', 'quoted', 'plain', 'legacy'):
        raise ValueError('Unknown TSV input mode: ' + mode)
    with Path(path).open(encoding='utf-8-sig', newline='') as handle:
        lines = list(handle)
    rows = []
    pos = 0
    # Reading physical lines separately keeps U+2028 and bare CRs inside cells intact.
    # The cursor is shared with the reader, so logical rows never swallow a comment
    # or a blank line from inside a quoted paragraph.
    it = iter(lines)
    prior_limit = csv.field_size_limit()
    try:
        csv.field_size_limit(max(prior_limit, sum(map(len, lines))))
        reader = csv.reader(it, delimiter='\t', strict=True)
        quoted_header = False
        while pos < len(lines):
            raw = lines[pos].rstrip('\r\n')
            trimmed = raw.strip()
            if '\t' not in raw and (not trimmed or trimmed == '#' or trimmed.startswith('# ')):
                next(it)
                pos += 1
                continue
            if mode in ('plain', 'legacy'):
                next(it)
                pos += 1
                if mode == 'legacy' and not trimmed:
                    continue
                fields = raw.split('\t')
                rows.append([x.strip() for x in fields] if mode == 'legacy' else fields)
                continue
            prior = reader.line_num
            try:
                fields = next(reader)
            except csv.Error as exc:
                raise ValueError(f'Invalid quoted TSV at line {pos+1}: {exc}. Use JSON for exact text or --format plain for literal one-line data.') from exc
            size = reader.line_num - prior
            pos += size
            if not rows:
                quoted_header = raw.startswith('"')
            # A simple TSV caption may itself be a quoted line of dialogue.
            # Preserve literal quote marks if the row has no structured quoting.
            if (mode == 'auto' and not quoted_header and size == 1 and '""' not in raw
                    and raw.count('\t') + 1 == len(fields)):
                fields = raw.split('\t')
            rows.append(fields)
    finally:
        csv.field_size_limit(prior_limit)
    return check_rows(rows)


def read_input(path, mode='auto'):
    path = Path(path)
    if mode == 'json' or (mode == 'auto' and path.suffix.lower() == '.json'):
        obj = json.loads(path.read_text(encoding='utf-8-sig'))
        if isinstance(obj, list):
            return [(DEFAULT_SHEET, check_rows(obj))]
        if not isinstance(obj, dict) or set(obj) != {'sheets'} or not isinstance(obj['sheets'], list) or not obj['sheets']:
            raise ValueError('Expected a rows array or an object with nonempty sheets.')
        sheets = []
        for sheet in obj['sheets']:
            if not isinstance(sheet, dict) or set(sheet) != {'name', 'rows'} or not isinstance(sheet['name'], str):
                raise ValueError('Each sheet requires a name and rows.')
            sheets.append((sheet['name'], check_rows(sheet['rows'])))
        return sheets
    return [(DEFAULT_SHEET, read_tsv(path, mode))]


def export(write_checked, label, argv=None):
    parser = argparse.ArgumentParser(description='Convert UTF-8 TSV or JSON text tables to ' + label + '.')
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--format', choices=['auto', 'json', 'quoted', 'plain', 'legacy'], default='auto',
                        help='auto uses .json, otherwise TSV. quoted uses double-quote escaping. plain keeps literal quotes. legacy trims simple rows.')
    args = parser.parse_args(argv)
    source, dest = args.input, args.output
    if not source.is_file():
        raise ValueError(f'Input file not found: {source}')
    if dest.exists() and source.samefile(dest):
        raise ValueError('Input and output must be different files.')
    sheets = read_input(source, args.format)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        staged = Path(temp) / ('table.' + label.lower())
        write_checked(sheets, staged)
        staged.replace(dest)
    count = sum(len(rows) - 1 for _, rows in sheets)
    print(f'Wrote {count} data rows to {dest}')
    return 0
