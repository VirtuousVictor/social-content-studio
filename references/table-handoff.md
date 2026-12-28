# Lossless table handoff

Use the two local Python entrypoints only for a requested table. Run them from the skill root with Python 3.10 or newer. The exporters use the standard library. Supply UTF-8 and keep the first row as the header.

## Exact text and multiple worksheets

Prefer an array of rows in a JSON file when preparing new data. Use strings, including empty strings for blank cells. This preserves spaces, tabs, line breaks, quotation marks, emojis, hashtags and leading zeroes. Keep IDs stable during revisions.

```json
[["id","channel","caption"],["A01","Instagram","\"Ready?\"\n\nLast box. 📦\n#MovingDay"]]
```

For an XLSX with multiple worksheets, give an object with a `sheets` array. Each item has `name` and `rows`. Names must be unique and valid Excel worksheet names. Respect the requested names, order, columns and language. A full production workbook may use the [three production worksheets](complete-brief-routing-and-concept-methods.md#templates-and-tools). A simple storyboard needs only the requested sheet.

```json
{"sheets":[{"name":"Shots","rows":[["ID","Action"],["01","Lift the box."]]},{"name":"Sound","rows":[["ID","Cue"],["01","Tape peels."]]}]}
```

```text
python -B scripts/make_content_tables.py posts.json posts.csv
python -B scripts/make_content_excel.py production.json production.xlsx
```

CSV exports one table at a time. Use text-only XLSX for literal cell types when opening in a spreadsheet application. CSV readers may interpret dates, leading zeroes or formula-like text. Source content is preserved, including any such prefixes.

## Existing TSV

```text
python -B scripts/make_content_tables.py input.tsv output.csv
python -B scripts/make_content_excel.py input.tsv output.xlsx --format quoted
```

- Auto mode recognizes a `.json` input and otherwise reads TSV. Use standard doubled quotes inside quoted TSV fields. Unquoted blank lines and single lines beginning with `# ` or equal to `#` outside records are comments. Hashtags like `#MovingDay` remain data.
- A single line of dialogue with ordinary enclosing quotation marks can be ambiguous. Auto mode keeps those quotes in a simple row with an unquoted header and no escaped quotes, quoted tabs or embedded newlines. Use `--format quoted` for a consistently escaped export. Use `--format plain` for literal one-line fields or `--format legacy` for the former trimming behaviour. For exact spaces, text starting with a comment marker or mixed quotation conventions prefer JSON.
- Verify the expected row count, IDs, header, cells, worksheets and line breaks against the approved draft. Both tools read their staged output back against the parsed input before replacing the destination. If an existing file must remain, choose a new path. Keep an original copy of user data when a format is ambiguous.
