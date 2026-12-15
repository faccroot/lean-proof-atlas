"""Try extra observations on previously ambiguous source definitions. No wrapper labels in prediction."""
import collections,csv,json,functools,re
from pathlib import Path
from decode import db,scan,encode,leaf
from collections import defaultdict,Counter
@functools.lru_cache(None)
def terms(p,m):
    s=db.execute("select s from src where p=? and m=?",(p,m)).fetchone()[0]
    return {n:encode(b)[2] for n,k,b in scan(s) if k in ('def','abbrev','structure','class','inductive')}
def predict(transfer=True):
    data={(p,q):r for p,q,r in json.loads(Path('blinded.json').read_text())}
    state={k:set(r['joint']) for k,r in data.items()}
    why=defaultdict(list)
    for step in range(8):
        # Trust only unanimous component translations from singleton peers.
        direct=defaultdict(set); roles=defaultdict(set); prefix=defaultdict(set); names=defaultdict(set)
        by_module=defaultdict(Counter)
        for (p,q),opts in state.items():
            if len(opts)!=1:continue
            n,=opts
            seg=q.split('.')
            scope=p,seg[0]
            private=data[p,q]['locations'][n]
            by_module[scope][private]+=1
            names['.'.join(seg[1:])].add(n)
            for i in range(1,min(len(seg)-1,len(n.split('.')))):
                prefix[p,'.'.join(seg[:len(seg)-i])].add('.'.join(n.split('.')[:-i]))
            direct[scope,leaf(q)].add(leaf(n))
            roles[scope,leaf(q)].add(leaf(n))
            a=terms(p,'Statements.'+seg[0]).get(q,())
            b=terms(p,private).get(n,())
            for x,y in zip(a,b):
                if x and y:roles[scope,x].add(y)
        edits={}
        for (p,q),opts in state.items():
            if len(opts)<2: continue
            seg=q.split('.'); scope=p,seg[0];loc=data[p,q]['locations']
            a=terms(p,'Statements.'+seg[0]).get(q,())
            signals={}
            def keep(label,S):
                if S and S<opts:signals[label]=sorted(S)
            declared=set();supported=set()
            for n in opts:
                b=terms(p,loc[n]).get(n,())
                if a and len(a)==len(b) and all(not x or len(direct[scope,x])!=1 or y in direct[scope,x] for x,y in zip(a,b)):
                    declared.add(n)
                if a and len(a)==len(b) and all(not x or len(roles[scope,x])!=1 or y in roles[scope,x] for x,y in zip(a,b)):
                    supported.add(n)
            keep('declared',declared)
            keep('references',supported)
            full=names['.'.join(seg[1:])]
            if transfer and len(full)==1:keep('other_statement',opts&full)
            for i in range(1,len(seg)-1):
                expected=prefix[p,'.'.join(seg[:-i])]
                if len(expected)==1:
                    keep('scope',{n for n in opts if '.'.join(n.split('.')[:-i]) in expected})
                    if 'scope' in signals:break
            keep('co_location',{n for n in opts if by_module[scope][loc[n]]})
            intersection=opts.intersection(*signals.values())
            if len(declared)==1 and not intersection:
                intersection=declared
                signals={'declared_only':sorted(declared)}
            if intersection and intersection<opts:
                edits[p,q]=intersection
                why[p,q].append([step+1,signals])
        if not edits:break
        state.update(edits)
    return [[p,q,sorted(opts),why[p,q]] for (p,q),opts in state.items()]
def score():
    preds={(p,q):(opts,why) for p,q,opts,why in json.loads(Path('context_predictions.json').read_text())}
    results=[]
    for r in csv.DictReader(open('interface.tsv'),delimiter='\t'):
        L,why=preds[r['project'],r['public']]
        verdict='miss' if r['target'] not in L else 'resolved' if len(L)==1 else 'ambiguous'
        results.append({**r,'after':','.join(L),'outcome':verdict,'evidence':json.dumps(why,separators=(',',':'))})
        if int(r['joint_size'])>1:print(r['project'],leaf(r['public']),len(L),verdict,[(i,list(o)) for i,o in why])
    print(Counter(r['outcome'] for r in results))
    local={(p,q):L for p,q,L,why in predict(False)}
    changes=[]
    for r in results:
        L=local[r['project'],r['public']]
        if int(r['joint_size'])>1:
            changes.append(dict(project=r['project'],public=r['public'],initial=r['joint_candidates'],
                                within_statement=','.join(L),prediction=r['after'],observed=r['target'],evidence=r['evidence']))
    with open('context_changes.tsv','w') as f:
        writer=csv.DictWriter(f,list(changes[0]),delimiter='\t',lineterminator='\n')
        writer.writeheader();writer.writerows(changes)
    print('Without reuse from other statements',Counter('unique' if [r['observed']]==r['within_statement'].split(',') else 'ambiguous' if r['observed'] in r['within_statement'].split(',') else 'miss' for r in changes))
    with open('context.tsv','w') as f:
        w=csv.DictWriter(f,list(results[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(results)
if __name__=='__main__':
    Path('context_predictions.json').write_text(json.dumps(predict()))
    score()
