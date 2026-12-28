#!/usr/bin/env python3
"""Read-only offline verification for both source editions, using only the installed package."""
from __future__ import annotations
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
MODULE = re.compile(r'^<a id="(src-[^"]+)"></a>\n\n## `([^`]+)`\n\n', re.M)
HEADER = re.compile(r'^### Original Skill metadata \(reference only\)\n\n```yaml\n(.*?)\n```\n+', re.S)
LINK = re.compile(r'!?\[([^\]\n]*)\]\((<[^>]+>|[^)\s]+)(?:\s+["\'][^)]*["\'])?\)')
FENCE = re.compile(r'^\s*(`{3,}|~{3,})')


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def same(data, row):
    return len(data) == row['bytes'] and digest(data) == row['sha256']


def read_json(path):
    return json.loads(path.read_bytes())


def path_in(root, relative):
    target = (root / relative).resolve()
    check(root.resolve() in target.parents, 'Outside the skill folder: ' + relative)
    return target


def unfold(name, section, row, paths):
    """Reverse the original consolidation's metadata, anchor and heading edits in memory."""
    check(digest(section.encode()) == row['section_sha256'], name + ' section differs')
    header = ''
    if name.endswith('/SKILL.md'):
        match = HEADER.match(section)
        check(match and digest(match[1].encode()) == row['source_frontmatter_sha256_lf'], name + ' header differs')
        header = match[1] + '\n\n'
        section = section[match.end():]

    def local_link(m):
        target = m[2]
        if not target.startswith('#src-'):
            return m[0]
        anchor, _, fragment = target[1:].partition('#')
        if anchor not in paths:
            return m[0]
        relative = posixpath.relpath(paths[anchor], posixpath.dirname(name))
        return '[' + m[1] + '](' + relative + ('#' + fragment if fragment else '') + ')'

    lines, fence = [], ''
    for line in section.splitlines():
        match = FENCE.match(line)
        if match:
            if not fence:
                fence = match[1]
            elif match[1].startswith(fence) and not line[match.end():].strip():
                fence = ''
        elif not fence and re.match(r'^#{2,6}\s', line):
            line = line[1:]
        lines.append(LINK.sub(local_link, line))
    body = (header + '\n'.join(lines)).strip()
    # Only encoding and terminal line endings vary. A full raw-byte match is required.
    for prefix in ('', '\ufeff'):
        for ending in ('\n', '', '\n\n', '\n\n\n'):
            for newline in ('\n', '\r\n'):
                raw = (prefix + body + ending).replace('\n', newline).encode()
                if same(raw, row):
                    return raw
    raise ValueError(name + ' does not reconstruct to the original bytes')


def originals(root):
    refs = root / 'references'
    ledger = read_json(refs / 'source-fingerprints.json')
    source = (refs / 'complete-professional-source-library.md').read_text(encoding='utf-8-sig')
    extra = read_json(refs / 'source-auxiliary-records.json')['records']
    marks = list(MODULE.finditer(source))
    sections, paths = {}, {}
    for j, mark in enumerate(marks):
        end = marks[j + 1].start() if j + 1 < len(marks) else len(source)
        section = source[mark.end():end].strip()
        check(section.endswith('\n---'), 'Missing source terminator ' + mark[2])
        sections[mark[2]] = section[:-3].strip()
        paths[mark[1]] = mark[2]
    rows = ledger['files']
    check(len(marks) == len(paths) == len(sections) == ledger['source_markdown_files'] == 54, 'Expected 54 original documents')
    check(len(rows) == ledger['files_total'] == 71, 'Expected 71 original sources')
    check(set(sections) == {r['source'] for r in rows if r['source'].endswith('.md')}, 'Markdown inventory')
    check(set(extra) == {r['json_record'] for r in rows if 'json_record' in r}, 'Auxiliary inventory')
    out = {}
    for row in rows:
        name = row['source']
        check(name not in out, 'Duplicate ' + name)
        check(path_in(root, row['package_file']).is_file(), 'Missing resource for ' + name)
        if 'integrated_method' in row:
            check(path_in(root, row['integrated_method']).is_file(), 'Missing manual for ' + name)
        if name in sections:
            check(paths[row['anchor']] == name, 'Anchor mismatch ' + name)
            data = unfold(name, sections[name], row, paths)
        elif 'json_record' in row:
            data = extra[row['json_record']]['utf8'].encode()
        else:
            data = path_in(root, row['package_file']).read_bytes()
        check(same(data, row), name + ' differs')
        out[name] = data
    check(sum(map(len, out.values())) == ledger['source_bytes_total'], 'Original byte count')
    check(len(ledger['scope']) == 13 and set(ledger['scope']) == {n.split('/')[0] for n in out}, 'Specialist scope changed')
    check(sum(k.endswith('/SKILL.md') for k in out) == 13, 'Source header count')
    return out


def revised(root, base):
    refs = root / 'references'
    index = read_json(refs / 'source-editions.json')
    raw = (refs / 'source-revisions.md').read_bytes()
    out, kinds = {}, Counter()
    for row in index['files']:
        name, kind = row['source'], row['edition']
        check(name not in out, 'Duplicate ' + name)
        kinds[kind] += 1
        if kind == 'unchanged':
            data = base[name]
        else:
            check(kind == ('revised' if name in base else 'new'), 'Invalid edition: ' + name)
            anchor = row['location'].removeprefix('#')
            mark = ('<a id="' + anchor + '"></a>\n\n## `' + name + '`\n\n~~~~~~~~~~markdown\n').encode()
            check(raw.count(mark) == 1, 'Expected one full body: ' + name)
            start = raw.index(mark) + len(mark)
            stop = start + row['bytes']
            check(raw[stop:].startswith(b'\n~~~~~~~~~~\n'), 'Missing full-text boundary: ' + name)
            data = raw[start:stop]
        check(same(data, row), 'Revised document differs: ' + name)
        out[name] = data
    check(kinds == Counter(unchanged=46, revised=25, new=13), 'Unexpected source counts')
    check(len(out) == index['source_count'] == 84 and set(base) <= set(out), 'Incomplete second edition')
    check(sum(map(len, out.values())) == index['source_bytes'], 'Edition byte count')
    return out


def verify(root=ROOT):
    root = Path(root).resolve()
    entries = [p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name.lower() == 'skill.md' and '.git' not in p.parts]
    check(entries == ['SKILL.md'], 'Expected just the root SKILL.md')
    base = originals(root)
    latest = revised(root, base)
    return {'active_entrypoints': 1, 'source_families': 13, 'original_files': len(base),
            'original_bytes': sum(map(len, base.values())), 'original_markdown': 54,
            'current_snapshot_files': len(latest), 'current_snapshot_bytes': sum(map(len, latest.values())),
            'shared_files': sum(base.get(k) == data for k, data in latest.items()),
            'revised_or_new_full_texts': sum(base.get(k) != data for k, data in latest.items())}


if __name__ == '__main__':
    try:
        print(json.dumps(verify(), indent=2))
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit('Source verification failed: ' + str(error))
