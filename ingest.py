"""Read the pinned tarballs as data. Do not unpack paths or run any Lean code."""
import hashlib, tarfile, sqlite3, re, pathlib, collections
from pathlib import Path
db=sqlite3.connect("source.sqlite")
db.execute('CREATE TABLE src(p TEXT,m TEXT,s TEXT,h TEXT,PRIMARY KEY(p,m))')
db.execute('PRAGMA synchronous=OFF')
db.execute('PRAGMA journal_mode=OFF')
pats=Path("hashes.txt").read_text().splitlines()
assert len(pats)==14
for row in pats:
    digest,fn=row.split()
    if hashlib.sha256(Path(fn).read_bytes()).hexdigest()!=digest: raise ValueError(fn)
    with tarfile.open(fn,mode='r|gz',bufsize=2**19) as f:
        for item in f:
            if not item.isfile() or not item.name.endswith('.lean'): continue
            m=re.fullmatch(r'Arithmetic/project-([^/]+)/src/(.*)\.lean',item.name)
            if not m: print('skipped',item.name); continue
            data=f.extractfile(item).read()
            db.execute('insert into src values(?,?,?,?)',(m[1],m[2].replace('/','.'),data.decode(),hashlib.sha256(data).hexdigest()))
    db.commit()
    print(fn,flush=True)
db.execute("create index h on src(h)")
db.commit()
print(db.execute("select count(*),count(distinct h),sum(length(s)-length(replace(s,char(10),''))) from src").fetchall())
print(db.execute("select p,count(*),sum(m like 'Statements.%Proved%') from src group by p").fetchall())
