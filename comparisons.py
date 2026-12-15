"""Post hoc label audit, after freezing the blinding runs."""
import json,csv,collections
def run():
    L,R=(json.load(open(k+'.types')) for k in ('abc','erh'))
    c,d=collections.Counter(L.values()),collections.Counter(R.values())
    pairs=list(csv.DictReader(open('refinement.tsv'),delimiter='\t'))
    C=[(r['abc'],r['erh'],L[r['abc']],R[r['erh']]) for r in pairs if L[r['abc']]!=R[r['erh']]]
    V=dict(type_misses=C,unique_shared_types=len([h for h in c if c[h]==d[h]==1]))
    V['equal_type_nonunique_pair_count']=sum(L[r['abc']]==R[r['erh']] and max(c[L[r['abc']]],d[R[r['erh']]])>1 for r in pairs)
    V['same_name_equal_type_nonunique_pair_count']=sum(L[r['abc']]==R[r['erh']] and r['abc']==r['erh'] and max(c[L[r['abc']]],d[R[r['erh']]])>1 for r in pairs)
    V['same_name_equal_type_unique_pair_count']=sum(n in R and L[n]==R[n] and c[L[n]]==d[L[n]]==1 for n in L)
    print({k:v for k,v in V.items() if k!='type_misses'})
    open('type_audit.json','w').write(json.dumps(V))
    with open("interface.tsv","w") as f:
        print("project","public","target","coarse_size","joint_size","joint_candidates",sep="\t",file=f)
        for r in json.load(open('answers.json')):
            print(r['project'],r['public'],r['target'],len(r['coarse']),len(r['joint']),','.join(r['joint']),sep='\t',file=f)
if __name__=='__main__':run()
