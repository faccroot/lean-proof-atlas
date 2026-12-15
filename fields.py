"""Extend the source decoder to numbered structure and class projections."""
import re, json, csv
from collections import Counter
from pathlib import Path
from scope import db, strip_ids, digest
from decode import scan,tok
from neighborhood import ids
from cross import pair

def projections(p,eligible):
    rows={}
    field=re.compile(r"(?m)^  (?:[({\[])?([\w']+)(?=\s|:)")
    for m,s in db.execute("select m,s from src where p=? and m like 'P.%' order by m",(p,)):
        if 'structure ' not in s and 'class ' not in s:continue
        for n,k,body in scan(s):
            if k not in ('structure','class'):continue
            h=digest(k+' '+strip_ids(body))
            for match in field.finditer(body):
                q=n+'.'+match[1]
                if q not in eligible:continue
                key=(h,len(tok.findall(body[:match.start(1)])))
                rows[q]=key if q not in rows else None
    return [(n,key) for n,key in rows.items() if key is not None]

def run(left,right):
    assert len(left)==25883 and len(right)==28017
    a,F=zip(*projections('11',left));b,G=zip(*projections('zeros',right))
    old=[]
    for name in ('refinement','added'):
        old.extend((r['abc'],r['erh']) for r in csv.DictReader(open(name+'.tsv'),delimiter='\t'))
    A,B=map(set,zip(*old))
    more=[(a[i],b[j],F[i][0],F[i][1]) for i,j in pair(F,G).items() if a[i] not in A and b[j] not in B]
    with open('fields.tsv','w') as f:
        print('abc','erh','parent_sha256','token_position',sep='\t',file=f)
        for row in sorted(more):print(*row,sep='\t',file=f)
    found=old+[(x,y) for x,y,_,_ in more]
    agree={x for x,y in found if x==y}
    used={v for xy in found for v in xy}
    missed=(left&right)-agree
    stats={'left_projections':len(a),'right_projections':len(b),'proposals':len(more),
           'same':sum(x==y for x,y,_,_ in more),'total_proposed':len(found),'total_same':len(agree),
           'remaining':len(missed),'claimed':len(missed&used),'unclaimed':len(missed-used)}
    print(stats,flush=True)
    Path('field_stats.json').write_text(json.dumps(stats,indent=2))
    with open('remaining.tsv','w') as f:
        print('hidden_name','outcome',sep='\t',file=f)
        for n in sorted(missed):
            print(n,'conflicting_partner' if n in used else 'unassigned',sep='\t',file=f)
if __name__=='__main__':run(ids('abc'),ids('erh'))
