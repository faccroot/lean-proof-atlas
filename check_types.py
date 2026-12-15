"""Post-hoc audit of the agreement labels. Compare type syntax by SHA-256 over nameless-binder DAGs.
Universe parameter spellings and binder annotations are retained. Does not unfold constants."""
from graph import CASES,loads
from array import array
from pathlib import Path
import json,hashlib,subprocess,sys,re
from cross import opaque
def audit(tag):
    # A. record compact expression arena, no term recursion. B. hash only type subtrees.
    names=[''];components=[()];levels=[('zero',)]
    a=array('i');b=array('i');c=array('i')
    tags=bytearray();literals=[];roots={};binders={}
    sha=hashlib.sha256()
    with subprocess.Popen(['zstd','-dc',tag+'.zst'],stdout=subprocess.PIPE,bufsize=1024**2) as proc:
        for line in proc.stdout:
            sha.update(line)
            o=loads(line)
            if 'ie' in o:
                assert o['ie']==len(a)
                x=y=z=0
                if 'app' in o:
                    t=o['app'];x=t['fn'];y=t['arg'];k=1
                elif 'const' in o:
                    t=o['const'];x=t['name'];u=tuple(t['us']);y=binders.setdefault(u,len(binders));k=2
                elif 'lam' in o or 'forallE' in o:
                    t=o.get('lam') or o['forallE'];x=t['type'];y=t['body'];k=3 if 'lam' in o else 4
                    z=binders.setdefault(t['binderInfo'],len(binders))
                elif 'letE' in o:
                    t=o['letE'];x=t['type'];y=t['value'];z=t['body'];k=5 if t['nondep'] else 6
                elif 'proj' in o:
                    t=o['proj'];x=t['struct'];y=t['typeName'];z=t['idx'];k=7
                elif 'sort' in o:x=o['sort'];k=8
                elif 'bvar' in o:x=o['bvar'];k=9
                else:
                    assert 'natVal' in o or 'strVal' in o
                    x=len(literals);literals.append(o.get('strVal',o.get('natVal')));k=10 if 'strVal' in o else 11
                a.append(x);b.append(y);c.append(z);tags.append(k)
            elif 'in' in o:
                assert o['in']==len(names)
                t=o.get('str') or o['num'];suffix=t.get('str',t.get('i'))
                components.append(components[t['pre']]+(suffix,))
                names.append((names[t['pre']]+'.' if t['pre'] else '')+str(suffix))
            elif 'il' in o:
                assert o['il']==len(levels)
                k,=o.keys()-{'il'};v=o[k]
                if k=='param':levels.append((k,components[v]))
                elif k=='succ':levels.append((k,levels[v]))
                else:
                    assert k in ('max','imax')
                    levels.append((k,levels[v[0]],levels[v[1]]))
            elif 'def' in o or 'thm' in o:
                t=o.get('def') or o['thm'];n=names[t['name']]
                if opaque.search(n) and not n.startswith('_private.'):
                    assert n not in roots
                    roots[n]=(next(iter(o)),tuple(components[i] for i in t['levelParams']),t['type'])
        assert proc.wait()==0
    assert sha.hexdigest()==CASES[tag][-1]
    print('parsed',tag,len(roots),flush=True)
    labels=list(binders)
    cache={}
    def h(args):return hashlib.sha256(json.dumps(args,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    def walk(i):
        stack=[i]
        while stack:
            j=stack[-1]
            if j in cache:stack.pop();continue
            k=tags[j];x=a[j];y=b[j];z=c[j]
            deps=(x,y) if k in (1,3,4) else (x,y,z) if k in (5,6) else (x,) if k==7 else ()
            missing=[d for d in deps if d not in cache]
            if missing:stack.extend(missing);continue
            extra=()
            if k==2:extra=(components[x],tuple(levels[lev] for lev in labels[y]))
            elif k in (3,4):extra=(labels[z],)
            elif k==7:extra=(components[y],z)
            elif k==8:extra=levels[x]
            elif k==9:extra=x
            elif k in (10,11):extra=literals[x]
            cache[j]=h((k,extra,[cache[d] for d in deps]))
            stack.pop()
        return cache[i]
    hashes={n:h((k,lev,walk(i))) for n,(k,lev,i) in roots.items()}
    Path(tag+'.types').write_text(json.dumps(hashes))
    print('hashed',tag,len(hashes),len(cache))
if __name__=='__main__':audit(sys.argv[1])
