"""Two separate phases. Blinded decoder receives no wrappers. Scorer reads them at the end."""
import re,sqlite3,collections,json,hashlib,functools,statistics
from pathlib import Path
from collections import Counter,defaultdict
db=sqlite3.connect('file:source.sqlite?mode=ro',uri=True)
# Top-level scanner for this source style, not a Lean parser. Record unresolved queries in denominators.
start=re.compile(r"^(?:(?:@\[.*?\]|private|noncomputable|protected|public|unsafe|partial|nonrec|local) +)*(namespace|section|end|def|abbrev|theorem|lemma|structure|class|inductive|instance|axiom)\b(?: +([\w.']+))?")
def scan(s):
    marks=[]; ns=[]; stack=[]
    for line in s.splitlines():
        if not line.strip() or line.startswith('--'): continue
        m=start.match(line)
        if m:
            k,n=m.groups()
            if k in ('section','namespace'):
                stack.append(len(ns))
                if k=='namespace' and n: ns.extend(n.split('.'))
            elif k=='end':
                if stack: del ns[stack.pop():]
            elif n and k!='instance':
                name=n[7:] if n.startswith('_root_.') else '.'.join(ns+[n])
                marks.append((name,k,[line[m.end():]]))
                continue
            marks.append(None)
        elif line[0].isspace() and marks and marks[-1]:
            marks[-1][2].append(line)
        elif not line[0].isspace(): marks.append(None)
    for mark in marks:
        if mark: yield mark[0],mark[1],'\n'.join(mark[2])
tok=re.compile(r"[\w']+|:=|=>|\S")
fixed=set('def abbrev let in where if then else do match with by fun forall exists Type Prop Sort true false ℕ ℤ ℝ ℚ ℂ'.split())
def encode(body):
    # Erase the spelling of every identifier except grammar and the fixed alphabet above.
    # Three channels: operators/numerals, co-reference, and namespace consistency across definitions.
    coarse=[]; rel=[]; ids={}; tokens=[]
    for w in tok.findall(body):
        if (w[0].isalpha() or w.startswith('_')) and w not in fixed:
            coarse.append('?');rel.append(ids.setdefault(w,len(ids)));tokens.append(w)
        else:
            coarse.append(w);rel.append(w);tokens.append('')
    return tuple(coarse),tuple(rel),tokens
def leaf(n):return n.rsplit('.',1)[-1]
def ns(n):return n.rpartition('.')[0]
def reduce_list(queries,candidates):
    """Infer component correspondences from unambiguous peers in this one statement.
    Use unanimous spellings for references and scope, never original identifier similarity."""
    lists={q:set(candidates[q]) for q in queries}
    for _ in range(10):
        scoped=defaultdict(set); refs=defaultdict(set)
        for q,L in lists.items():
            if len(L)!=1: continue
            n=next(iter(L)); scoped[ns(q)].add(ns(n))
            for a,b in zip(queries[q][2],candidates[q][n][0]):
                if a: refs[a].add(b)
        changed=False
        for q,L in list(lists.items()):
            if len(L)<2: continue
            # Do not force a selection on disagreement.
            A=refs.get(leaf(q),set()); B=scoped.get(ns(q),set())
            T={n for n in L if (len(A)!=1 or leaf(n) in A) and (len(B)!=1 or ns(n) in B)}
            if T!=L and T: lists[q]=T;changed=True
        if not changed: break
    return lists
def run():
    allq={}; summary={}; looked=0
    for p, in db.execute('select distinct p from src order by p'):
        statements=defaultdict(dict); allowed=set()
        for m,s in db.execute("select m,s from src where p=? and m like 'Statements.%' and m not like '%Proved%' order by m",(p,)):
            for name,kind,body in scan(s):
                if kind in ('def','abbrev','structure','class','inductive'):
                    e=encode(body); statements[m][name]=e;allowed.add(e[0])
        index=defaultdict(list)
        for m,s in db.execute("select m,s from src where p=? and m not like 'Statements.%' and m not like 'Main%' order by m",(p,)):
            for n,k,b in scan(s):
                if k in ('def','abbrev','structure','class','inductive'):
                    looked+=1
                    x,y,z=encode(b)
                    if x in allowed:index[x].append((n,y,z,m))
        for m,Q in statements.items():
            direct={q:{n:(z,mod) for n,y,z,mod in index[x] if y==r} for q,(x,r,_) in Q.items()}
            joined=reduce_list(Q,direct)
            for q,(x,r,_) in Q.items():
                coarse=sorted({n for n,y,z,mod in index[x]})
                allq[p,q]={'coarse':coarse,'pattern':sorted(direct[q]),'joint':sorted(joined[q]),
                            'locations':{n:direct[q][n][1] for n in sorted(joined[q])},'length':len(x)}
    print('scanned',looked,'queries',len(allq),flush=True)
    Path('blinded.json').write_text(json.dumps([[p,q,data] for (p,q),data in allq.items()],sort_keys=True))
    score(looked)
def score(looked):
    predictions={(p,q):r for p,q,r in json.loads(Path('blinded.json').read_text())}
    rows=[]
    for p,m,s in db.execute("select p,m,s from src where m like 'Statements.%Proved%' order by p,m"):
        for u,v in re.findall(r"@([\w.']+)\s*=\s*@_root_\.([\w.']+)",s):
            r=predictions.get((p,u),{})
            rows.append(dict(project=p,wrapper=m,public=u,target=v,**r))
    result={'private_declaration_occurrences':looked,'public_queries':len(predictions),'wrapper_count':len(set((i['project'],i['wrapper']) for i in rows))}
    def measure(rs):
        out={}
        for method in ('coarse','pattern','joint'):
            counts=Counter()
            for i in rs:
                L=i.get(method,[])
                if i['target'] in L: counts['list_hit']+=1
                if not L: counts['empty']+=1
                elif len(L)>1:counts['multi']+=1
                elif L[0]==i['target']:counts['correct']+=1
                else:counts['wrong']+=1
            out[method]=dict(counts)
        return {'n':len(rs),**out}
    def distinct(rs,key):
        seen=set()
        for i in rs:
            v=key(i)
            if v not in seen:
                yield i; seen.add(v)
    result['occurrences']=measure(rows)
    result['pairs_first']=measure(list(distinct(rows,lambda i:(i['public'],i['target']))))
    result['target_first']=measure(list(distinct(rows,lambda i:i['target'])))
    opaque=[i for i in rows if re.fullmatch('[vw][0-9]{6}',leaf(i['target'])) and leaf(i['public'])!=leaf(i['target'])]
    result['opaque_first']=measure(list(distinct(opaque,lambda i:i['target'])))
    result['abc']=[i for i in rows if i['wrapper']=='Statements.AbcInequalityRationalsProved']
    print(json.dumps(result,ensure_ascii=False)[:3700])
    for i in rows:
        if len(i.get('joint',[]))==1 and i['target'] not in i['joint']: print('wrong',i['public'],i['target'],i['joint'])
    print('failure examples',[(i['public'],i['target']) for i in rows if not i.get('pattern')][:10])
    Path('benchmark.json').write_text(json.dumps(result,indent=2))
    Path('answers.json').write_text(json.dumps(rows,indent=1))
if __name__=='__main__':run()
