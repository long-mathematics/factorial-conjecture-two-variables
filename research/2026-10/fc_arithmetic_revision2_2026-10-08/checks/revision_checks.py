#!/usr/bin/env python3
"""Exact regression checks added in revision 2 of the FC arithmetic draft.

Run alongside the preserved audit_checks.py with Python 3 and SymPy:
    python revision_checks.py --output revision_results.json
The assertions test finite samples of identities; they do not certify theorems.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from dataclasses import dataclass
from itertools import product
from math import factorial, comb
from pathlib import Path
import json
import random
import sympy as sp
import audit_checks as base

COUNTS: dict[str,int] = defaultdict(int)

def check(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)
    COUNTS[label] += 1

def scalar_product(xs):
    out = 1
    for x in xs:
        out *= x
    return out

def clean(f, p):
    return {a:c%p for a,c in f.items() if c%p}

def univariate_mul(f,g,p):
    out=defaultdict(int)
    for i,a in f.items():
        for j,b in g.items(): out[i+j] += a*b
    return clean(out,p)

def R_mul(f,g,p):
    """Multiply in A_Z[T]; keys are (T degree, Z exponent tuple)."""
    out=defaultdict(int)
    for (i,a),c in f.items():
        for (j,b),d in g.items():
            e=tuple(x+y for x,y in zip(a,b))
            if all(x<p for x in e): out[i+j,e] += c*d
    return clean(out,p)

def R_power(f,n,s,p):
    out={(0,(0,)*s):1}
    for _ in range(n): out=R_mul(out,f,p)
    return out

def apply_L(E,p):
    out=defaultdict(int)
    for (n,a),c in E.items():
        out[n] += c*scalar_product(factorial(x) for x in a)
    return clean(out,p)

def direct_P(f,alpha,m,p):
    """Original numerator formula, not the new transverse factorization."""
    h={a:c for a,c in f.items() if sum(a)>=2}
    E=base.truncated_exp(h,m,p)
    out=defaultdict(int)
    r=len(alpha)
    cache={}
    for (n,a),c in E.items():
        row={n:c*scalar_product(factorial(x) for x in a)}
        for i in range(r):
            k=p-1-a[i]
            if (i,k) not in cache:
                cache[i,k]={j:comb(k,j)*((-alpha[i])**j)%p for j in range(k+1)}
            row=univariate_mul(row,cache[i,k],p)
        for j,v in row.items():out[j]+=v
    return clean(out,p)

def factorized_P(f,alpha,m,p):
    """Compute E_h and B separately after resumming active linear terms."""
    r=len(alpha); s=m-r
    h={a[r:]:c for a,c in f.items() if sum(a[:r])==0}
    H={a:c for a,c in f.items() if sum(a[:r])>=2}
    beta=[]
    for i in range(r):
        row={}
        for a,c in f.items():
            if a[:r]==tuple(int(i==j) for j in range(r)):
                row[a[r:]]=c
        beta.append(row)
    EH=base.truncated_exp(H,m,p)
    B=defaultdict(int)
    cache={}
    for (n,a),c in EH.items():
        row={(n,a[r:]):c*scalar_product(factorial(x) for x in a[:r])}
        for i in range(r):
            k=p-1-a[i]
            if (i,k) not in cache:
                factor={(0,(0,)*s):1}
                for z,v in beta[i].items():factor[1,z]=-v
                cache[i,k]=R_power(factor,k,s,p)
            row=R_mul(row,cache[i,k],p)
        for j,v in row.items():B[j]+=v
    B=clean(B,p)
    E=base.truncated_exp(h,s,p) if s else {(0,()):1}
    return apply_L(R_mul(E,B,p),p),E,B

def expr_poly(expr,xs):
    return {a:int(c) for a,c in sp.Poly(sp.expand(expr),*xs).terms() if c}

def exact_cmod(f,n,m,p):
    num=base.moment(f,n,m)
    value,rem=divmod(num,factorial(n))
    check(rem==0,'exact_divided_integrality')
    return value%p

@dataclass(frozen=True)
class F25:
    """F_5[a]/(a^2-2); the element a is not fixed by Frobenius."""
    a:int=0
    b:int=0
    def __post_init__(self):
        object.__setattr__(self,'a',self.a%5)
        object.__setattr__(self,'b',self.b%5)
    @staticmethod
    def coerce(v):
        if isinstance(v,F25):return v
        if isinstance(v,int):return F25(v)
        return NotImplemented
    def __add__(self,v):
        v=self.coerce(v)
        if v is NotImplemented:return NotImplemented
        return F25(self.a+v.a,self.b+v.b)
    __radd__=__add__
    def __neg__(self):return F25(-self.a,-self.b)
    def __sub__(self,v):return self+(-self.coerce(v))
    def __rsub__(self,v):return self.coerce(v)+(-self)
    def __mul__(self,v):
        v=self.coerce(v)
        if v is NotImplemented:return NotImplemented
        return F25(self.a*v.a+2*self.b*v.b,self.a*v.b+self.b*v.a)
    __rmul__=__mul__
    def __pow__(self,n,mod=None):
        if mod not in (None,5):raise ValueError('wrong base characteristic')
        if n<0:return self.inverse()**(-n)
        out=F25(1);a=self
        while n:
            if n&1:out=out*a
            a=a*a;n>>=1
        return out
    def inverse(self):
        norm=(self.a*self.a-2*self.b*self.b)%5
        if not norm:raise ZeroDivisionError
        return F25(self.a,-self.b)*pow(norm,-1,5)
    def __truediv__(self,v):return self*self.coerce(v).inverse()
    def __mod__(self,p):
        if p!=5:raise ValueError('wrong modulus')
        return self
    def __bool__(self):return bool(self.a or self.b)
    def __eq__(self,v):
        v=self.coerce(v)
        return v is not NotImplemented and self.a==v.a and self.b==v.b


def run():
    rng=random.Random(20261009)
    x,y,z,w=sp.symbols('x y z w')
    # Full numerator identities with nonconstant beta_i and nonlinear active terms.
    cases=[
        ((x,y),[2],2*x+y**2+y**3+x*y+3*x*y**2+x**2+x**2*y),
        ((x,y,z),[2],2*x+y**2+2*y*z+3*z**2+y**3+x*y+2*x*z+x**2+x**2*z),
        ((x,y,z),[1,2],x+2*y+z**3+z**4+x*z-y*z**2+x*y+x**2*z),
        ((x,y,z),[1,2],x+2*y+x*z+y*z+x*y+x**3),
        ((x,y,z,w),[2],2*x+y*y+z*z+w*w+y**3+x*y+x*z**2+x*x),
        ((x,y,z,w),[1,2],x+2*y+z*z+w*w+z**3+x*z+2*y*w+x*y),
    ]
    for xs,alpha,expr in cases:
        for p in (3,5):
            f=expr_poly(expr,xs);m=len(xs);r=len(alpha);s=m-r
            P=direct_P(f,alpha,m,p)
            Pf,Eh,B=factorized_P(f,alpha,m,p)
            check(P==Pf,'transverse_full_numerator_factorization')
            check(P.get(0)==1,'numerator_constant_one')
            check(max((j for j,a in B),default=-1)<=r*(p-1),'active_numerator_degree_bound')
            n=max(j for j,a in Eh)
            top={a:c for (j,a),c in Eh.items() if j==n}
            if n and set(top)=={(p-1,)*s}:
                lam=top[(p-1,)*s]
                pred=(-1)**s*lam*scalar_product((-a)**(p-1) for a in alpha)%p
                check(max(P)==r*(p-1)+n,'transverse_exact_degree')
                check(P[r*(p-1)+n]==pred,'transverse_leading_coefficient')
            if xs==(x,y):
                # Check the original rational representation against exact integers.
                q={0:1,p:-pow(alpha[0],p,p)%p}
                cs={j:exact_cmod(f,j,m,p) for j in range(7)}
                prod=univariate_mul(q,cs,p)
                for j in range(7):check(prod.get(j,0)==P.get(j,0),'numerator_vs_exact_moments')
    # Squarefree binary cubic/quartic and nonuniform weighted transverse forms.
    for h,p in ((y*z*(y-z)+y**4,7),(y**4+z**4+y**5,5),
                (y**2+z**3+z**4,7)):
        f=expr_poly(2*x+h+x*y+x*z+x*x*z,(x,y,z))
        P=direct_P(f,[2],3,p);Pf,E,B=factorized_P(f,[2],3,p)
        n=max(j for j,a in E);top={a:c for (j,a),c in E.items() if j==n}
        check(top.keys()=={(p-1,p-1)},'binary_application_socle')
        lam=top[p-1,p-1]
        check(P==Pf,'transverse_full_numerator_factorization')
        check(max(P)==p-1+n,'transverse_exact_degree')
        check(P[p-1+n]==lam*pow(2,p-1,p)%p,'transverse_leading_coefficient')
    # Socle terminality, with n >= p genuinely present in three variables.
    for m,p in ((2,3),(2,5),(3,3),(3,5),(3,7)):
        xs=(x,y,z)[:m]
        for j in range(4):
            h=sum((i+1 if p>m else 1)*xs[i]**2 for i in range(m))+xs[0]**3*(j+1)
            E=base.truncated_exp(expr_poly(h,xs),m,p)
            n=m*(p-1)//2
            top={a:c for (d,a),c in E.items() if d==n}
            check(top.keys()=={(p-1,)*m},'terminal_socle_present')
            check(all(d<=n for d,a in E),'socle_terminality')
            if n>=p:check(bool(top),'terminal_socle_at_index_ge_p')
    # Prime field should not be silently substituted for a residue extension.
    a=F25(0,1)
    check(a**5!=a,'extension_field_nontrivial_frobenius')
    f={(1,0,0):a,(0,2,0):a,(0,0,2):1+a,(0,3,0):1,
       (1,1,0):1+a,(1,0,1):a,(2,0,0):1}
    P=direct_P(f,[a],3,5);Pf,E,B=factorized_P(f,[a],3,5)
    lam=E[4,(4,4)]
    check(P==Pf,'extension_field_numerator_factorization')
    check(P[8]==lam*a**4,'extension_field_leading_coefficient')
    # Wilson's formula, including monomials outside the Frobenius box.
    for m,p in ((2,3),(2,5),(3,3),(3,5),(4,3)):
        R={tuple(int(i==j) for i in range(m)):1 for j in range(m)}
        for j in range(p):
            degree=m*(p-1)-j
            for it in range(8):
                cuts=sorted([0,degree]+[rng.randrange(degree+1) for _ in range(m-1)])
                exp=tuple(cuts[k+1]-cuts[k] for k in range(m))
                G={exp:rng.choice([-2,-1,1,2])}
                lhs=sum(c*scalar_product(factorial(i) for i in e) for e,c in G.items())%p
                Rj=base.power(R,j,m,p)
                corner=base.mul(G,Rj,p).get((p-1,)*m,0)
                rhs=(-1)**(m+j)*pow(factorial(j),-1,p)*corner%p
                check(lhs==rhs,'wilson_homogeneous_complement')
    # General codimension-one transfer; no face identity used in this test.
    for m,p in ((2,3),(2,5),(3,3),(3,5),(4,3),(4,5)):
        xs=(x,y,z,w)[:m]; us=sp.symbols('u0:'+str(m-1));k=(p-1)//2;n=(m-1)*k
        for it in range(3):
            rows=[[int(i==j) for j in range(m)] for i in range(m-1)]
            if it==1:
                rows[0][-1]=2
                if m>2:rows[1][-1]=1
            if it==2:rows[0]=[1]*m  # R is one of the U: determinant zero.
            B=sp.Matrix(rows+[[1]*m]);det=int(B.det())%p
            U=[sum(c*t for c,t in zip(row,xs)) for row in rows]
            h=sum(t*t for t in us)+us[0]**3
            hp=expr_poly(h,us);E=base.truncated_exp(hp,m-1,p)
            lam=E[n,(p-1,)*(m-1)]
            fexpr=h.subs(dict(zip(us,U)),simultaneous=True)
            fp=expr_poly(fexpr,xs);Ef=base.truncated_exp(fp,m,p)
            lhs=sum(c*scalar_product(factorial(e) for e in a)
                    for (d,a),c in Ef.items() if d==n)%p
            pred=(-1)**(m-1)*lam*pow(det,p-1,p)%p
            check(lhs==pred,'codimension_one_transfer_all_dimensions')
            if m==2 or (m==3 and p==3):
                check(exact_cmod(fp,n,m,p)==pred,'transfer_vs_exact_integer_moment')
    return {'status':'passed','seed':20261009,'checks':dict(sorted(COUNTS.items())),
            'total_assertions':sum(COUNTS.values()),
            'scope':'Exact revision regression checks; not exhaustive or formal verification.'}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=run();text=json.dumps(result,indent=2)
    if args.output:args.output.write_text(text+'\n')
    print(text)
