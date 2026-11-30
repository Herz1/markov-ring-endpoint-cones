"""Reproducible numerical illustrations, including a genuinely multiscale audit.
All universal statements are proved in the manuscript, not by this sampling.
"""
import os
os.environ["OMP_NUM_THREADS"]="1"
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
from pathlib import Path
import json,math,time,argparse
import numpy as np
import mpmath as mp
from endpoint_cones import *

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data";DATA.mkdir(exist_ok=True)
mp.mp.dps=90
T0=time.time()

def save(name,rows):
    (DATA/name).write_text(json.dumps(rows,indent=2,sort_keys=True)+"\n",encoding="utf8")
def dec(x):return mp.nstr(x,65)
def announce(**kw): print(json.dumps({"elapsed":round(time.time()-T0,3),**kw}),flush=True)
def mp_sub(a,rows,cols):return mp.matrix([[a[i,j] for j in cols] for i in rows])
def eig_target(a,target):
    ev,vec=mp.eig(a,left=False,right=True)
    k=min(range(len(ev)),key=lambda i:abs(ev[i]-target))
    v=vec[:,k];lam=ev[k]
    residual=max(abs(x) for x in a*v-lam*v)/max(abs(x) for x in v)
    return lam,residual
def floating_grid():
    records=[]
    for endpoint in ["left","right"]:
        dims=range(5,21) if endpoint=="left" else range(4,21)
        for n in dims:
            for F in [.1,1.0,5.0,20.0]:
                denom=n//2 if endpoint=="left" else n-1
                a=F/(2*denom);w=math.exp(a)
                theta=(math.pi/denom if n%2 else 2*math.pi/denom) if endpoint=="left" else 2*math.pi/denom
                if endpoint=="left":
                    gamma=math.cosh(a)*(1-math.cos(theta))+1j*math.sinh(a)*math.sin(theta)
                    bound=left_constant(n,F)
                else:
                    gamma=-(w+1/w)*(1-math.cos(theta))+1j*(w-1/w)*math.sin(theta)
                    bound=right_constant(n,F)
                for epsilon in [1e-2,1e-3,1e-4,1e-5,1e-6]:
                    rates=(left_rates if endpoint=="left" else right_rates)(n,w,epsilon)
                    # The right construction requires all slow exits to remain below the fast exit.
                    if min(rates[2])<0:continue
                    p=np.array(matrix_from_rates(*rates),float)
                    target=(-1 if endpoint=="left" else 1)+epsilon*gamma
                    ev=np.linalg.eigvals(p);lam=ev[np.argmin(abs(ev-target))]
                    denominator=1+lam.real if endpoint=="left" else 1-lam.real
                    slope=abs(lam.imag)/denominator if denominator>0 else None
                    records.append({"endpoint":endpoint,"n":n,"F":F,"epsilon":epsilon,
                         "eigen_real":float(lam.real),"eigen_imag":float(lam.imag),
                         "slope":slope,"sharp_constant":bound,
                         "affinity_error":abs(affinity_log(rates[0],rates[1])-F),
                         "scaled_eigen_error":float(abs((lam-(-1 if endpoint=="left" else 1))/epsilon-gamma))})
        announce(stage="floating_grid",endpoint=endpoint,records=len(records))
    save("floating_grid.json",records)
    return records

def high_precision():
    records=[]
    for endpoint,dims in [("left",[5,6,7,8,11,12]),("right",[4,5,8,12])]:
        for n in dims:
            for fs in ["1","5"]:
                F=mp.mpf(fs)
                s=n//2 if endpoint=="left" else n-1
                a=F/(2*s);w=mp.exp(a)
                theta=(mp.pi/s if n%2 else 2*mp.pi/s) if endpoint=="left" else 2*mp.pi/s
                if endpoint=="left":
                    gamma=mp.cosh(a)*(1-mp.cos(theta))+1j*mp.sinh(a)*mp.sin(theta)
                    bound=mp.tanh(a)/mp.tan(theta/2)
                else:
                    gamma=-(w+1/w)*(1-mp.cos(theta))+1j*(w-1/w)*mp.sin(theta)
                    bound=mp.tanh(a)/mp.tan(theta/2)
                for es in ["1e-4","1e-8","1e-12"]:
                    eps=mp.mpf(es)
                    rates=(left_rates if endpoint=="left" else right_rates)(n,w,eps)
                    p=mp.matrix(matrix_from_rates(*rates))
                    centre=-1 if endpoint=="left" else 1
                    lam,residual=eig_target(p,centre+eps*gamma)
                    displacement=lam-centre
                    slope=abs(mp.im(lam))/(1+mp.re(lam) if endpoint=="left" else 1-mp.re(lam))
                    ferr=abs(sum(mp.log(x) for x in rates[0])-sum(mp.log(x) for x in rates[1])-F)
                    require(residual<mp.mpf("1e-70"),"high precision eigenpair residual")
                    require(ferr<mp.mpf("1e-75"),"high precision affinity")
                    records.append({"endpoint":endpoint,"n":n,"F":fs,"epsilon":es,
                        "eigen_real":dec(mp.re(lam)),"eigen_imag":dec(mp.im(lam)),
                        "slope":dec(slope),"sharp_constant":dec(bound),
                        "relative_slope_error":dec(abs(slope/bound-1)),
                        "scaled_eigen_error":dec(abs(displacement/eps-gamma)),
                        "eigen_residual_inf":dec(residual),"affinity_error":dec(ferr)})
                save("high_precision.json",records)
                announce(stage="high_precision",endpoint=endpoint,n=n,F=fs,records=len(records))
    return records

