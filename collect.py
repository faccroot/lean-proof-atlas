"""Regenerate the public source index. The two pinned GitHub projects are read as data."""
from pathlib import Path
import json, csv, re, hashlib, collections, urllib.request, concurrent.futures, argparse
MIRROR='Deicyde/alpoge-dec14'
MR='e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92'
EDITION='1337isnot1337/alpoge-lean-deobfuscated'
ER='d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1'
def remote(repo,ref,path):
    return urllib.request.urlopen(f'https://raw.githubusercontent.com/{repo}/{ref}/{path}',timeout=60).read().decode()
def read_table(s):
    return list(csv.DictReader(s.splitlines(),delimiter='\t'))
def write(file,rows):
    with open(file,'w',encoding='utf8',newline='') as f:
        d=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        d.writeheader();d.writerows(rows)
def generate(local=None):
    targets=json.loads(Path('proofs.json').read_text())['statements']
    if local:
        bodies={r['path']:r['body'] for r in map(json.loads,(local/'wrappers.ndjson').read_text().splitlines())}
        prior=(local/'cinna_names.tsv').read_text()
        guide=(local/'cinna_entry.md').read_text()
    else:
        paths=['Arithmetic/'+t['project']+'/src/'+t['module'].replace('.','/')+'.lean' for ts in targets.values() for t in ts]
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            bodies=dict(zip(paths,pool.map(lambda p:remote(MIRROR,MR,p),paths)))
        prior=remote(EDITION,ER,'data/names.tsv')
        guide=remote(EDITION,ER,'EntryPoints/README.md')
    older={(r['project'],r['public'],r['internal']) for r in read_table(prior)}
    guides={(p,m):url for url,p,m in re.findall(r'\]\((project-[^)]*?\.lean)\)\s*\|\s*(project-\S+)\s*\|\s*`(Statements\.\w+)`',guide)}
    observed=collections.Counter()
    rows=[];roots=[]
    for s,ts in targets.items():
        for t in ts:
            p=t['project'];m=t['module']
            path='Arithmetic/'+p+'/src/'+m.replace('.','/')+'.lean'
            source=bodies[path]
            digest=hashlib.sha256(source.encode()).hexdigest()
            url=f'https://github.com/{MIRROR}/blob/{MR}/{path}'
            guide_url=f'https://github.com/{EDITION}/blob/{ER}/EntryPoints/'+guides[p,m]
            for b in t['bindings']:
                n=b['theorem']
                markers=re.findall(r"(?m)^theorem\s+([\w.']+)",source)
                matches=[a for a in markers if a==n or a==n.split('.')[-1]]
                assert len(matches)==1,(n,matches)
                line=1+source[:source.index('theorem '+matches[0])].count('\n')
                roots.append(dict(statement=s,project=p,module=m,theorem=n,proposition=b['proves'],source=url+'#L'+str(line),source_sha256=digest,edition=guide_url))
            for v in re.finditer(r"@([\w.']+)\s*=\s*@_root_\.([\w.']+)",source):
                u,n=v.groups();key=(p,u,n)
                observed[key]+=1
                line=1+source[:v.start()].count('\n')
                rows.append(dict(statement=s,project=p,wrapper=m.split('.')[1]+'.lean',line=line,public=u,internal=n,in_names_tsv=int(key in older),source=url+'#L'+str(line)))
    expected=collections.Counter(('project-'+r['project'],r['public'],r['target']) for r in read_table(Path('evidence/interface.tsv').read_text()))
    assert observed==expected
    assert older<=set(expected)
    assert len(roots)==59 and len(guides)==56
    write('evidence/roots.tsv',roots)
    write('evidence/anchors.tsv',rows)
    delta=[r for r in rows if not r['in_names_tsv']]
    write('evidence/edition_delta.tsv',[{k:r[k] for k in ('project','wrapper','line','public','internal')} for r in delta])
    print(len(observed),'distinct keys,',len(older),'in the pinned reading index,',len(set(observed)-older),'additional keys across',len(delta),'occurrences')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--local',type=Path,help='optional local input cache')
    generate(parser.parse_args().local)
