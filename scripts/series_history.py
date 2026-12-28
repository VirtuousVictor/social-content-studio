#!/usr/bin/env python3
"""Read one local social index. Select comparable records, never write or follow source links."""
from __future__ import annotations
import argparse
from datetime import date, timedelta
import json
from pathlib import Path
import sys
import unicodedata

# Only editorial fields are returned. Paths, contact details and unrelated project metadata stay out.
KEYS = ('id', 'episode', 'series', 'market', 'slot', 'placement', 'format', 'topic',
        'question', 'feature', 'proof', 'hook', 'obstacle', 'choice', 'outcome', 'layout',
        'revision', 'latest_revision', 'status', 'delivered_date', 'actual_publish_date')
SEARCH = ('topic', 'feature', 'question', 'proof', 'hook', 'obstacle', 'choice', 'outcome')
INACTIVE = {'rejected', 'withdrawn', 'cancelled', 'canceled', 'superseded', 'archived-draft'}


def norm(value):
    return unicodedata.normalize('NFKC', str(value or '')).strip().casefold()


def day(value):
    if not isinstance(value, str):
        raise ValueError('Use YYYY-MM-DD for a local publication date.')
    result = date.fromisoformat(value)
    if result.isoformat() != value:
        raise ValueError('Use YYYY-MM-DD for a local publication date.')
    return result


def identity(record, root, field):
    value = record[field] if field in record else root.get(field, '')
    if value is None:
        return ''
    if not isinstance(value, str):
        raise ValueError('Use a text value for ' + field + '.')
    return value


def date_is_unclear(record, key):
    raw = record.get(key)
    if raw is None or raw == '':
        return False
    try:
        day(raw)
    except ValueError:
        return True
    return False


def state(record):
    status = norm(record.get('status'))
    if status in INACTIVE:
        return 'inactive'
    if date_is_unclear(record, 'actual_publish_date'):
        return 'check publication'
    if record.get('published') is not None and not isinstance(record['published'], bool):
        return 'check publication'
    if record.get('published') is False and (record.get('actual_publish_date') or status == 'published'):
        return 'check publication'
    if status in ('draft', 'planned', 'scheduled', 'unpublished') and (
            record.get('published') is True or record.get('actual_publish_date')):
        return 'check publication'
    if record.get('published') is True or record.get('actual_publish_date') or status == 'published':
        return 'published'
    if date_is_unclear(record, 'delivered_date'):
        return 'check delivery'
    if record.get('delivered_date') or record.get('copy_delivered') is True or status == 'delivered':
        return 'delivered'
    if status in ('planned', 'scheduled', 'draft', 'approved'):
        return status
    return 'unverified'


def select(data, *, brand, on, series=None, market=None, slot=None, match=(), recent=7, related=False):
    """Use the supplied local calendar date. No inferred publication or semantic similarity score."""
    if not isinstance(data, dict):
        raise ValueError('Expected one JSON object with an identifiable brand and records.')
    keys = [k for k in ('entries', 'deliveries', 'episodes') if k in data]
    if len(keys) != 1 or not isinstance(data[keys[0]], list):
        raise ValueError('Choose one array named entries, deliveries or episodes.')
    if not norm(brand) or recent < 0:
        raise ValueError('Provide a brand and a nonnegative recent count.')
    if any(v is not None and not norm(v) for v in (market, slot, series)):
        raise ValueError('Scope filters cannot be empty.')
    on = day(on)
    monday = on - timedelta(days=on.weekday())
    terms = [norm(x) for x in match if norm(x)]
    if related and (not series or not terms):
        raise ValueError('Cross-series comparison needs --series and at least one --match term.')
    result = dict(on=on.isoformat(), brand=brand, series=series, market=market, slot=slot,
                  terms=terms, same_slot=[], week=[], recent=[], matches=[], other_series=[],
                  skipped={'out_of_scope': 0, 'inactive': 0, 'undated': 0})
    keep = []
    active_series, active_markets = set(), set()
    for row in data[keys[0]]:
        if not isinstance(row, dict):
            raise ValueError('Each entry must be a JSON object.')
        row_brand = norm(identity(row, data, 'brand'))
        row_market = norm(identity(row, data, 'market'))
        row_series = norm(identity(row, data, 'series'))
        if row_brand != norm(brand) or (market and row_market != norm(market)):
            result['skipped']['out_of_scope'] += 1
            continue
        cross = bool(series and row_series != norm(series))
        if cross and (not related or not row_series):
            result['skipped']['out_of_scope'] += 1
            continue
        status = state(row)
        if status == 'inactive':
            result['skipped']['inactive'] += 1
            continue
        if not cross:
            active_series.add(row_series)
        active_markets.add(row_market)
        when = row.get('planned_publish_date') or row.get('date')
        try:
            dt = day(when)
        except ValueError:
            dt = None
            result['skipped']['undated'] += 1
        item = {k: row[k] for k in KEYS if k in row and isinstance(row[k], (str, int, float, bool))}
        item.update({k: identity(row, data, k) for k in ('market', 'series') if identity(row, data, k)})
        item.update(date=dt.isoformat() if dt else None, record_state=status)
        evidence = ' '.join(norm(row.get(k)) for k in SEARCH if isinstance(row.get(k), str))
        hit = any(term in evidence for term in terms)
        if cross:
            if hit:
                result['other_series'].append(item)
            continue
        if hit:
            result['matches'].append(item)
        if dt == on and (not slot or norm(row.get('slot')) == norm(slot)):
            result['same_slot'].append(item)
        if dt and 0 <= (dt - monday).days < 7:
            result['week'].append(item)
        if dt and dt < on and status in ('published', 'delivered'):
            keep.append(item)
    if not market and len(active_markets) > 1:
        raise ValueError('This index spans markets. Specify --market or provide one confirmed market slice.')
    if not series and len(active_series) > 1:
        raise ValueError('This index spans series. Specify --series or provide one confirmed series slice.')
    result['recent'] = sorted(keep, key=lambda x: x['date'], reverse=True)[:recent]
    for key in ('week', 'same_slot', 'matches', 'other_series'):
        result[key].sort(key=lambda x: x['date'] or '9999-12-31')
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('index', type=Path, help='a local UTF-8 JSON index')
    parser.add_argument('--brand', required=True)
    parser.add_argument('--on', required=True, help='intended local date YYYY-MM-DD')
    parser.add_argument('--series')
    parser.add_argument('--market')
    parser.add_argument('--slot')
    parser.add_argument('--match', action='append', default=[], help='literal feature, question, hook or consequence phrase. Repeat for aliases')
    parser.add_argument('--recent', type=int, default=7, help='number of earlier delivered or published rows')
    parser.add_argument('--related', action='store_true', help='include matching other series as comparison only')
    args = vars(parser.parse_args(argv))
    path = args.pop('index')
    if not path.is_file():
        raise ValueError('Index file not found.')
    print(json.dumps(select(json.loads(path.read_text(encoding='utf-8-sig')), **args), indent=2, ensure_ascii=False))


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit('Series selection failed: ' + str(exc))
