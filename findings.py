"""Independent type checks and short, labelled paths for the mathematical reconstructions."""
from collections import Counter,deque
from pathlib import Path
import json,csv,sqlite3
from cross import loads
def check():
    left,right=(json.loads(Path(k+'.types').read_text()) for k in ['abc','erh'])
    common=left.keys()&right.keys()
    equal={q for q in common if left[q]==right[q]}
    stats={'same_name':len(common),'same_name_equal_type_hash':len(equal)}
    for label in ('alignment','refinement'):
        M=list(csv.DictReader(open(label+'.tsv'),delimiter='\t'))
        keys=Counter((r['abc']==r['erh'],left[r['abc']]==right[r['erh']]) for r in M)
        stats[label]={str(k):v for k,v in keys.items()}
        stats[label+'_examples_equal_name_different_type']=[r['abc'] for r in M if r['abc']==r['erh'] and left[r['abc']]!=right[r['erh']]][:8]
    print(stats)
    Path('syntax.json').write_text(json.dumps(stats,indent=2))
def paths(tag):
    # Shortest paths for directed type and value edges. Each row specifies the incoming channel.
    G={n:(k,t,v) for n,k,t,v in map(loads,open(tag+'.graph','rb'))}
    root=next(iter(G));parent={root:(None,None)}
    Q=deque([root])
    while Q:
        n=Q.popleft()
        for lab,edges in zip(('body','type'),G[n][1:][::-1]):
            for d in edges:
                if d not in parent:parent[d]=(n,lab);Q.append(d)
    assert len(parent)==len(G)
    targets=['w357961.v622112.step','Real.binEntropy','w357961.w322504.w553964',
             'w357961.w748890.w978364','w357961.v622112','w357961.v746865']
    if tag=='erh':
        targets+=['w883580.w085564','w883580.w979540','w883580.w536640','w883580.w238839','w883580.w761053','w883580.w873176','w883580.w155627','w920300.w230043','w883580.w697485','w883580.w937773']
    else:
        targets+=['w439130.w564828.w252312','w439130.w873140.w070138','w439130.w873140.w489035',
                  'w439130.w564828.w590723','w439130.w564828.w925023','w351061.w773498','w351061.w704086']
    out={}
    for dest in targets:
        if dest not in parent: print('missing',tag,dest);continue
        path=[];i=dest
        while i is not None:
            prev,lab=parent[i];path.append([lab,i]);i=prev
        out[dest]=path[::-1]
    direct_users=[n for n,(_,t,v) in G.items() if 'w357961.v622112.step' in v]
    print(tag,'step body users',direct_users[:8])
    print(tag,'step',out.get(targets[0]))
    Path(tag+'_paths.json').write_text(json.dumps(dict(paths=out,step_body_users=direct_users),indent=2))
def inventory():
    D=sqlite3.connect('file:source.sqlite?mode=ro',uri=True)
    counts=D.execute("select count(*),count(distinct h),count(distinct p),sum(length(s)-length(replace(s,char(10),''))) from src").fetchone()
    both=D.execute("select count(*),sum(a.h=b.h) from src a join src b on b.m=a.m where a.p='zeros' and b.p='11'").fetchone()
    Path('inventory.json').write_text(json.dumps(dict(raw_lean_files=counts[0],unique_bytes=counts[1],projects=counts[2],newlines=counts[3],same_module_names=both[0],identical_module_bytes_at_same_name=both[1]),indent=2))
if __name__=='__main__':
    inventory()
    for tag in ['abc','erh']:paths(tag)
    check()
