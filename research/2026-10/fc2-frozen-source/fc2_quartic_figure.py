#!/usr/bin/env python3
"""Exact quartic identities and a numerical inverse-tree illustration.

The exact checks use Fraction arithmetic in Q(i, sqrt(7)) and a small
Laurent-polynomial ring.  NumPy root tracking is used only for the figure.
The half-plane proof, not the numerical figure, establishes the topology.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import json
import math

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


@dataclass(frozen=True)
class K:
    """a + b sqrt(7) + c i + d i sqrt(7), with exact rational coefficients."""
    v: tuple[Q, Q, Q, Q]

    @staticmethod
    def coerce(x):
        if isinstance(x, K):
            return x
        return K((Q(x), Q(0), Q(0), Q(0)))

    def __add__(self, other):
        other = K.coerce(other)
        return K(tuple(a+b for a, b in zip(self.v, other.v)))

    __radd__ = __add__

    def __neg__(self):
        return K(tuple(-a for a in self.v))

    def __sub__(self, other):
        return self + (-K.coerce(other))

    def __rsub__(self, other):
        return K.coerce(other) - self

    def __mul__(self, other):
        other = K.coerce(other)
        out = [Q(0)] * 4
        for p, a in enumerate(self.v):
            for q, b in enumerate(other.v):
                s = (p & 1) + (q & 1)
                i = (p >> 1) + (q >> 1)
                idx = (s % 2) + 2*(i % 2)
                out[idx] += a*b * (7 if s == 2 else 1) * (-1 if i == 2 else 1)
        return K(tuple(out))

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        scalar = Q(scalar)
        return K(tuple(a/scalar for a in self.v))

    def __pow__(self, n):
        if n < 0:
            raise ValueError("Only nonnegative powers are needed")
        out, a = K.coerce(1), self
        while n:
            if n & 1:
                out = out*a
            a, n = a*a, n//2
        return out

    def complex(self):
        a, b, c, d = map(float, self.v)
        return complex(a+b*math.sqrt(7), c+d*math.sqrt(7))

    def text(self):
        labels = ["1", "sqrt(7)", "i", "i*sqrt(7)"]
        return " + ".join(f"({a})*{label}" for a, label in zip(self.v, labels) if a) or "0"


ZERO, ONE = K.coerce(0), K.coerce(1)
I = K((Q(0), Q(0), Q(1), Q(0)))
S = K((Q(0), Q(1), Q(0), Q(0)))


def trim(p):
    p = list(map(K.coerce, p))
    while len(p) > 1 and p[-1] == ZERO:
        p.pop()
    return p


def padd(a, b):
    out = [ZERO] * max(len(a), len(b))
    for j, x in enumerate(a): out[j] = out[j]+x
    for j, x in enumerate(b): out[j] = out[j]+x
    return trim(out)


def pmul(a, b):
    out = [ZERO] * (len(a)+len(b)-1)
    for j, x in enumerate(a):
        for k, y in enumerate(b): out[j+k] = out[j+k]+x*y
    return trim(out)


def pscale(p, a): return trim([a*x for x in p])
def pdiff(p): return trim([j*p[j] for j in range(1, len(p))] or [ZERO])


def peval(p, z):
    out = ZERO
    for a in reversed(p): out = out*z+a
    return out


# Laurent polynomials in a,b. Negative a exponents are allowed.
def ladd(*items):
    out = {}
    for item in items:
        for key, value in item.items(): out[key] = out.get(key, Q(0))+value
    return {k: v for k, v in out.items() if v}


def lmul(p, q):
    out = {}
    for (a,b), x in p.items():
        for (c,d), y in q.items():
            key = (a+c,b+d)
            out[key] = out.get(key,Q(0))+x*y
    return {k: v for k, v in out.items() if v}


def lp(p, n):
    out = {(0,0): Q(1)}
    for _ in range(n): out = lmul(out,p)
    return out


def exact_checks():
    checks = []
    def check(name, condition):
        assert condition, name
        checks.append({"name": name, "status": "PASS"})

    z = [ZERO, ONE]
    u = [K.coerce(-Q(1,4)), ZERO, ONE]
    B = padd(pmul(u,u), pmul(pscale(z,I),u))
    expected = list(map(K.coerce, [Q(1,16), -I/4, -Q(1,2), I, 1]))
    check("Expanded normalized quartic", B == expected)
    factored_derivative = pmul([I/2,ONE], [K.coerce(-Q(1,2)), I, K.coerce(4)])
    check("B'(z)=(z+i/2)(4z^2+iz-1/2)", pdiff(B)==factored_derivative)

    c0, cp, cm = -I/2, (S-I)/8, (-S-I)/8
    wm, wp = (13-7*I*S)/512, (13+7*I*S)/512
    for name, c, w in [("c0",c0,ZERO),("c_plus",cp,wm),("c_minus",cm,wp)]:
        check(f"Critical point {name}",peval(pdiff(B),c)==ZERO)
        check(f"Exact critical value at {name}",peval(B,c)==w)
    check("Three distinct critical values",len({ZERO,wm,wp})==3)

    C = [a*(I**j) for j,a in enumerate(B)]
    Cfactor = pmul([K.coerce(Q(1,4)),ZERO,ONE], pmul([K.coerce(Q(1,2)),ONE],[K.coerce(Q(1,2)),ONE]))
    check("B(iy)=(y^2+1/4)(y+1/2)^2",C==Cfactor)
    Cp_factor = pmul([K.coerce(Q(1,2)),ONE],[K.coerce(Q(1,2)),ONE,K.coerce(4)])
    check("C'(y)=(y+1/2)(4y^2+y+1/2)",pdiff(C)==Cp_factor)
    check("Quadratic factor has positive leading coefficient and negative discriminant",4>0 and Q(1)-4*4*Q(1,2)==-7)
    h = list(map(K.coerce,[Q(1,4),Q(1,2),1,1]))
    check("h(-1)<0<h(-1/2)",peval(h,K.coerce(-1))==K.coerce(-Q(1,4)) and peval(h,K.coerce(-Q(1,2)))==K.coerce(Q(1,8)))
    check("h' is strictly positive: leading coefficient 3, discriminant -2",3>0 and Q(2)**2-4*3*Q(1,2)==-2)
    check("Endpoint values vanish",peval(B,K.coerce(-Q(1,2)))==ZERO and peval(B,K.coerce(Q(1,2)))==ZERO)
    check("Endpoint derivatives both equal i/2",peval(pdiff(B),K.coerce(-Q(1,2)))==I/2 and peval(pdiff(B),K.coerce(Q(1,2)))==I/2)
    c=(ONE-I)/2
    check("Endpoint derivative normalization: -c^2=(1-c)^2",-(c**2)==(ONE-c)**2)

    # For A-V=a(z^2-1/4)^2+b z(z^2-1/4), the depressed center is z=-b/(4a).
    la, lb = {(1,0):Q(1)}, {(0,1):Q(1)}
    zstar={(-1,1):-Q(1,4)}
    deriv=ladd(lmul({(1,0):Q(4)},lp(zstar,3)),lmul({(0,1):Q(3)},lp(zstar,2)),lmul({(1,0):-Q(1)},zstar),{(0,1):-Q(1,4)})
    check("Symbolic depressed-center identity: 8a^2 A'(e*)=b^3",lmul({(2,0):Q(8)},deriv)=={(0,3):Q(1)})
    return B, checks, {"c0":c0,"c_plus":cp,"c_minus":cm,"w_minus":wm,"w_plus":wp}


def Bcomplex(z):
    return (z*z-.25)**2+1j*z*(z*z-.25)


def track_arm(b, leaf, center, samples=721):
    permutations4=list(permutations(range(4)))
    # Clustering near the critical endpoint resolves the square-root turn.
    u=np.linspace(0,1,samples)
    s=1-(1-u)**2
    values=b+s*(leaf-b)
    roots=np.zeros((samples,4),dtype=complex)
    roots[0]=center
    for k,w in enumerate(values[1:],1):
        candidates=np.roots([1,1j,-.5,-.25j,.0625-w])
        perm=min(permutations4,key=lambda p:sum(abs(candidates[p[j]]-roots[k-1,j])**2 for j in range(4)))
        roots[k]=candidates[list(perm)]
    return values,roots


def add_arrow(ax, curve, reverse=False, k=.48, span=.055, color="#006b70"):
    n=len(curve)
    a=max(0,int((k-span)*n)); b=min(n-1,int((k+span)*n))
    if reverse:a,b=b,a
    ax.annotate("",xy=(curve[b].real,curve[b].imag),xytext=(curve[a].real,curve[a].imag),
                arrowprops=dict(arrowstyle="-|>",color=color,lw=1.35,mutation_scale=11),zorder=6)


def make_figure(outdir, exact):
    b=1/16
    roots=np.roots([1,1j,-.5,-.25j,0])
    # Label order: left, zero, right, lower imaginary.
    left=roots[np.argmin(roots.real)]
    right=roots[np.argmax(roots.real)]
    zero=roots[np.argmin(abs(roots))]
    lower=roots[np.argmin(roots.imag)]
    center=np.array([left,zero,right,lower])
    leaves={"real":0j,"upper":exact["w_plus"].complex(),"lower":exact["w_minus"].complex()}
    tracks={name:track_arm(b,w,center) for name,w in leaves.items()}
    cp=exact["c_plus"].complex(); cm=exact["c_minus"].complex(); c0=-.5j

    residual=max(float(np.max(abs(Bcomplex(rr)-vv[:,None]))) for vv,rr in tracks.values())
    assert residual<1e-11, residual
    real=tracks["real"][1]; upper=tracks["upper"][1]; lowertracks=tracks["lower"][1]
    assert abs(real[-1,0]+.5)<1e-7 and abs(real[-1,2]-.5)<1e-7
    assert abs(upper[-1,0]-cm)<1e-6 and abs(upper[-1,1]-cm)<1e-6
    assert abs(lowertracks[-1,1]-cp)<1e-6 and abs(lowertracks[-1,2]-cp)<1e-6
    assert np.min(lowertracks[1:,[1,2]].real)>0
    assert np.max(lowertracks[1:,[0,3]].real)<0
    assert np.min(upper[1:,[2,3]].real)>0
    assert np.max(upper[1:,[0,1]].real)<0

    # Snap the illustrated double endpoints to their exact coordinates.
    for name,critical in [("real",c0),("upper",cm),("lower",cp)]:
        rr=tracks[name][1]
        for j in range(4):
            if abs(rr[-1,j]-critical)<1e-6:rr[-1,j]=critical
    real[-1,0],real[-1,2]=-.5,.5

    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10.5,
                         "mathtext.fontset":"stix","pdf.fonttype":42,"ps.fonttype":42,
                         "axes.labelsize":12,"axes.titlesize":13,
                         "savefig.facecolor":"white","figure.facecolor":"white"})
    fig,(ax0,ax1)=plt.subplots(1,2,figsize=(8.8,5.4),gridspec_kw={"width_ratios":[.85,1.15]})
    fig.subplots_adjust(left=.075,right=.975,bottom=.27,top=.835,wspace=.22)
    teal="#006b70"; gray="#b8c1ca"; ink="#172b3a"; orange="#bb4b24"
    fig.suptitle(r"$B(z)=(z^2-\frac{1}{4})^2+iz(z^2-\frac{1}{4})$",fontsize=18,y=.953)
    ax0.set_title("(a) A star in the value plane",loc="left",pad=15)
    ax1.set_title("(b) Its inverse tree under $B$",loc="left",pad=15)
    for ax in (ax0,ax1):
        ax.set_aspect("equal",adjustable="box")
        ax.set_anchor("N")
        ax.spines[["top","right"]].set_visible(False)
        ax.spines[["left","bottom"]].set_color("#98a2b3")
        ax.tick_params(colors="#475467",labelsize=9.5)
        ax.grid(False)

    for w in leaves.values():ax0.plot([b,w.real],[0,w.imag],color=teal,lw=2.3,zorder=2)
    ax0.scatter([b],[0],s=48,color=ink,zorder=5)
    ax0.scatter([0],[0],s=55,color=orange,zorder=5)
    ax0.scatter([leaves["upper"].real,leaves["lower"].real],[leaves["upper"].imag,leaves["lower"].imag],s=55,color=orange,zorder=5)
    ax0.annotate(r"$b=\frac{1}{16}$",xy=(b,0),xytext=(b+.0015,.007),fontsize=12,color=ink,ha="center")
    ax0.annotate(r"$0$",xy=(0,0),xytext=(-.007,-.007),fontsize=12,color=ink)
    ax0.annotate(r"$w_+$",xy=(leaves["upper"].real,leaves["upper"].imag),xytext=(.0254,.0435),ha="center",fontsize=13,color=ink)
    ax0.annotate(r"$w_-$",xy=(leaves["lower"].real,leaves["lower"].imag),xytext=(.0254,-.047),ha="center",fontsize=13,color=ink)
    ax0.set_xlim(-.016,.083);ax0.set_ylim(-.052,.052)
    ax0.set_xticks([0,.02,.04,.06,.08]);ax0.set_yticks([-.04,-.02,0,.02,.04])
    ax0.set_xlabel(r"$\operatorname{Re}w$");ax0.set_ylabel(r"$\operatorname{Im}w$")

    ax1.axvline(0,color="#dce1e6",lw=.9,ls=(0,(2,3)),zorder=0)
    for _,rr in tracks.values():
        for j in range(4):ax1.plot(rr[:,j].real,rr[:,j].imag,color=gray,lw=1.3,zorder=1)
    highlighted=[("real",0,True),("upper",0,False),("upper",1,True),
                 ("lower",1,False),("lower",2,True),("real",2,False)]
    for name,j,reverse in highlighted:
        curve=tracks[name][1][:,j]
        ax1.plot(curve.real,curve.imag,color=teal,lw=3.0,zorder=3)
    for name,j,reverse in [("upper",1,True),("lower",1,False),("upper",0,False),("lower",2,True)]:
        add_arrow(ax1,tracks[name][1][:,j],reverse,k=.48,color=teal)
    ax1.scatter(center.real,center.imag,s=34,facecolors="white",edgecolors=ink,linewidths=1.05,zorder=7)
    ax1.scatter([-.5,.5],[0,0],s=55,color=ink,zorder=8)
    ax1.scatter([c0.real,cm.real,cp.real],[c0.imag,cm.imag,cp.imag],s=55,color=orange,zorder=8)
    ax1.annotate(r"$-\frac{1}{2}$",(-.5,0),xytext=(-.505,.064),ha="center",fontsize=13,color=ink)
    ax1.annotate(r"$+\frac{1}{2}$",(.5,0),xytext=(.505,.064),ha="center",fontsize=13,color=ink)
    ax1.annotate(r"$z=0$",(0,0),xytext=(0,.072),ha="center",fontsize=12,color=ink)
    ax1.annotate(r"$c_-$",(cm.real,cm.imag),xytext=(-.25,-.233),ha="center",fontsize=13,color=orange,
                 arrowprops=dict(arrowstyle="-",lw=.7,color=orange,shrinkA=3,shrinkB=6))
    ax1.annotate(r"$c_+$",(cp.real,cp.imag),xytext=(.25,-.233),ha="center",fontsize=13,color=orange,
                 arrowprops=dict(arrowstyle="-",lw=.7,color=orange,shrinkA=3,shrinkB=6))
    ax1.annotate(r"$c_0=-\frac{i}{2}$",(0,-.5),xytext=(.075,-.50),va="center",fontsize=12,color=orange)
    ax1.annotate(r"$iy_0$",(lower.real,lower.imag),xytext=(.075,lower.imag-.014),fontsize=12,color=ink)
    ax1.annotate(r"$L$",(left.real,left.imag),xytext=(-.628,-.155),fontsize=12,color=ink)
    ax1.annotate(r"$R$",(right.real,right.imag),xytext=(.60,-.155),fontsize=12,color=ink)
    ax1.set_xlim(-.68,.68);ax1.set_ylim(-.875,.19)
    ax1.set_xticks([-.6,-.3,0,.3,.6]);ax1.set_yticks([-.8,-.6,-.4,-.2,0])
    ax1.set_xlabel(r"$\operatorname{Re}z$");ax1.set_ylabel(r"$\operatorname{Im}z$")
    legend=[Line2D([0],[0],color=teal,lw=3,label="Actual endpoint path"),
            Line2D([0],[0],color=gray,lw=1.5,label="Other inverse branches"),
            Line2D([0],[0],marker="o",color="none",markerfacecolor=orange,markeredgecolor=orange,markersize=6,label="Critical point / value")]
    fig.legend(handles=legend,loc="lower center",bbox_to_anchor=(.53,.116),ncol=3,frameon=False,fontsize=10.5,columnspacing=2.0,handlelength=2.5)
    fig.text(.5,.079,r"The thick path visits both $c_-$ and $c_+$; it does not visit $c_0$.",ha="center",fontsize=11,color=ink)
    fig.text(.5,.039,"Numerical illustration; the inverse-tree topology is proved algebraically in the text.",ha="center",fontsize=9.5,color="#667085")
    pdf=outdir/"fc2_quartic_inverse_tree.pdf";png=outdir/"fc2_quartic_inverse_tree.png"
    fig.savefig(pdf,bbox_inches="tight",pad_inches=.12,metadata={"Title":"Quartic inverse tree for FC(2)","Author":"Christopher D. Long","Subject":"Numerical illustration with independent exact algebraic checks"})
    fig.savefig(png,dpi=260,bbox_inches="tight",pad_inches=.12)
    plt.close(fig)
    return {"maximum_polynomial_residual":residual,"samples_per_arm":721,
            "center_roots":{name:{"real":float(z.real),"imag":float(z.imag)} for name,z in zip(["L","zero","R","lower_imaginary"],center)},
            "numerical_attachment_checks":"PASS; illustration only",
            "figure_pdf":str(pdf),"figure_png":str(png)}


def main():
    outdir=Path(__file__).resolve().parent
    _,checks,exact=exact_checks()
    plot=make_figure(outdir,exact)
    report={"exact_arithmetic":"Fraction arithmetic in Q(i,sqrt(7)); Laurent arithmetic in Q[a,a^-1,b]",
            "exact_checks":checks,"exact_critical_data":{k:v.text() for k,v in exact.items()},
            "numerical_illustration":plot,
            "scope":"The exact identities and numerical attachment checks are verified by this script. The general topological conclusion uses the algebraic half-plane proof in the manuscript."}
    reportpath=outdir/"fc2_quartic_verification.json"
    reportpath.write_text(json.dumps(report,indent=2)+"\n")
    print(f"PASS: {len(checks)} exact symbolic checks")
    print(f"Maximum root residual: {plot['maximum_polynomial_residual']:.3g}")
    print(plot["figure_pdf"])
    print(plot["figure_png"])
    print(reportpath)


if __name__=="__main__":main()
