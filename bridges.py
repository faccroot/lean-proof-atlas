"""Counterexamples to treating a different obfuscated name as a failed recovery."""
import csv,json,collections,hashlib
from pathlib import Path
from decode import db,scan
from cross import loads
cases=[('abc','11','w403962.w233010.w619976.w702102'),('erh','zeros','w883580.v602443.w601343')]
def collect():
    L,R=(json.loads(Path(tag+'.types').read_text()) for tag,p,n in cases)
    FL,FR=collections.Counter(L.values()),collections.Counter(R.values())
    records=[r for r in csv.DictReader(open('refinement.tsv'),delimiter='\t') if r['abc']!=r['erh'] and L[r['abc']]==R[r['erh']]]
    for r in records:
        h=L[r['abc']];r['type_sha256']=h;r['abc_multiplicity']=FL[h];r['erh_multiplicity']=FR[h]
    assert any(r['abc']==cases[0][-1] and r['erh']==cases[1][-1] for r in records)
    paths={}
    for tag,p,n in cases:
        G={name:v for name,kind,t,v in map(loads,open(tag+'.graph','rb'))}
        parent={next(iter(G)):None};todo=collections.deque(parent)
        while todo:
            i=todo.popleft()
            for j in G[i]:
                if j not in parent:parent[j]=i;todo.append(j)
        def path(dest):
            out=[]
            while dest is not None:out.append(dest);dest=parent[dest]
            return out[::-1]
        paths[tag]={x:path(x) for x in (n,'w357961.v622112.step','w357961.w696420')}
        wanted={r[tag] for r in records};loc=collections.defaultdict(list)
        for m,s,sh in db.execute('select m,s,h from src where p=? order by m',(p,)):
            for name,kind,body in scan(s):
                if name in wanted:
                    loc[name].append({'module':m,'sha256':sh})
        for r in records:r[tag+'_source']=loc[r[tag]]
    Path('different_names.json').write_text(json.dumps({'pairs':records,'value_only_paths':paths},indent=2))
    for r in records:print(r['abc'],r['erh'],r['abc_multiplicity'],r['erh_multiplicity'],[z['module'] for z in r['abc_source']],[z['module'] for z in r['erh_source']])
    print(paths)
if __name__=='__main__':collect()
