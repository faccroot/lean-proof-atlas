"""Match masked source declarations by spelling-free token repetition and adjacent declarations."""
import collections, csv, sqlite3, json, random
from pathlib import Path
from cross import pair, opaque, loads

def catalog(p, allowed=None):
    con=sqlite3.connect('file:inventory_final.sqlite?mode=ro',uri=True)
    rows=con.execute("""select m,pos,n,k,masked,head,body from files join names using(h)
        where p=? and m like 'P.%' order by m,pos""",(p,))
    entries={}
    for m,group in __import__('itertools').groupby(rows,key=lambda row:row[0]):
        block=list(group)
        def get(i):
            return block[i][5] if 0<=i<len(block) else ''
        for i,(_,pos,n,k,masked,head,body) in enumerate(block):
            if not masked or k not in ('def','abbrev','lemma','theorem'):continue
            if allowed is not None and n not in allowed:continue
            if n in entries:entries[n]=None
            else:entries[n]=(head,body,get(i-1),get(i+1),get(i-2),get(i+2))
    seq=[(n,row) for n,row in entries.items() if row is not None]
    random.Random('shuffle'+p).shuffle(seq)
    return list(zip(*seq))

def align(F,G,control=False):
    if control:
        perm=list(G)
        random.Random(341177).shuffle(perm)
        G=[x[:2]+z[2:] for x,z in zip(G,perm)]
    use=[('body',(1,)),('head',(0,)),('both_neighbors',(0,2,3)),('wider',(0,2,3,4,5)),('previous',(0,2)),('next',(0,3))]
    chosen={};used=set()
    for label,indices in use:
        def key(row):return tuple(row[k] for k in indices)
        L,R=map(lambda W:[key(x) for x in W],(F,G))
        for i,j in pair(L,R).items():
            if i not in chosen and j not in used:
                chosen[i]=(j,label);used.add(j)
    return chosen

def score(a,b,M):
    h=len(set(a)&set(b))
    t=collections.Counter(x for i,(j,x) in M.items() if a[i]==b[j])
    return dict(left=len(a),right=len(b),common_names=h,proposals=len(M),same=sum(t.values()),
                precision=round(sum(t.values())/len(M),6),recall=round(sum(t.values())/h,6),
                recovered_by_stage=dict(t))
def source_experiment():
    rows=[]
    for p,q in [('03','08'),('01','05'),('11','zeros')]:
        a,F=catalog(p);b,G=catalog(q)
        stats=dict(left_project=p,right_project=q,actual=score(a,b,align(F,G)),control=score(a,b,align(F,G,True)))
        rows.append(stats);print(stats,flush=True)
    Path('source_pairs.json').write_text(json.dumps(rows,indent=2))
def ids(tag):
    return {n for n,k,t,b in map(loads,open(tag+'.graph','rb')) if k in ('def','thm') and opaque.search(n) and not n.startswith('_private.')}
def combine():
    left,right=ids('abc'),ids('erh')
    assert len(left&right)==20278
    a,F=catalog('11',left);b,G=catalog('zeros',right)
    existing=list(csv.DictReader(open('refinement.tsv'),delimiter='\t'))
    A={r['abc'] for r in existing};B={r['erh'] for r in existing}
    assert A<=left and B<=right
    pairs=align(F,G)
    extra=[(a[i],b[j],label) for i,(j,label) in pairs.items() if a[i] not in A and b[j] not in B]
    right_new=sum(x==y for x,y,k in extra)
    total=sum(r['abc']==r['erh'] for r in existing)+right_new
    stats=dict(source=score(a,b,pairs),additional=len(extra),additional_same=right_new,combined_proposals=len(existing)+len(extra),combined_same=total,missed=20278-total)
    # Only now reveal the hidden labels to attribute the remaining errors.
    source_a,source_b=set(a),set(b)
    agreed={r['abc'] for r in existing if r['abc']==r['erh']}|{x for x,y,k in extra if x==y}
    taken_a=A|{x for x,y,k in extra};taken_b=B|{y for x,y,k in extra}
    residual=collections.Counter()
    with open('outstanding.tsv','w') as f:
        print('hidden_name','outcome','source_left','source_right',sep='\t',file=f)
        for n in sorted((left&right)-agreed):
            reason=('partner_claimed' if n in taken_a or n in taken_b else
                    'missing_unique_source' if n not in source_a or n not in source_b else 'no_selection')
            residual[reason]+=1
            print(n,reason,int(n in source_a),int(n in source_b),sep='\t',file=f)
    stats['residual']=dict(residual)
    Path('combined.json').write_text(json.dumps(stats,indent=2))
    with open('added.tsv','w') as f:
        print('abc','erh','stage',sep='\t',file=f)
        for x,y,k in sorted(extra):print(x,y,k,sep='\t',file=f)
    print(stats)
if __name__=='__main__':
    import sys
    if 'combine' in sys.argv:combine()
    else:source_experiment()
