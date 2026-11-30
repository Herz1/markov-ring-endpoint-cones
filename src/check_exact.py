"""Exact rational/symbolic audits of the constructions and Schur identities.
These finite checks supplement, and do not replace, the proof in paper/main.tex.
Works with python -O: no acceptance decision uses Python assert.
"""
from pathlib import Path
from fractions import Fraction as Q
import itertools,json,sys,hashlib
import sympy as sp
from endpoint_cones import *

ROOT=Path(__file__).resolve().parents[1]

def S(x): return sp.Rational(x.numerator,x.denominator) if isinstance(x,Q) else sp.sympify(x)
def mat(x): return sp.Matrix([[S(v) for v in row] for row in x])
def is_zero(a): return all(sp.cancel(x)==0 for x in a)
def need_zero(a,msg):require(is_zero(a),msg)
def trace_generator(r,c):
    d=[i for i in range(r.rows) if i not in c]
    e=r.extract(c,c);u=r.extract(c,d);v=r.extract(d,c);z=r.extract(d,d)
    n=(-z).inv()
    return e+u*n*v,n,u,v

def run():
    log={"schema":1,"arithmetic":"exact SymPy rationals and symbolic derivatives",
         "left_cases":[],"right_cases":[],"trace_cases":[],"negative_controls":[]}
    eps=sp.Symbol("epsilon",real=True)
    for n,w,t in itertools.product(range(3,17),[Q(3,2),Q(2)],[Q(0),Q(2,3)]):
        ws=S(w);ts=S(t)
        p=mat(left_matrix(n,ws,eps,ts))
        p0=p.subs(eps,0)
        deriv=p.diff(eps).subs(eps,0)
        e,l=map(mat,left_embedding(n,Q(1)))
        need_zero(l*e-sp.eye(n//2),"left dual normalization")
        need_zero(p0*e+e,"right -1 eigenspace")
        need_zero(l*p0+l,"left -1 eigenspace")
        need_zero(deriv-mat(left_derivative(n,w,t)),"independent symbolic derivative")
        expected=mat(left_effective(n,w,t))
        need_zero(l*deriv*e-expected,"effective displacement")
        fp,bp,diag=left_rates(n,w,Q(1,1000),t)
        ratio=sp.prod(map(S,fp))/sp.prod(map(S,bp))
        require(ratio==S(w)**(2*(n//2)),"exact fixed affinity")
        require(all(x>0 for x in fp+bp),"strictly positive rates")
        require(all(a+b+d==1 for a,b,d in zip(fp,bp,diag)),"stochastic rows")
        require(min(diag)==0,"maximum escape rate is one")
        log["left_cases"].append({"n":n,"w":str(w),"holding":str(t),
            "affinity_ratio":str(ratio),"effective_sha256":hashlib.sha256(str(expected).encode()).hexdigest()})
    for n,w,g in itertools.product(range(3,15),[Q(3,2),Q(2)],[Q(1),Q(1,7)]):
        s=n-1
        p=mat(right_matrix(n,S(w),eps,S(g)))
        r=p-sp.eye(n)
        r0=r.subs(eps,0);deriv=r.diff(eps).subs(eps,0)
        e=sp.zeros(n,s);e[:s,:]=sp.eye(s)
        e[n-1,0]+=sp.Rational(1,2);e[n-1,s-1]+=sp.Rational(1,2)
        l=sp.zeros(s,n);l[:,:s]=sp.eye(s)
        target=mat(right_effective(n,w,g))
        need_zero(r0*e,"right-endpoint kernel")
        need_zero(l*r0,"right-endpoint left kernel")
        need_zero(l*e-sp.eye(s),"right dual")
        need_zero(l*deriv*e-target,"right compression")
        a,nn,u,v=trace_generator(r,list(range(s)))
        need_zero(a-eps*target,"exact zero-frequency trace")
        fp,bp,diag=right_rates(n,w,Q(1,1000),g)
        ratio=sp.prod(map(S,fp))/sp.prod(map(S,bp))
        require(ratio==S(w)**(2*s),"right exact affinity")
        require(min(diag)==0 and max(diag)<1,"right normalization")
        log["right_cases"].append({"n":n,"w":str(w),"row_slowdown":str(g),"affinity_ratio":str(ratio)})
    for n in range(5,15):
        for seed in range(3):
            fp=[Q(1+((i*7+seed*3)%11),3+((i+seed)%5)) for i in range(n)]
            bp=[Q(2+((i*5+seed)%13),4+((i+2*seed)%7)) for i in range(n)]
            r=mat(matrix_from_rates(fp,bp,generator=True))
            c=list(range(0,n,2))
            a,nn,u,v=trace_generator(r,c)
            s=len(c);d=nn.rows;t=sp.trace(nn)
            need_zero(a*sp.ones(s,1),"trace row sums")
            ratio=sp.prod(a[i,(i+1)%s]/a[i,(i-1)%s] for i in range(s))
            original=sp.prod(S(fp[i])/S(bp[i]) for i in range(n))
            require(ratio==original,"trace preserves cycle affinity")
            require(all(a[i,j]>=0 for i in range(s) for j in range(s) if i!=j),"trace Metzler")
            require(all(a[i,j]==0 for i in range(s) for j in range(s)
                        if j not in [i,(i-1)%s,(i+1)%s]),"trace ring topology")
            require(all(x>=0 for x in nn),"nonnegative Green kernel")
            for i,k,j in itertools.product(range(d),repeat=3):
                require(nn[i,k]*nn[k,j]<=nn[k,k]*nn[i,j],"Green product domination")
            require(all(x>=0 for x in t*nn-nn**2),"N squared domination")
            require(all(x>=0 for x in t*t*nn-nn**3),"N cubed domination")
            mass=u*nn**2*v;jump=u*nn*v
            for i,j in itertools.product(range(s),repeat=2):
                if i!=j:
                    require(jump[i,j]<=a[i,j],"Schur offdiagonal domination")
                    require(mass[i,j]<=t*a[i,j],"mass offdiagonal domination")
            log["trace_cases"].append({"n":n,"retained":c,"seed":seed,
                "affinity_ratio":str(ratio),"green_trace":str(t)})
    # Negative controls distinguish signs and conventions that can silently alter the result.
    w=Q(2);n=5
    correct=mat(left_effective(n,w))
    periodic=mat(left_effective(4,w))
    require(correct!=periodic,"antiperiodic and periodic shifts must be distinguished")
    log["negative_controls"].append("odd-to-even boundary-sign substitution rejected")
    fp,bp,diag=left_rates(7,Q(2),Q(1,1000))
    badfp=fp.copy();badfp[0]*=Q(11,10)
    bad_ratio=sp.prod(map(S,badfp))/sp.prod(map(S,bp))
    require(bad_ratio!=2**6,"changed affinity must be detected")
    log["negative_controls"].append("single-rate perturbation breaks the exact-affinity identity")
    require(not is_zero(mat(left_derivative(5,Q(2)))-mat(left_derivative(5,Q(2),Q(1)))),"holding derivative differs")
    log["negative_controls"].append("omitting the holding mass shift rejected")
    lazy_eps=Q(1,1000)
    lazy_fp=[lazy_eps*Q(3,4)]*5
    lazy_bp=[lazy_eps*Q(1,4)]*5
    lazy_diag=[Q(1)-lazy_eps]*5
    require(sp.prod(lazy_fp[i]/lazy_bp[i] for i in range(5))==3**5,"lazy family preserves affinity")
    require(min(lazy_diag)>0,"arbitrary holding must fail the zero-minimum-diagonal domain")
    log["negative_controls"].append("arbitrary lazification fails maximum-escape normalization")
    log["counts"]={key:len(log[key]) for key in ["left_cases","right_cases","trace_cases","negative_controls"]}
    out=ROOT/"audit"/"exact_audit.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(log,indent=2,sort_keys=True)+"\n",encoding="utf8")
    print(json.dumps({"status":"passed",**log["counts"],"output":str(out)}),flush=True)

if __name__=="__main__": run()
