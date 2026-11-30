"""Generate publication figures and a data-derived manuscript summary."""
from pathlib import Path
import json,hashlib,math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
from endpoint_cones import left_constant,right_constant

ROOT=Path(__file__).resolve().parents[1]
FIG=ROOT/"paper"/"figures";FIG.mkdir(exist_ok=True)
DATA=ROOT/"data"
mp.mp.dps=90
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":9,"axes.titlesize":10,
                    "axes.labelsize":9,"legend.fontsize":8,"figure.dpi":150,
                    "axes.spines.top":False,"axes.spines.right":False,
                    "savefig.bbox":"tight","pdf.fonttype":42,"ps.fonttype":42})
COLORS=["#164b79","#bd5b25","#2b827c","#76558b"]
def finish(fig,name):
    fig.tight_layout(pad=1.2)
    fig.savefig(FIG/(name+".pdf"),metadata={"CreationDate":None,"ModDate":None,"Creator":"Matplotlib reproducible figure script"})
    fig.savefig(FIG/(name+".png"),dpi=200)
    plt.close(fig)

f=np.logspace(-2,2,300)
fig,axes=plt.subplots(1,2,figsize=(6.6,2.75))
for ax,n in zip(axes,[5,6]):
    ax.semilogx(f,[left_constant(n,x) for x in f],color=COLORS[0],lw=1.8,label="Left endpoint")
    ax.semilogx(f,[right_constant(n,x) for x in f],color=COLORS[1],ls="--",lw=1.8,label="Right endpoint")
    ax.set(xlabel="Cycle affinity $F$",ylabel="Sharp inward slope",title=f"$n={n}$ ({'odd' if n%2 else 'even'})")
    ax.grid(alpha=.18);ax.legend(frameon=False)
finish(fig,"endpoint_slopes")

high=json.loads((DATA/"high_precision.json").read_text())
fig,axes=plt.subplots(1,2,figsize=(6.6,2.9))
for ax,endpoint,dims in zip(axes,["left","right"],[[5,6,11,12],[4,5,8,12]]):
    for color,n in zip(COLORS,dims):
        rows=sorted([r for r in high if r["endpoint"]==endpoint and r["n"]==n and r["F"]=="1"],key=lambda r:float(r["epsilon"]))
        ax.loglog([float(r["epsilon"]) for r in rows],[float(r["relative_slope_error"]) for r in rows],
                  "o-",ms=3.8,color=color,lw=1.2,label=f"$n={n}$")
    ax.set(xlabel=r"Coupling $\varepsilon$",ylabel="Relative slope error",
           title=f"{endpoint.capitalize()} endpoint, $F=1$")
    ax.grid(alpha=.18,which="both");ax.legend(frameon=False,ncol=2)
finish(fig,"convergence")

stress=json.loads((DATA/"multiscale.json").read_text())
fig,axes=plt.subplots(1,2,figsize=(6.6,2.9))
for color,p in zip(COLORS,[1,3,5]):
    rows=sorted([r for r in stress if r["power"]==p],key=lambda r:float(r["epsilon"]))
    eps=[float(r["epsilon"]) for r in rows]
    axes[0].loglog(eps,[float(r["eigenvalue_over_alpha_squared"]) for r in rows],
                   "o-",color=color,ms=4,lw=1.3,label=f"$p={p}$")
    axes[1].loglog(eps,[float(r["actual_relative_error"]) for r in rows],
                   "o-",color=color,ms=4,lw=1.3,label=f"Actual, $p={p}$")
rows=sorted([r for r in stress if r["power"]==5],key=lambda r:float(r["epsilon"]))
axes[1].loglog([float(r["epsilon"]) for r in rows],[float(r["comparison_eta"]) for r in rows],
               "--",color="#333333",lw=1.4,label=r"Bound $\eta$ ($p=5$)")
axes[0].set(xlabel=r"$\varepsilon$",ylabel=r"$|\lambda|/\alpha^2$",title="Several separated time scales")
axes[1].set(xlabel=r"$\varepsilon$",ylabel="Relative comparison error",title="Uniform angular comparison")
for ax in axes:ax.grid(alpha=.18,which="both");ax.legend(frameon=False,fontsize=7.6)
finish(fig,"multiscale")

def sci(x,digits=3):
    x=mp.mpf(x)
    if x==0:return "0"
    e=int(mp.floor(mp.log10(abs(x))))
    mant=mp.mpf(mp.nstr(x/mp.power(10,e),digits))
    if abs(mant)>=10:
        mant/=10
        e+=1
    return mp.nstr(mant,digits,strip_zeros=False)+r"\times10^{"+str(e)+"}"

worst_res=max(mp.mpf(r["eigen_residual_inf"]) for r in high+stress)
last=[r for r in high if r["epsilon"]=="1e-12"]
worst_slope=max(mp.mpf(r["relative_slope_error"]) for r in last)
r=next(r for r in stress if r["power"]==5 and r["epsilon"]=="1e-4")
summary=r"""
Across all 69 high-precision eigenpair computations, the largest recorded
infinity-norm residual was $RESIDUAL$. At $\varepsilon=10^{-12}$ the largest
relative slope error among the 20 endpoint cases was $SLOPE$.
The most unbalanced stress case ($p=5$, $\varepsilon=10^{-4}$) is summarized below.
These are floating-point diagnostics at 90-digit working precision, not
interval certificates.
\begin{center}
\begin{tabular}{lr}
\toprule
Quantity & Recorded value\\
\midrule
Small eigenvalue magnitude $|\lambda|$ & $LAMBDA$\\
First-trace escape scale $\alpha$ & $ALPHA$\\
$|\lambda|/\alpha^2$ & $RATIO$\\
Least trace stationary probability & $PIMIN$\\
Actual relative comparison error & $ACTUAL$\\
Proved comparison bound $\eta$ & $ETA$\\
\bottomrule
\end{tabular}
\end{center}
"""
mapping={"RESIDUAL":sci(worst_res),"SLOPE":sci(worst_slope),
 "LAMBDA":sci(r["abs_eigenvalue"]),"ALPHA":sci(r["trace_exit_scale"]),
 "RATIO":sci(r["eigenvalue_over_alpha_squared"]),
 "PIMIN":sci(r["minimum_stationary_probability"]),
 "ACTUAL":sci(r["actual_relative_error"]),"ETA":sci(r["comparison_eta"])}
for key,value in mapping.items():summary=summary.replace(key,value)
(ROOT/"paper"/"generated_summary.tex").write_text(summary,encoding="utf8")
report={"max_eigen_residual_inf":mp.nstr(worst_res,65),
 "max_relative_slope_error_at_1e_minus_12":mp.nstr(worst_slope,65),
 "extreme_multiscale_case":r,
 "figures":{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(FIG.glob("*"))}}
(ROOT/"audit"/"numerical_report.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf8")
print(json.dumps({"figure_files":len(report["figures"]),"max_residual":report["max_eigen_residual_inf"],
                 "worst_slope_error":report["max_relative_slope_error_at_1e_minus_12"],"stress_case":r},indent=2),flush=True)
