"""Regenerate the provenance tables using two pinned GitHub snapshots as data."""
if not __debug__:
    raise RuntimeError('Run without -O to keep the integrity checks enabled')
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import argparse
import csv
import hashlib
import json
import re
import urllib.request

MIRROR = 'Deicyde/alpoge-dec14'
MR = 'e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92'
EDITION = '1337isnot1337/alpoge-lean-deobfuscated'
ER = 'd157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1'


def remote(repo, ref, path):
    url = f'https://raw.githubusercontent.com/{repo}/{ref}/{path}'
    with urllib.request.urlopen(url, timeout=60) as f:
        return f.read().decode()


def read_table(s):
    return list(csv.DictReader(s.splitlines(), delimiter='\t'))


def write(file, rows):
    with open(file, 'w', encoding='utf8', newline='') as f:
        d = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        d.writeheader()
        d.writerows(rows)


def lean_path(project, module):
    return 'Arithmetic/' + project + '/src/' + module.replace('.', '/') + '.lean'


def url(path):
    return f'https://github.com/{MIRROR}/blob/{MR}/{path}'


def sha(source):
    return hashlib.sha256(source.encode()).hexdigest()


def inputs(targets, local):
    if local:
        def records(path):
            return map(json.loads, (local / path).read_text().splitlines())
        bodies = {r['path']: r['body'] for r in records('wrappers.ndjson')}
        bodies.update({lean_path(r['project'], 'Statements.' + r['statement']): r['body']
                       for r in records('statements.ndjson')})
        return bodies, (local / 'cinna_names.tsv').read_text(), (local / 'cinna_entry.md').read_text()
    paths = sorted({lean_path(t['project'], m) for s, ts in targets.items() for t in ts
                    for m in [t['module'], 'Statements.' + s]})
    with ThreadPoolExecutor(3) as pool:
        bodies = dict(zip(paths, pool.map(lambda p: remote(MIRROR, MR, p), paths)))
    return bodies, remote(EDITION, ER, 'data/names.tsv'), remote(EDITION, ER, 'EntryPoints/README.md')


def signature_line(source, name, proposition):
    # Restricted to the top-level theorem headers in this particular snapshot.
    matches = []
    for m in re.finditer(r"(?m)^theorem\s+([\w.']+)\s*:\s*([^:]+?)\s*:=", source):
        if m[1] == name or m[1] == name.split('.')[-1]:
            if m[1] != name:
                scope = name.rsplit('.', 1)[0]
                assert 'namespace ' + scope + '\n' in source[:m.start()]
            assert ' '.join(m[2].split()) == proposition, name
            matches.append(1 + source.count('\n', 0, m.start()))
    assert len(matches) == 1, name
    return matches[0]


def statement_rows(targets, bodies):
    definitions = []
    for s, ts in targets.items():
        projects = sorted({t['project'] for t in ts})
        versions = {bodies[lean_path(p, 'Statements.' + s)] for p in projects}
        assert len(versions) == 1, s
        body = versions.pop()
        m, = list(re.finditer(r'(?m)^def Statement : Prop :=\s*([^\n]*(?:\n[ \t]+[^\n]*)*)', body))
        line = 1 + body.count('\n', 0, m.start())
        names = [b['proves'] for t in ts for b in t['bindings']]
        # Only decompose the 13 definitions without a direct .Statement theorem.
        if s + '.Statement' in names:
            parts = [s + '.Statement']
        else:
            parts = [s + '.' + x for x in ' '.join(m[1].split()).split(' ∧ ')]
            assert Counter(parts) == Counter(x for name in names for x in name.split(' ∧ ')), s
        for p in projects:
            path = lean_path(p, 'Statements.' + s)
            definitions.append(dict(statement=s, project=p, source=url(path) + '#L' + str(line),
                                    source_sha256=sha(body), ordered_goals=' ∧ '.join(parts)))
    return definitions


def symbol_lines(source):
    """Track explicitly named namespaces in these public definition files."""
    scope, lines = [], {}
    for i, line in enumerate(source.splitlines(), 1):
        if line.startswith('namespace '):
            scope.append(line.split()[1])
        elif line.startswith('end ') and scope and line.split()[1] == scope[-1]:
            scope.pop()
        else:
            m = re.match(r"^(?:(?:noncomputable|protected|private) )*(?:def|abbrev|structure|class|inductive) ([\w.']+)", line)
            if m:
                key = '.'.join(scope + [m[1]])
                assert key not in lines, key
                lines[key] = i
    return lines


def generate(local=None):
    targets = json.loads(Path('proofs.json').read_text())['statements']
    bodies, prior, guide = inputs(targets, local)
    definitions = statement_rows(targets, bodies)
    older = {(r['project'], r['public'], r['internal']) for r in read_table(prior)}
    guides = {(p, m): u for u, p, m in re.findall(
        r'\]\((project-[^)]*?\.lean)\)\s*\|\s*(project-\S+)\s*\|\s*`(Statements\.\w+)`', guide)}
    observed = Counter()
    rows, roots = [], []
    for s, ts in targets.items():
        for t in ts:
            p, m = t['project'], t['module']
            path = lean_path(p, m)
            source = bodies[path]
            public_path = lean_path(p, 'Statements.' + s)
            lines = symbol_lines(bodies[public_path])
            guide_url = f'https://github.com/{EDITION}/blob/{ER}/EntryPoints/' + guides[p, m]
            for b in t['bindings']:
                n = b['theorem']
                line = signature_line(source, n, b['proves'])
                roots.append(dict(statement=s, project=p, module=m, theorem=n, proposition=b['proves'],
                                  source=url(path) + '#L' + str(line), source_sha256=sha(source), edition=guide_url))
            for v in re.finditer(r"@([\w.']+)\s*=\s*@_root_\.([\w.']+)", source):
                u, n = v.groups()
                key = (p, u, n)
                observed[key] += 1
                line = 1 + source.count('\n', 0, v.start())
                rows.append(dict(statement=s, project=p, wrapper=m.split('.')[1] + '.lean', line=line,
                                 public=u, internal=n, in_names_tsv=int(key in older),
                                 source=url(path) + '#L' + str(line),
                                 definition=url(public_path) + '#L' + str(lines[u])))
    expected = Counter(('project-' + r['project'], r['public'], r['target'])
                       for r in read_table(Path('evidence/interface.tsv').read_text()))
    assert observed == expected and older <= set(expected)
    assert len(roots) == 59 and len(guides) == 56 and len(definitions) == 53
    write('evidence/definitions.tsv', definitions)
    write('evidence/roots.tsv', roots)
    write('evidence/anchors.tsv', rows)
    delta = [r for r in rows if not r['in_names_tsv']]
    write('evidence/edition_delta.tsv', [{k: r[k] for k in ('project', 'wrapper', 'line', 'public', 'internal')}
                                        for r in delta])
    print(len(observed), 'distinct keys,', len(older), 'in the pinned reading index,',
          len(set(observed) - older), 'additional keys across', len(delta), 'occurrences')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--local', type=Path, help='optional local input cache')
    generate(parser.parse_args().local)
