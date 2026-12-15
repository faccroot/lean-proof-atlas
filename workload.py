"""Count reusable source modules across the statement set. This uses imports, not term reachability."""
import csv,json,sqlite3,collections
from pathlib import Path
from scope import imports,db

def run(lookup):
    counts=dict(sqlite3.connect('file:inventory_final.sqlite?mode=ro',uri=True).execute(
        "select h,sum(masked) from names group by h"))
    hashes={};dependencies={}
    for p,m,h,s in db.execute('select p,m,h,s from src'):
        hashes[p,m]=h
        if h not in dependencies:dependencies[h]=imports.findall(s)
    use=collections.defaultdict(set)
    closures=collections.defaultdict(set)
    for key,s in lookup.items():
        project,module=key.split('/')
        p=project.removeprefix('project-')
        todo=['Statements.'+module];seen=set()
        while todo:
            node=todo.pop()
            if node in seen:continue
            seen.add(node)
            if (p,node) not in hashes:
                assert not node.startswith(('P.','Statements.'))
                continue
            h=hashes[p,node]
            todo.extend(dependencies[h])
            if not node.startswith(('Statements.','Main')):
                use[h].add(s);closures[s].add(h)
    def cost(hs):return sum(counts.get(h,0) for h in hs)
    union=set(use)
    weight=collections.Counter()
    for h,ss in use.items():weight[len(ss)]+=counts.get(h,0)
    print('union',len(union),cost(union),'sum',sum(cost(c) for c in closures.values()),'one',weight[1],
          'at_least_10',sum(w for k,w in weight.items() if k>=10),'max',max(weight),flush=True)
    rows=[];seen=set()
    while closures:
        s=min(closures,key=lambda a:(-cost(closures[a]-seen),a))
        hs=closures.pop(s)
        extra=cost(hs-seen)
        seen.update(hs)
        rows.append(dict(step=len(rows)+1,statement=s,distinct_modules=len(hs),masked=cost(hs),
                         exclusive=cost(h for h in hs if len(use[h])==1),
                         marginal=extra,cumulative=cost(seen)))
    with open('workload.tsv','w') as f:
        w=csv.DictWriter(f,list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)
    print('first crossing',[(q,next(r['step'] for r in rows if r['cumulative']>=q*cost(union))) for q in (.5,.75,.9,.95,.99)])
if __name__=='__main__':
    import sys
    data=json.loads(Path(sys.argv[1]).read_text())
    run({t['project']+'/'+t['module'].split('.')[-1]:s for s,ts in data['statements'].items() for t in ts})
