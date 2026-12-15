"""Offline DOM tests for the static document, using a fresh browser profile."""
from pathlib import Path
import tempfile,subprocess,sys,re
s=r'''
function check(ok){if(!ok)throw Error('check failed')}
try{
check(document.querySelectorAll('#paths li').length===17)
for(let [k,v] of [[0,19567],[1,16],[2,38],[3,28],[5,7068]]){
 el('filter').value=k;apply();check(filtered.length===v)
}
el('q').value='w702102';apply();check(el('body').textContent.includes('w601343'));
mode(false);el('filter').value='2';apply();check(filtered.length===20);
el('filter').value='3';apply();check(filtered.length===33);
mode(true);el('next').click();check(el('count').textContent.startsWith('41'));
check(document.documentElement.scrollWidth<=window.innerWidth);
document.title='QA_OK_'+window.innerWidth
}catch(e){document.title='Error_'+e.stack}
'''


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 test_dom.py /path/to/chrome")
    p = Path("Zator_Lean_Explorer.html").read_text()
    with tempfile.TemporaryDirectory() as d:
        u=Path(d)/'check.html'
        u.write_text(p.replace('</script>',s+'</script>'))
        for w in [1270,415]:
            out=subprocess.run([sys.argv[1],'--headless','--disable-background-networking','--no-first-run','--disable-sync','--disable-extensions','--user-data-dir='+d+'/profile'+str(w),'--window-size='+str(w)+',910','--dump-dom',u.absolute().as_uri()],stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=40)
            title=re.search('<title>([^<]*)</title>',out.stdout.decode())
            print(w,out.returncode,title[1][:200] if title else out.stderr[:340])
            assert title and title[1].startswith('QA_OK')


if __name__ == "__main__":
    main()
