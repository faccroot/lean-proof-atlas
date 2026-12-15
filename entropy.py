"""Reconstruct the entropy cost of the snapped Gaussian filtration. Standard library only.
Floating point tests are diagnostics. The proof in the note is independent of numerics."""
import math as m, json,random
from pathlib import Path

def H(p):
    if not 0<p<1: return 0.
    return -p*m.log(p)-(1-p)*m.log1p(-p)
def h(t):
    return H(m.erfc(abs(t)/m.sqrt(2))/2)
def coefficient(n):
    # Simpson quadrature on [0,14] doubled by symmetry.
    step=14/n
    return 2*step/3*(h(0)+h(14)+m.fsum((4 if i%2 else 2)*h(step*i) for i in range(1,n)))
def grid(r,phase,clip=None):
    # sigma=1, theta/r=phase, delta=r. A cell ending at t has constant entropy h(t).
    N=m.ceil(14/r)+2
    def cell(j):
        t=(j+phase)*r
        width=r if clip is None else max(0.,min(clip,t)-max(-clip,t-r))
        return width*h(t)
    return m.fsum(cell(j) for j in range(-N,N+1))
def discrete(xs,ps):
    # Integral of H(F) and the quantile pairing using two different formulas.
    val=0;dual=0;p=0;old=xs[0]
    for x,w in zip(xs,ps):
        val+=(x-old)*H(p)
        dual+=x*(H(p)-H(p+w))
        p+=w;old=x
    return val,dual
def run():
    C=coefficient(32768);L=m.pi/m.sqrt(3);g=m.log(2)
    assert abs(C-coefficient(16384))<1e-12
    largest_ratio=0;max_cost=0;tests=0;cliptests=0
    for i in range(-32,41):
        r=2.**(i/4)
        for j in range(41):
            v=grid(r,j/41)
            assert abs(v-C)<=g*r+1e-11
            max_cost=max(max_cost,v/(1+r))
            largest_ratio=max(largest_ratio,abs(v-C)/r)
            tests+=1
            for a in (0.1,1,5):
                assert grid(r,j/41,a)<=v+1e-11
                cliptests+=1
    # Empirical laws, including ties, asymmetry, and mass at grid thresholds.
    rng=random.Random(2411); max_err=0
    for _ in range(2000):
        n=rng.randrange(2,50);xs=sorted(rng.randint(-80,80)/4 for i in range(n))
        ps=[1/n]*n;r=2.**rng.uniform(-3,5);theta=r*rng.choice([0,rng.random()])
        ys=[theta+r*m.floor((x-theta)/r) for x in xs]
        mu=m.fsum(xs)/n; sd=m.sqrt(m.fsum((x-mu)**2 for x in xs)/n)
        a,b=discrete(xs,ps);c,d=discrete(ys,ps)
        max_err=max(max_err,abs(a-b),abs(c-d))
        assert max_err<1e-10 and abs(c-a)<=r*g+1e-10 and a<=L*sd+1e-10
    return dict(gaussian_coefficient=C,logistic_bound=L,old_threshold=m.pi*(3+4*m.sqrt(3)),
        old_over_logistic=(3+4*m.sqrt(3))*m.sqrt(3),old_over_gaussian=m.pi*(3+4*m.sqrt(3))/C,
        grid_tests=tests,clipped_tests=cliptests,empirical_laws=2000,largest_observed_grid_error_per_delta=largest_ratio,
        highest_grid_integral_over_one_plus_delta=max_cost,largest_quantile_identity_error=max_err)
if __name__=='__main__':
    results=run();print(json.dumps(results,indent=2));Path('entropy.json').write_text(json.dumps(results,indent=2))
