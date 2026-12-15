"""Extract direct constant references in lean4export 3.1.0. Not a kernel."""
from array import array
from pathlib import Path
import json, sys, hashlib, subprocess, collections
try:
    from orjson import loads
except ImportError:
    from json import loads
CASES={
'abc':('project-11/AbcInequalityRationalsProved','w072955.w765667','ff171433d3f76546656ddf368168fb4e3dfb924f64850b4b9a9d4ae53bb7b24d'),
'erh':('project-zeros/ExtendedRiemannHypothesisProvedB','w493061.w765667','80629ca378de3b63431d9389963e94ec3d02d6961e0f14ce0c086116c596857e')}
def parse(tag):
    path,root,digest=CASES[tag]
    names=['']
    decl={}
    a,b,c=array('i'),array('i'),array('i')
    fn=Path(tag+'.zst')
    with fn.open('rb') as f: compressed=hashlib.file_digest(f,'sha256').hexdigest()
    sha=hashlib.sha256()
    with subprocess.Popen(['zstd','-dc',str(fn)],stdout=subprocess.PIPE,bufsize=1024**2) as proc:
        for raw in proc.stdout:
            sha.update(raw)
            o=loads(raw)
            if 'ie' in o:
                if o['ie']!=len(a): raise ValueError(o)
                x=y=z=0
                if 'app' in o:
                    t=o['app']; x=t['fn']+1; y=t['arg']+1
                elif 'const' in o: x=-o['const']['name']
                elif 'lam' in o or 'forallE' in o:
                    t=o.get('lam') or o['forallE']; x=t['body']+1; y=t['type']+1
                elif 'letE' in o:
                    t=o['letE']; x=t['body']+1; y=t['type']+1; z=t['value']+1
                elif 'proj' in o:
                    t=o['proj']; x=t['struct']+1; y=-t['typeName']
                elif 'sort' not in o and 'bvar' not in o and 'natVal' not in o and 'strVal' not in o:
                    raise ValueError(o)
                a.append(x); b.append(y); c.append(z)
            elif 'in' in o:
                assert o['in']==len(names)
                t=o.get('str') or o['num']
                names.append((names[t['pre']]+'.' if t['pre'] else '')+(t['str'] if 'str' in t else str(t['i'])))
            elif 'il' in o: pass
            elif 'meta' in o:
                assert o['meta']['format']['version']=='3.1.0'
            elif 'inductive' in o:
                for k in ('types','ctors','recs'):
                    for t in o['inductive'][k]:
                        decl[t['name']]=(k,t['type'],[r['rhs'] for r in t.get('rules',[])])
            else:
                k=next(iter(o)); t=o[k]
                assert k in ('thm','def','opaque','axiom','quot'),k
                decl[t['name']]=(k,t['type'],[t['value']] if 'value' in t else [])
        assert proc.wait()==0
    print('stream',tag,compressed,sha.hexdigest(),len(names),len(a),len(decl),flush=True)
    if digest not in [compressed,sha.hexdigest()]: raise ValueError('export SHA-256 mismatch')
    def refs(roots):
        seen=set(); todo=roots.copy(); out=set()
        while todo:
            i=todo.pop()
            if i in seen: continue
            seen.add(i)
            for j in (a[i],b[i],c[i]):
                if j>0: todo.append(j-1)
                elif j<0: out.add(-j)
        return sorted(out)
    r=names.index(root); assert r in decl
    todo=[r]; seen=set(); unresolved=set()
    with open(tag+'.graph','w') as f:
        while todo:
            i=todo.pop()
            if i in seen: continue
            seen.add(i)
            if i not in decl: unresolved.add(names[i]);continue
            k,ty,val=decl[i]
            u,v=refs([ty]),refs(val)
            todo.extend(u);todo.extend(v)
            f.write(json.dumps([names[i],k,[names[j] for j in u],[names[j] for j in v]],ensure_ascii=False,separators=(',',':'))+'\n')
    result=dict(export=path,root=root,compressed_sha256=compressed,raw_sha256=sha.hexdigest(),expressions=len(a),declarations=len(decl),reachable=len(seen),unresolved=sorted(unresolved))
    Path(tag+'.stats').write_text(json.dumps(result,indent=2))
    print(result)
    assert not unresolved
if __name__=='__main__': parse(sys.argv[1])
