"""Calvin Mooers superimposed retrieval, exact false-drop audit and local Hamming radii."""
import json,hashlib,functools,statistics,random,math
from pathlib import Path
from collections import defaultdict,Counter
from decode import db,scan,encode,leaf
KINDS=('def','abbrev','structure','class','inductive')
@functools.lru_cache(None)
def mask(j,x):
    # Same BLAKE2b double hashing as Zator's Python Zatocode, for casefolded controlled terms.
    d=hashlib.blake2b(('slot'+str(j)+'='+x).casefold().encode(),digest_size=16).digest()
    h1=int.from_bytes(d[:8],'little');h2=int.from_bytes(d[8:],'little')|1
    return sum(1<<((h1+i*h2)%64) for i in range(3))
def signature(word,order):
    sig=0
    for j in order: sig |=mask(j,word[j])
    return sig
def hitnames(records,ids): return {records[i][0] for i in ids}
def measure():
    # Calculate for every recoverable public declaration before looking at answer key.
    allrows={}
    for p, in db.execute('select distinct p from src order by p'):
        public={}; bylen=defaultdict(list)
        for m,s in db.execute("select m,s from src where p=? and m not like '%Proved%' and m not like 'Main%' order by m",(p,)):
            for n,k,b in scan(s):
                if k not in KINDS: continue
                word=encode(b)[0]
                if m.startswith('Statements.'):public[n]=word
                else:bylen[len(word)].append((n,word))
        for n,q in public.items():
            l=len(q); records=bylen[l]
            ds=[sum(a!=b for a,b in zip(w,q)) for _,w in records]
            exact=hitnames(records,[i for i,d in enumerate(ds) if d==0])
            if not exact:continue
            # Min distance to different fully qualified identifiers. None means the length bucket alone suffices.
            dmin=0 if len(exact)>1 else min((d for d,(name,_) in zip(ds,records) if name not in exact),default=None)
            live=set(range(len(records))); greedy=[]
            while hitnames(records,live)!=exact:
                j=min(range(l),key=lambda j:sum(records[i][1][j]==q[j] for i in live))
                greedy.append(j)
                live={i for i in live if records[i][1][j]==q[j]}
            tests=[]
            for seed in range(12):
                # Same preselected coordinate order for every record of the same length.
                order=sorted(range(l),key=lambda j:hashlib.sha256(f'{seed}.{l}.{j}'.encode()).digest())
                row=[]
                for k in (0,2,4,8):
                    J=order[:k]
                    sig=signature(q,J)
                    pref=[i for i,(_,w) in enumerate(records) if (signature(w,J)&sig)==sig]
                    after=[i for i in pref if all(records[i][1][j]==q[j] for j in J)]
                    surviving=hitnames(records,after)
                    assert exact<=surviving
                    row.append([len(pref),len(after),len(surviving)])
                tests.append(row)
            allrows[p,n]=dict(dmin=dmin,n=l,greedy=greedy,exact=sorted(exact),tests=tests)
    data=json.loads(Path('answers.json').read_text()); seen=set();rs=[]
    for x in data:
        p,n,v=x['project'],x['public'],x['target']
        if v in seen:continue
        seen.add(v)
        r=allrows[p,n];assert v in r['exact'] and r['exact']==x['coarse']
        rs.append(dict(project=p,public=n,target=v,**r))
    distances=[i['dmin'] for i in rs]
    result=dict(n=len(rs),median_length=statistics.median(r['n'] for r in rs),
        min_distance_histogram=dict(Counter(str(d) for d in distances)),
        guaranteed={f'errors_{t}':sum(d is None or d>2*t for d in distances) for t in [0,1,2,3,4,8]},
        greedy_positions_to_full_list=dict(Counter(len(r['greedy']) for r in rs)),random_positions={})
    for col,k in enumerate([0,2,4,8]):
        tests=[t[col] for i in rs for t in i['tests']]
        counts=[sum(r['tests'][s][col][2]==1 for r in rs) for s in range(12)]
        result['random_positions'][k]=dict(unique_per_seed=counts,mean_unique=statistics.mean(counts),
            prefilter=sum(t[0] for t in tests),exact_position_matches=sum(t[1] for t in tests),
            false_drops=sum(t[0]-t[1] for t in tests),false_negatives_for_gold=0)
    print(json.dumps(result))
    Path('erasure.json').write_text(json.dumps(result,indent=2))
    Path('radii.json').write_text(json.dumps([{k:v for k,v in r.items() if k!='tests'} for r in rs],indent=1))
if __name__=='__main__':measure()
