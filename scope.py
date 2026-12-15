"""Inventory masked declarations and wrapper import closures in the pinned source data."""
import collections, csv, hashlib, json, re, sqlite3
from pathlib import Path
from decode import scan, tok, fixed, db
opaque = re.compile(r'(?:^|\.)[vw]\d{6}$')
imports = re.compile(r'(?m)^(?:public\s+)?import[ \t]+(?:all[ \t]+)?([\w.]+)')
def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()
def strip_ids(t):
    names = {}
    return ' '.join(str(names.setdefault(w,'@'+str(len(names)))) if (w[0].isalpha() or w.startswith('_')) and w not in fixed else w for w in tok.findall(t))
def desc(s):
    ordered=[]
    for name,kind,body in scan(s):
        head=body.partition(':=')[0]
        norm=strip_ids(head)
        key=digest(kind+' '+norm)
        body_key=digest(kind+' '+strip_ids(body))
        ordered.append((name,kind,int(bool(opaque.search(name))),key,body_key,len(norm.split()),digest(kind+' '+body)))
    return ordered
def build():
    out=sqlite3.connect('inventory_final.sqlite')
    out.executescript('''create table files(p,m,h,primary key(p,m));create table names(h,pos,n,k,masked,head,body,size,raw);''')
    seen={}
    deps={}
    missing=collections.Counter()
    modules={}
    for p,m,h,s in db.execute('select p,m,h,s from src order by p,m'):
        modules[p,m]=h
        out.execute('insert into files values (?,?,?)',(p,m,h))
        if h not in seen:
            entries=desc(s)
            seen[h]=(len(entries),sum(x[2] for x in entries),s.count('\n'))
            deps[h]=imports.findall(s)
            out.executemany('insert into names values (?,?,?,?,?,?,?,?,?)',((h,i,*r) for i,r in enumerate(entries)))
    out.executescript('create index byhash on names(h);create index byfile on files(h);create index byn on names(n);')
    out.commit()
    print('inventory built',len(modules),len(seen),flush=True)
    rows=[];union=set()
    for p,m in sorted(modules):
        if not re.match(r'Statements\..*Proved',m):continue
        walk=[m]; found=set()
        while walk:
            node=walk.pop()
            if node in found:continue
            if (p,node) not in modules:
                missing[node]+=1
                continue
            found.add(node)
            walk.extend(deps[modules[p,node]])
        work={n for n in found if not n.startswith('Statements.') and not n.startswith('Main')}
        union.update((p,n) for n in work)
        sizes=[seen[modules[p,n]] for n in work]
        rows.append(dict(project='project-'+p,module=m,internal_modules=len(work),declarations=sum(s[0] for s in sizes),masked=sum(s[1] for s in sizes),newlines=sum(s[2] for s in sizes)))
    with open('closures.tsv','w') as f:
        w=csv.DictWriter(f,list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)
    stats={'wrappers':len(rows),'external_imports':len(missing),'missing_P':[x for x in missing if x.startswith(('P.','Statements.'))],'closure_modules':len(union),'closure_masked':sum(seen[modules[k]][1] for k in union)}
    print(missing.most_common(4),flush=True)
    for key,query in [('occurrences','select count(*),sum(masked) from names join files using(h) where m not like "Statements.%" and m not like "Main%"'), ('distinct_files','select count(distinct h),count(*),sum(masked) from names where h in (select h from files where m not like "Statements.%" and m not like "Main%")'),('masked','select count(distinct n),count(distinct raw),count(distinct body),count(distinct head) from names where masked and h in (select h from files where m not like "Statements.%" and m not like "Main%")'),('kinds','select k,count(*),sum(masked) from names join files using(h) where m not like "Statements.%" and m not like "Main%" group by k')]:
        stats[key]=out.execute(query).fetchall()
        print(key,stats[key],flush=True)
    stats['unique_module_bytes']=len({v for (p,m),v in modules.items() if not m.startswith(('Statements.', 'Main'))})
    stats['closure_distinct_file_masked']=sum(seen[h][1] for h in {modules[k] for k in union})
    stats['unreached_internal_modules']=sum(1 for p,m in modules if not m.startswith(('Statements.', 'Main')) and (p,m) not in union)
    Path('scope.json').write_text(json.dumps(stats,indent=2))
if __name__=='__main__':build()