def multiscale():
    records=[]
    for power in [1,3,5]:
        for es in ["1e-2","1e-3","1e-4"]:
            eps=mp.mpf(es);w=mp.mpf(2)
            r=mp.matrix(hierarchical_generator(eps,power,w))
            c=list(range(0,12,2));d=list(range(1,12,2))
            W=mp_sub(r,c,c);U=mp_sub(r,c,d);V=mp_sub(r,d,c);Z=mp_sub(r,d,d)
            N=(-Z)**-1;J=U*N*V;A=W+J;M=U*N*N*V
            s=len(c)
            eq=A.T.copy()
            for j in range(s):eq[s-1,j]=1
            rhs=mp.matrix([0]*(s-1)+[1]);pi=mp.lu_solve(eq,rhs)
            require(min(pi)>0,"positive stationary distribution")
            T=sum(N[i,i] for i in range(N.rows))
            alpha=max(-A[i,i] for i in range(s));jmax=max(J[i,i] for i in range(s))
            ev,vec=mp.eig(r,left=False,right=True)
            candidates=[i for i,x in enumerate(ev) if mp.im(x)>mp.mpf("1e-60") and mp.re(x)<-mp.mpf("1e-60")]
            require(len(candidates)>0,"hierarchical slow complex mode exists")
            k=min(candidates,key=lambda i:abs(ev[i]));lam=ev[k]
            full=vec[:,k];u=mp.matrix([full[i] for i in c])
            Au=A*u
            mass=sum(pi[i]*(1+M[i,i])*abs(u[i])**2 for i in range(s))
            z=sum(pi[i]*mp.conj(u[i])*Au[i] for i in range(s))/mass
            eta=T*alpha+abs(lam)*T*T*(jmax+alpha)/(1-abs(lam)*T)
            err=abs(lam-z)/abs(lam)
            F=6*mp.log(w)
            cone=mp.tanh(F/(2*s))/mp.tan(mp.pi/s)
            require(abs(lam)*T<1,"resolvent domain")
            require(err<=eta*(1+mp.mpf("1e-45")),"quantitative relative error bound")
            require(abs(mp.im(z))<=cone*(-mp.re(z))*(1+mp.mpf("1e-45")),"stationary numerical sector")
            angle=mp.atan(cone)+mp.asin(eta)
            bound=mp.tan(angle) if eta<1 and angle<mp.pi/2 else mp.inf
            slope=abs(mp.im(lam))/(-mp.re(lam))
            require(slope<=bound*(1+mp.mpf("1e-45")),"finite angular bound")
            residual=max(abs(x) for x in r*full-lam*full)/max(abs(x) for x in full)
            require(residual<mp.mpf("1e-70"),"multiscale eigenpair residual")
            records.append({"n":12,"retained_states":s,"power":power,"epsilon":es,
                "affinity":dec(F),"eigen_real":dec(mp.re(lam)),"eigen_imag":dec(mp.im(lam)),
                "abs_eigenvalue":dec(abs(lam)),"trace_exit_scale":dec(alpha),
                "eigenvalue_over_alpha_squared":dec(abs(lam)/(alpha**2)),
                "minimum_stationary_probability":dec(min(pi)),
                "green_trace":dec(T),"comparison_eta":dec(eta),"actual_relative_error":dec(err),
                "slope":dec(slope),"trace_sector_constant":dec(cone),"finite_angle_bound":dec(bound),
                "eigen_residual_inf":dec(residual)})
            save("multiscale.json",records)
            announce(stage="multiscale",power=power,epsilon=es,eta=dec(eta),pi_min=dec(min(pi)))
    return records

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--part",choices=["all","grid","high","multiscale"],default="all")
    args=parser.parse_args()
    summary={"precision_digits":mp.mp.dps,"numpy_version":np.__version__,"mpmath_version":mp.__version__}
    if args.part in ["all","grid"]:summary["floating_cases"]=len(floating_grid())
    if args.part in ["all","high"]:summary["high_precision_cases"]=len(high_precision())
    if args.part in ["all","multiscale"]:summary["multiscale_cases"]=len(multiscale())
    summary["runtime_seconds"]=round(time.time()-T0,3)
    save("numerical_summary.json",summary)
    announce(stage="finished",**summary)
