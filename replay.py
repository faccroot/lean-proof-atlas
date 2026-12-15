"""Recompute the experiments in a fresh folder. Requires zstd, curl and Python 3.11+."""
import hashlib, pathlib,sys,subprocess,shutil,os
from pathlib import Path
from graph import CASES
base='https://math.mit.edu/~drew/alpoge-anon-claude/'
here=Path(__file__).resolve().parent
def retrieve(suffix,out,digest):
    subprocess.run(['curl','--fail','--location','--retry','3','--proto','=https','--proto-redir','=https',base+suffix,'-o',out],check=True)
    with Path(out).open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=digest:raise ValueError(out)
def run(name,*args):
    print(name,*args,flush=True)
    subprocess.run([sys.executable,str(here/(name+'.py')),*args],check=True)
if __name__=='__main__':
    if sys.version_info<(3,11) or not shutil.which('curl') or not shutil.which('zstd'):raise SystemExit('Need Python 3.11+, curl and zstd')
    dest=Path(sys.argv[1] if len(sys.argv)>1 else 'fresh-run')
    dest.mkdir(exist_ok=False)
    os.chdir(dest)
    shutil.copy(here/'hashes.txt','hashes.txt')
    for line in Path('hashes.txt').read_text().splitlines():
        digest,file=line.split()
        retrieve('source/'+file,file,digest)
    run('ingest');run('decode');run('erasure')
    for tag,(remote,root,sha) in CASES.items():
        import json
        localhash=json.loads((here/'evidence'/(tag+'.stats')).read_text())['compressed_sha256']
        retrieve('exports/'+remote+'.solution.ndjson.zst',tag+'.zst',localhash)
        run('graph',tag);run('check_types',tag)
    for s in ('cross','refine','findings','bridges','comparisons','entropy'):run(s)
    run('verify','.')
