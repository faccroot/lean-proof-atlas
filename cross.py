"""Blind graph alignment in the two target-reachable slices. Names unsealed only for scoring."""
from collections import Counter,defaultdict
import json, re, random, hashlib, sys
from pathlib import Path
try:
    from orjson import loads
except ImportError:
    from json import loads
opaque=re.compile(r'(?:^|\.)[vw][0-9]{6}$')
secret=re.compile(r'[vw][0-9]{6}|[.]M[0-9]{5}|^_private\.')
def read(tag):
    A={}
    for n,k,t,b in map(loads,open(tag+'.graph','rb')):
        if k in ('def','thm') and opaque.search(n) and not n.startswith('_private.'):
            A[n]=(k,t,b)
    names=sorted(A);random.Random('separate shuffle '+tag).shuffle(names)
    idmap={n:i for i,n in enumerate(names)}
    neighbours=[set() for _ in names]
    external=[]
    for i,n in enumerate(names):
        k,t,b=A[n]; f=[k]
        for lab,edges in enumerate((t,b)):
            f.append(tuple(sorted(x for x in edges if not secret.search(x))))
            for x in edges:
                if x in idmap:
                    j=idmap[x];neighbours[i].add((lab,j));neighbours[j].add((2+lab,i))
        external.append(tuple(f))
    return names,external,neighbours
def unique(keys):
    reverse={}
    for i,k in enumerate(keys):
        if k in reverse:reverse[k]=None
        else:reverse[k]=i
    return {k:i for k,i in reverse.items() if i is not None}
def pair(f,g):
    a=unique(f);b=unique(g)
    return {i:b[k] for k,i in a.items() if k in b}
def evidence(E,mapped):
    return [frozenset((d,mapped[j]) for d,j in row if j in mapped) for row in E]
def propose(U,V,F,G):
    # Dominant shared-neighbor count, reciprocal, with exact type-descriptor agreement.
    posts=defaultdict(list)
    for j,row in enumerate(V):
        for clue in row:posts[clue].append(j)
    out={}
    for i,row in enumerate(U):
        if len(row)<2:continue
        c=Counter()
        for clue in row:
            hits=posts[clue]
            if len(hits)<=150:
                c.update(j for j in hits if F[i][:2]==G[j][:2])
        if not c:continue
        best=c.most_common(2)
        j,k=best[0]
        if k>=2 and (len(best)==1 or k>best[1][1]) and 4*k>=len(row)+len(V[j]):
            out[i]=j
    return out
def align(F,G,E,H):
    baseline=pair([x[:2] for x in F],[x[:2] for x in G])
    strong=pair(F,G)
    # At least four external reference incidences to start address propagation.
    seeds={i:j for i,j in strong.items() if len(F[i][1])+len(F[i][2])>=4}
    stages={'type':baseline,'type_and_body':strong,'seeds':seeds.copy()}
    M=seeds.copy()
    for step in range(1,9):
        U=evidence(E,{i:i for i in M});V=evidence(H,{j:i for i,j in M.items()})
        left=propose(U,V,F,G);right=propose(V,U,G,F)
        used=set(M.values())
        more={i:j for i,j in left.items() if right.get(j)==i and i not in M and j not in used}
        M.update(more);stages['pass'+str(step)]=M.copy()
        if not more:break
    return stages
def main():
    a,F,E=read('abc');b,G,H=read('erh')
    stages=align(F,G,E,H)
    A=set(a);B=set(b)
    overlap=A&B
    stats={'abc':len(a),'erh':len(b),'identical_names':len(overlap),'stages':{}}
    for key,M in stages.items():
        matched=sum(a[i]==b[j] for i,j in M.items())
        stats['stages'][key]=dict(emitted=len(M),same=matched,conflict=len(M)-matched,
            conflict_despite_existing=sum(a[i]!=b[j] and a[i] in B for i,j in M.items()),
            precision=matched/len(M) if M else 0,recall=matched/len(overlap))
    final=list(stages.values())[-1]
    stats['different_external_body_but_same_address']=sum(a[i]==b[j] and F[i][2]!=G[j][2] for i,j in final.items())
    stats['examples_of_disagreement']=[[a[i],b[j]] for i,j in final.items() if a[i]!=b[j]][:6]
    stats['examples_of_recovery']=[a[i] for i,j in final.items() if a[i]==b[j] and F[i][2]!=G[j][2]][:6]
    stats['approx_chance_exact_hits_random_uniform']=len(overlap)*len(final)/len(a)/len(b)
    Path('alignment.json').write_text(json.dumps(stats,indent=2))
    with open('alignment.tsv','w') as f:
        f.write('abc\terh\tsame_address\texternal_body_changed\tfirst_pass\n')
        for i,j in sorted(final.items(),key=lambda ij:a[ij[0]]):
            first=next(key for key,M in stages.items() if key not in ('type','type_and_body') and i in M)
            print(a[i],b[j],int(a[i]==b[j]),int(F[i][2]!=G[j][2]),first,sep='\t',file=f)
    print(json.dumps(stats))
if __name__=='__main__':main()
