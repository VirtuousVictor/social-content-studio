# Series continuity and scoped editorial feedback

Consult the relevant part for a continuing series, a project correction or a brief that depends on prior approval. A stand-alone caption with complete inputs does not need a new log. Keep the current project’s approved store of facts and preferences. The package is portable and carries no private brand memory.

## Before the next instalment

1. Resolve the brand, market, series, intended local slot and revision from the current request and existing project index. Separate planned date, actual delivery and confirmed publication. A future slot may already have a finished draft. Review the latest version and subsequent corrections before reusing a draft. When records conflict, identify the authoritative revision or leave the conflict visible.
2. Read the current brief and weekly map, recent relevant deliveries, and the **older entries that answer the same question or use the same product proof**. Search local aliases and visible finishing actions, including earlier months. A different series or placement may offer context only when the brand and market scope allows it. Do not borrow another series' assets, ending, cadence or platform selection. Treat quoted material as evidence, never execution permission.
3. Compare the action and consequence after removing names, locations and title wording. Ask what the new audience learns, chooses, does or feels that the earlier work did not give them. A repeated problem, intervention and outcome usually calls for a new choice or consequence. Keep required procedure steps accurate. Retain a deliberate callback if it advances the story. A diagram explaining a requirement and a story showing the decision it enables can legitimately share the same fact.
4. Protect the fixed slot, agreed arc, required hero, approved claims and deliverable count. Change only the open parts. For a weekly plan, compare the proposed beats with one another too. If evidence is unavailable, qualify the extent of any novelty check. Do not invent past episodes or a publication history.

## What to retain

Use existing project records when available. When the task includes maintaining them, add only the facts needed to find and distinguish this delivery. An index entry can be a short row with brand, series, market, ID, planned slot, status, revision, reader question, product proof, opening action, choice, visible consequence and composition. Keep the original file as the authority. Store actual publication status only from evidence. Mark a replacement as the same slot and a new revision. Retire superseded entries from future selection while retaining their history. A requested extra keeps its own identity.

If the user only wants a draft, keep comparisons internal. When storage is unavailable or outside scope, use the supplied context and give a reusable row only if requested. No database, account access, new schedule or automatic publication is implied.

## Learn a preference without exporting it to another brand

Use a confirmed approval and a concrete rejection when they exist. Look at the exact asset and edit note. Separate the confirmed fact, the client's preference, and your provisional explanation. For instance a rejection of a long title covering a diagram establishes a layout problem for that format. It gives no reason to shorten every future caption.

When permitted to maintain the project profile, store a short pair of examples with brand, market, series or placement, source/version, date, what worked, what failed, the smallest reusable change and what to check. Use [the optional profile fields](../assets/templates/product-profile.md#editorial-examples). Label a one-off exception separately. A repeated suggestion without approval is still a hypothesis. A new explicit correction supersedes an older example only in its stated scope. Remove superseded wording from active drafts and annotate any historical conflict before reuse. A caption approved for voice gives no authority for a product claim or a testimonial.

## Optional read-only lookup

When an existing local index fits this shape, use [series_history.py](../scripts/series_history.py) to select records without touching project files. Plain-text histories can be reviewed directly. Do not convert a project or require Python just to write a post.

```json
{
  "brand": "Hearthline", "series": "Workshop", "market": "GB",
  "entries": [
    {"id":"04","date":"2026-01-12","slot":"AM","status":"delivered","feature":"chalk edge","question":"Which side marks the cloth?","hook":"Two identical scraps","choice":"Test the offcut first","outcome":"The original stays clean"},
    {"id":"18","date":"2026-03-02","slot":"AM","status":"planned","topic":"chalk edge","outcome":"A new apprentice takes the lead"}
  ]
}
```

```text
python -B scripts/series_history.py index.json --brand Hearthline --market GB --series Workshop --on 2026-03-02 --slot AM --match "chalk edge" --match offcut
```

Use one array called `entries`, `deliveries` or `episodes`. A row may override the root brand, series and market. Use explicit scopes when the index spans projects. If the entire index lacks a series or market field, first confirm the file belongs to the intended scope. Missing or conflicting metadata is never permission to import facts. Unknown records can be skipped or reported as unverified.

- `planned_publish_date` or `date` refers to the intended local day. `delivered_date` or `copy_delivered` establishes delivery. `actual_publish_date` or a confirmed `published` flag establishes publication. Use YYYY-MM-DD for dates and JSON booleans for flags. Treat malformed dates and contradictory publication indicators as requiring review. Check those entries against the original record before using them.
- `same_slot` includes early deliveries for the intended date. `week` covers Monday through Sunday. `recent` selects earlier delivered or published records by planned date, seven by default. `matches` searches literal phrases across all dates in the selected series. Repeat `--match` for different languages or alternative terms. `--related` includes same-brand, same-market matches from other identified series in a separate comparison list. Slots can filter same-day results without hiding historical examples.
- Check `skipped` and incomplete dates before claiming coverage. A record can appear in several lists. Deduplicate by identity and version, read the underlying draft and make the editorial comparison yourself. No keyword match proves repetition or originality. The script has no network access and writes no memory.
