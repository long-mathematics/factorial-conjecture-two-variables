"""Exact check with incomparable Chebyshev right factors.

Run: PYTHONPATH=./cubic_cas python fc2_polynomial_trace_projector_check.py
"""
import sympy as S

t,xi = S.symbols("t xi")
R2=S.chebyshevt(2,t)
R3=S.chebyshevt(3,t)
A=S.chebyshevt(6,t)
assert S.expand(R2.subs(t,R3)-A)==0
assert S.expand(R3.subs(t,R2)-A)==0

def trace(q,R):
    r=S.degree(R,t)
    remainder=S.Poly(S.rem(q,R-xi,t),t)
    return S.expand(remainder.nth(r-1)/S.Poly(R,t).LC())

def project(q,R):
    return S.expand(S.diff(R,t)*trace(q,R).subs(xi,R)/S.degree(R,t))

factors=[R2,R3,A]
for m in range(13):
    q=t**m
    for R in factors:
        p=project(q,R)
        assert S.expand(project(p,R)-p)==0
        assert p==0 or S.degree(p,t)<=m
        assert S.expand(project(A*q,R)-A*p)==0
        for U in factors:
            assert S.expand(project(project(q,R),U)-project(project(q,U),R))==0
    top=q
    for R in factors:
        top=S.expand(top-project(top,R))
    for R in factors:
        assert trace(top,R)==0

print("PASS: trace projections for T_6=T_2 o T_3=T_3 o T_2 are idempotent,")
print("      commute, preserve degree, are C[A]-linear, and remove all block traces.")
