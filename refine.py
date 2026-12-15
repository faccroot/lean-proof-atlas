"""Second exploratory run. Keep types as seed channel. Defer unstable body proofs.
Repeat after rewiring the second graph with a seeded permutation of vertices."""
from cross import *

def iterate(F,G,E,H):
    M=pair([x[:2] for x in F],[x[:2] for x in G])
    stages={'types':M.copy()}
    for step in range(1,13):
        U=evidence(E,{i:i for i in M});V=evidence(H,{j:i for i,j in M.items()})
        # Mask claimed partners before reciprocal ranking
        for i,j in M.items():U[i]=V[j]=frozenset()
        left=propose(U,V,F,G);right=propose(V,U,G,F)
        more={i:j for i,j in left.items() if right.get(j)==i}
        M.update(more);stages['pass'+str(step)]=M.copy()
        if not more:break
    return stages

def main():
    a,F,E=read('abc');b,G,H=read('erh')
    stages=iterate(F,G,E,H)
    perm=list(range(len(H)));random.Random(712699).shuffle(perm)
    rewire=[set() for _ in H]
    for i,row in enumerate(H):
        rewire[perm[i]]={(d,perm[j]) for d,j in row}
    control=iterate(F,G,E,rewire)
    A=set(a);B=set(b);overlap=A&B
    stats={'abc':len(a),'erh':len(b),'identical_names':len(overlap)}
    for label,steps in [('stages',stages),('rewired',control)]:
        stats[label]={}
        for key,M in steps.items():
            matched=sum(a[i]==b[j] for i,j in M.items())
            stats[label][key]=dict(emitted=len(M),same=matched,conflict=len(M)-matched,
                conflict_despite_existing=sum(a[i]!=b[j] and a[i] in B for i,j in M.items()),
                precision=matched/len(M),recall=matched/len(overlap))
    final=list(stages.values())[-1]
    stats['different_external_body_but_same_address']=sum(a[i]==b[j] and F[i][2]!=G[j][2] for i,j in final.items())
    stats['unmatched_shared']=len(overlap)-sum(a[i]==b[j] for i,j in final.items())
    stats['conflicts']=[[a[i],b[j]] for i,j in final.items() if a[i]!=b[j]]
    stats['shared_top_namespaces']=Counter(n.split('.')[0] for n in overlap).most_common(12)
    Path('refinement.json').write_text(json.dumps(stats,indent=2))
    with open('refinement.tsv','w') as f:
        f.write('abc\terh\tsame_address\texternal_body_changed\tfirst_pass\n')
        for i,j in sorted(final.items(),key=lambda ij:a[ij[0]]):
            first=next(k for k,M in stages.items() if i in M)
            print(a[i],b[j],int(a[i]==b[j]),int(F[i][2]!=G[j][2]),first,sep='\t',file=f)
    print(json.dumps({k:v for k,v in stats.items() if k!='conflicts'}))
if __name__=='__main__':main()
