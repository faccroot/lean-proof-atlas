"""Validate saved tables, stage totals, SHA-256 and cross-channel conflicts offline."""
if not __debug__:
    raise RuntimeError('Run without -O to keep the integrity checks enabled')
from pathlib import Path
import json,csv,sys,hashlib,collections,math
D=Path(sys.argv[1] if len(sys.argv)>1 else 'evidence')
def read(n):return json.loads((D/n).read_text())
def rows(n):return list(csv.DictReader((D/n).open(),delimiter='\t'))
def check(n,d):assert hashlib.sha256((D/n).read_bytes()).hexdigest()==d,n
check('interface.tsv','6447c74344711768e14c4c4bf853f8be018d77c537ab923cbf172a35cc243206')
check('refinement.tsv','0c851078174d9c205fdb6fdeed86b478cbd627f0e76e5359ecebbca1aedbe408')
a=rows('interface.tsv');b=rows('refinement.tsv')
assert len(a)==437 and len({r['target'] for r in a})==325
for r in a:
    assert r['target'] in r['joint_candidates'].split(',') and len(r['joint_candidates'].split(','))==int(r['joint_size'])
assert sum(r['joint_size']=='1' for r in a)==417
assert len(b)==19567 and len({r['abc'] for r in b})==len({r['erh'] for r in b})==len(b)
bad={(x,y) for x,y,s,t in read('type_audit.json')['type_misses'] if s!=t}
assert len(bad)==66
for r in b:assert int(r['same_address'])==(r['abc']==r['erh'])
assert dict(collections.Counter(str((r['abc']==r['erh'],(r['abc'],r['erh']) not in bad)) for r in b))==read('syntax.json')['refinement']
pairs=read('different_names.json')['pairs']
assert len(pairs)==16 and set((x['abc'],x['erh']) for x in pairs)=={(r['abc'],r['erh']) for r in b if r['abc']!=r['erh'] and (r['abc'],r['erh']) not in bad}
assert sum(x['abc_multiplicity']==x['erh_multiplicity']==1 for x in pairs)==9
assert sum(r['abc']==r['erh'] and r['first_pass']!='types' for r in b)==7045
for tag in ('abc','erh'):
    assert read(tag+'.stats')['unresolved']==[]
assert read('refinement.json')['rewired']['pass1']['same']==12478
assert read('erasure.json')['guaranteed']['errors_1']==282
assert math.isclose(read('entropy.json')['old_over_logistic'],12+3*math.sqrt(3))
print('PASS | 437 interface rows | 19,567 pairs | 66 syntax differences | 16 cross-name type matches')
