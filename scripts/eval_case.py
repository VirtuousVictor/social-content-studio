#!/usr/bin/env python3
"""Print one offline trial prompt or follow-up, without the reviewer criteria."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent.parent / 'evals'
SUITES = {'S': 'social-content-cases.json', 'T': 'seedance-tvc-cases.json',
          'R': 'maintenance-cases.json', 'C': 'editorial-cases.json',
          'F': 'film-cases.json'}


def cases():
    for prefix, filename in SUITES.items():
        path = HERE / filename
        if prefix == 'C' and not path.is_file():
            continue
        data = json.loads(path.read_bytes())
        if data['skill_name'] != 'social-content-studio':
            raise ValueError('Unexpected suite target in ' + filename)
        for index, case in enumerate(data['evals'], 1):
            yield f'{prefix}{index:02d}', case


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case', nargs='?', help='case code, for example T07, or case id')
    parser.add_argument('--list', action='store_true', help='list case numbers and ids')
    parser.add_argument('--follow-up', action='store_true', help='return only the second user message')
    arg = parser.parse_args(argv)
    if arg.list:
        for code, item in cases():
            print(code, item['id'])
        return
    if not arg.case:
        parser.error('select a case or use --list')
    matches = [case for code, case in cases() if code == arg.case.upper() or case['id'] == arg.case]
    if len(matches) != 1:
        parser.error('case missing or ambiguous')
    key = 'follow_up' if arg.follow_up else 'prompt'
    message = matches[0].get(key)
    if not isinstance(message, str) or not message.strip():
        parser.error('no such message for this case')
    if not arg.follow_up and '$social-content-studio' not in message:
        message = '$social-content-studio\n' + message
    print(message)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    main()
