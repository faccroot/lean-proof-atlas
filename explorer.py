"""Build a self-contained, offline proof-alignment viewer from the public result tables."""
import csv,json
from pathlib import Path
E=Path('evidence')
def data(f):return json.loads((E/f).read_text())
def rows(f):return list(csv.reader((E/f).open(),delimiter='\t'))[1:]
def asjs(obj):return json.dumps(obj,separators=(',',':'),ensure_ascii=False).replace('<','\\u003c')
audit=data('type_audit.json')
fail={x[0] for x in audit['type_misses']}
M=[[x,y,int(x not in fail),int(flag),step] for x,y,_,flag,step in rows('refinement.tsv')]
A=rows('interface.tsv')
B=data('different_names.json')
assert len(M)==19567 and len(A)==437 and sum(r[2] for r in M)==19501
page=r'''<!doctype html><html lang=en><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Zator · A shared entropy estimate</title>
<style>
:root{--ink:#182d32;--blue:#225b9c;--rust:#933d12;--green:#00705b;--line:#cfdad5;--bg:#f7f8f4}
*{box-sizing:border-box}body{background:var(--bg);color:var(--ink);margin:0;font:16px/1.53 system-ui,sans-serif}
main{max-width:1210px;margin:auto;padding:26px 4vw 54px}header,nav,.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
header{padding-bottom:16px;border-bottom:2px solid var(--ink);font:600 12px monospace;letter-spacing:1.5px}
h1,h2,h3,p{margin:0 0 .6em}h1,h2{font-family:Georgia,serif;font-weight:400;line-height:1.09;letter-spacing:-.035em}
h1{font-size:clamp(40px,5.3vw,72px);margin:32px 0 14px}h2{font-size:32px;margin-top:36px}h3{font-size:17px}
.lead{font-size:18px;color:#384d51;max-width:800px}a{color:var(--blue)}.cards,.split{display:grid;gap:16px;margin:23px 0;grid-template-columns:repeat(3,1fr)}.split{grid-template-columns:repeat(2,minmax(0,1fr))}
section,.card{background:white;padding:19px;border:1px solid var(--line);border-radius:9px}.card b{font:36px Georgia;letter-spacing:-1px;display:block;color:var(--green)}small,.muted,summary{color:#496168;font-size:14px}
label{font-weight:600}input,select,button{font:inherit;background:#fff;color:var(--ink);border:1px solid #8ea59e;border-radius:5px;padding:8px 11px;max-width:100%}
button,summary{cursor:pointer}button:hover,button[aria-pressed=true]{background:var(--ink);color:#fff}button:disabled{opacity:.4;cursor:auto}nav{justify-content:flex-start;margin:14px 0}
table{width:100%;border-collapse:collapse;text-align:left;font-size:14px}th,td{padding:10px;border-bottom:1px solid var(--line);vertical-align:top}th{background:#e9eeeb;position:sticky;top:0}td:nth-child(-n+2),code,ol{font:13px/1.55 ui-monospace,monospace;overflow-wrap:anywhere}.scroll{overflow:auto;max-height:570px;border:1px solid var(--line);margin:14px 0;background:#fff}.scroll td{min-width:78px}.scroll td:nth-child(-n+2){min-width:215px}section{min-width:0}section td,section th{padding:7px 4px}section th{font-size:13px}
.ok{color:var(--green)}.bad{color:var(--rust);font-weight:600}.formula{font:21px/1.5 Georgia,serif;margin:15px 0;padding:12px 15px;background:#eef4ee;border-left:3px solid var(--green);overflow-wrap:anywhere}
ol{margin:10px 0;padding-left:28px}li{padding:4px}li:last-child{background:#e2f4ea;font-weight:bold}details{margin-top:14px}summary{font-weight:650}input{flex:1;min-width:180px}footer{margin-top:35px;border-top:1px solid var(--line);padding-top:20px}svg{width:100%;height:auto}#source{font-size:14px}#hint{min-height:40px}.meter{font:14px monospace}.pill{font-size:12px;font-weight:700;letter-spacing:1px;color:var(--green)}
@media(max-width:680px){.cards,.split{grid-template-columns:1fr;gap:9px}.card b{font-size:30px}.card{padding:12px}main{padding:16px}header{font-size:11px}section{padding:14px}.bar{gap:7px}}
</style><main><header><span>ZATOR &nbsp; / &nbsp; CODING THEORY</span><span>LEAN &nbsp;·&nbsp; 14 DEC 2026</span></header>
<h1>What survived the renaming?</h1>
<p class="lead">Two formal proofs share a large body of arithmetic. We hid their opaque identifiers and matched declarations by their types, the results they use and the results that use them.</p>
<div class=cards><div class=card><b>19,523 / 20,278</b>Shared identifiers recovered<br><small>96.28% of eligible shared names</small></div>
<div class=card><b>+7,045</b>Matches added by graph context<br><small>Zero added after rewiring the graph</small></div>
<div class=card><b>16</b>Different names, same type digest<br><small>Nine unique in both candidate sets</small></div></div>
<div class=split><section>
<h3>How much does each channel recover?</h3>
<svg viewBox="0 0 440 193" role="img" aria-label="Shared names recovered out of 20278. Exact type and body reference sets 7724, type alone 12478, type then graph 19523, type then scrambled graph 12478.">
<g font-family="system-ui" font-size="13" fill="#203c42">
<text x="0" y="17">Type and body references, exact</text><text x="436" y="17" text-anchor="end">7,724</text>
<text x="0" y="65">Type references alone</text><text x="436" y="65" text-anchor="end">12,478</text>
<text x="0" y="113">Type, then graph context</text><text x="436" y="113" text-anchor="end">19,523</text>
<text x="0" y="161">Type, then scrambled graph</text><text x="436" y="161" text-anchor="end">12,478</text></g>
<path d="M0 31H436 M0 79H436 M0 127H436 M0 175H436" stroke="#e6edea" stroke-width="10"/>
<path d="M0 31H166.1 M0 79H268.3 M0 175H268.3" stroke="#7a96ac" stroke-width="10"/>
<path d="M0 127H419.8" stroke="#00705b" stroke-width="10"/></svg>
<p class=muted>Candidate declarations end in a six-digit v or w identifier and are public definitions or theorems reachable in the exports. Both projects reuse code. This measures correspondence inside this release.</p>
</section><section><h3>Two independent checks on 19,567 predictions</h3>
<table><thead><tr><th>Identifier</th><th>Same type</th><th>Different type</th></tr></thead><tbody><tr><td>Same</td><td>19,485</td><td>38</td></tr><tr><td>Different</td><td class=ok>16</td><td>28</td></tr></tbody></table>
<p style="margin-top:18px">The type check compares exported syntax with binder names erased and referenced constant names retained. It uses information withheld from graph matching.</p>
<p class=muted>Equal type hashes do not establish equal implementations. Differing hashes can reflect alternative presentations of equivalent mathematics.</p></section></div>
<h2>Follow a recovered lemma</h2>
<p>The first graph pass coupled the rational abc estimate with a differently named result in the extended Riemann hypothesis (ERH) proof. Each type occurred once in its candidate set. Each step below follows a constant referenced by the preceding declaration’s value.</p>
<div class=split id=paths></div>
<section><span class=pill>INDEPENDENT DERIVATION &nbsp; / &nbsp; NOT LEAN-CHECKED</span>
<h2 style="margin:13px 0">The cost of snapping a Gaussian threshold</h2>
<p>Both lemmas bound an integral of negative degree by integrated binary entropy. Write σ for the Gaussian scale, δ for the grid spacing, and θ for its offset. For an observation X, let Y be X rounded down to the grid. The event that X reaches a threshold rounded up is exactly the event that Y reaches the original threshold.</p>
<div class=formula>D ≤ ∫ H(Pr[Y ≥ t]) dt ≤ (π / √3) σ + δ log 2 ≤ (π / √3)(σ + δ)</div>
<p>The local sufficient coefficient drops from 31.1904 to 1.8138. This does not change either final theorem or the full package of inequalities using the constant 2,000.</p>
<details><summary>Read the argument</summary><p>For any finite-variance law with quantile Q, integrate binary entropy by writing H(p) as the integral of log(u/(1−u)) from p to 1. Subtract a fixed threshold to make the exchange of integrals absolutely convergent. The resulting expression is the inner product of Q and log(u/(1−u)) on the unit interval.</p>
<p>The log odds have mean zero and norm π/√3. Cauchy–Schwarz gives the first coefficient. Rounding down changes the quantile by an amount between −δ and zero. The absolute integral of the log odds over either half of the unit interval is log 2. Clipping sets exterior contributions to zero.</p></details></section>
<h2>Search the recovered pairs</h2><nav><button id=deep aria-pressed=true>Proof dependencies</button><button id=surface aria-pressed=false>Public definitions</button></nav>
<div class=bar><input type=search id=q placeholder="Search either name, such as w702102" aria-label="Search names"><select id=filter aria-label="Filter rows"></select><button id=csv>Save filtered TSV</button></div>
<p id=hint class=muted style="margin-top:12px"></p>
<div class=scroll><table><thead id=head></thead><tbody id=body></tbody></table></div>
<div class=bar><span class=meter id=count></span><div><button id=prev>Previous</button> <button id=next>Next</button></div></div>
<footer id=source>Sources &nbsp; <a href="https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html">MIT source archives</a> · <a href="https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html">Rational abc</a> · <a href="https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html">ERH</a> · <a href="https://www.mdpi.com/1099-4300/22/1/91">Cumulative paired entropy</a>
<p class=muted style="margin-top:12px">This analysis reads the published proof exports. It performs no kernel recheck. The accompanying package includes source hashes, evidence, code and the full inequality proof.</p></footer>
</main><script>
const M=__DEEP__,A=__PUBLIC__,B=__BRIDGES__,el=id=>document.getElementById(id);
for (let [tag,n,title] of [['abc','w403962.w233010.w619976.w702102','Rational abc'],['erh','w883580.v602443.w601343','ERH']]){
const route=B.value_only_paths[tag][n], s=document.createElement('section'), pair=B.pairs.find(r=>r[tag]==n);
s.innerHTML='<h3>'+title+' · '+(route.length-1)+' edges</h3><small>Module '+pair[tag+'_source'][0].module+' &nbsp; / &nbsp; type '+pair.type_sha256.slice(0,14)+'…</small><ol>'+route.map(x=>'<li>'+x+'</li>').join('')+'</ol>';el('paths').append(s)}
let deep=true,start=0,filtered=[],titles=[],page=40;
function mode(d){deep=d;el('q').value='';el('q').placeholder=d?'Search either name, such as w702102':'Search a definition, such as tower';el('deep').setAttribute('aria-pressed',d);el('surface').setAttribute('aria-pressed',!d);
const opts=d?['All predictions','Different names, same type','Same name, different type','Different names and types','Changed body references','Graph additions']:['All wrapper pairs','Unique match','Still ambiguous','Resolved by context'];
el('filter').replaceChildren(...opts.map((v,i)=>new Option(v,i)));titles=d?['abc','ERH','Name','Type hash','Body refs','First match']:['Public definition','Internal target','Project','Initial','Final','Final candidates'];
el('head').innerHTML='<tr>'+titles.map(t=>'<th>'+t+'</th>').join('')+'</tr>';el('hint').textContent=d?'Body refs compare sets of non-hidden constants in the value. The type hash is an independent syntax check.':'Each row is a published wrapper equality. The decoder could see the two sets of definitions and could not see the wrapper. Ambiguous rows retain every surviving name.';apply()}
function apply(){start=0;const s=el('q').value.trim().toLowerCase(),k=+el('filter').value;
filtered=(deep?M:A).filter(r=>{let [x,y,t,b,w]=r;if(s&&!r.join(' ').toLowerCase().includes(s))return false;
return (deep?[true,x!==y&&t,x===y&&!t,x!==y&&!t,b,w!=='types']:[true,w==='1',w!=='1',+b>1&&w==='1'])[k]});show()}
function disp([x,y,t,b,w,c]){return deep?[x,y,x===y?'Same':'Different',t?'Same':'Different',b?'Changed':'Same',w]:[y,t,x,b,w,c]}
function show(){const table=el('body');table.replaceChildren();for(const r of filtered.slice(start,start+page)){let tr=table.insertRow();for(let val of disp(r)){const td=tr.insertCell();td.textContent=val;if(val==='Different')td.className='bad';if(val==='Same')td.className='ok'}}
el('count').textContent=(filtered.length?start+1:0)+'–'+Math.min(filtered.length,start+page)+' of '+filtered.length.toLocaleString();el('prev').disabled=!start;el('next').disabled=start+page>=filtered.length;table.closest('.scroll').scrollTop=0}
el('q').oninput=apply;el('filter').onchange=apply;el('prev').onclick=()=>{start-=page;show()};el('next').onclick=()=>{start+=page;show()};el('deep').onclick=()=>mode(true);el('surface').onclick=()=>mode(false);
el('csv').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([[titles,...filtered.map(disp)].map(r=>r.join('\t')).join('\n')],{type:'text/tab-separated-values'}));a.download=deep?'proof_pairs.tsv':'definitions.tsv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),500)};mode(true)
</script></html>'''
Path('Zator_Lean_Explorer.html').write_text(page.replace('__DEEP__',asjs(M)).replace('__PUBLIC__',asjs(A)).replace('__BRIDGES__',asjs(B)))
