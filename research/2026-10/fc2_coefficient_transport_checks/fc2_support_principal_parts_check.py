"""Exact algebra checks for fc2_support_principal_parts.tex.

The general statements are proved in the TeX fragment.  This checker
verifies the adversarial example, its universal residue repair, the
sparse derivative formula and representative exact Wronskians.
Run: PYTHONPATH=./cubic_cas python fc2_support_principal_parts_check.py
"""

import sympy as S

t,z = S.symbols("t z")
for D, support in [(4,[1,3]),(7,[0,2,7]),(9,[1,3,6,8])]:
    s = len(support)
    h = s*(s-1)//2
    basis = [t**a*(1-t)**(D-a) for a in support]
    matrix = S.Matrix([[S.diff(b,t,j) for b in basis] for j in range(s)])
    vandermonde = S.prod(support[j]-support[i] for i in range(s) for j in range(i+1,s))
    expected = vandermonde*t**(sum(support)-h)*(1-t)**(s*D-sum(support)-h)
    assert S.expand(matrix.det()-expected) == 0
    coefficients = S.symbols("c0:"+str(s))
    F = sum(c*z**a for c,a in zip(coefficients,support))
    N = sum(c*(a*z**(a-1) if a else 0)+c*(a-D)*z**a
            for c,a in zip(coefficients,support))
    assert S.expand((1+z)*S.diff(F,z)-D*F-N) == 0

psi1 = S.expand((z+S.Rational(1,2))*(S.Rational(1,2)-z)**3)
psi3 = S.expand((z+S.Rational(1,2))**3*(S.Rational(1,2)-z))
A = S.expand(psi1+psi3)
assert A == S.Rational(1,8)-2*z**4
assert S.diff(A,z) == -8*z**3
assert psi1.coeff(z,2) == psi3.coeff(z,2) == 0
assert S.residue(psi1/S.diff(A,z),z,0) == 0
assert S.residue(psi3/S.diff(A,z),z,0) == 0
assert S.residue(psi1**2/S.diff(A,z),z,0) == -S.Rational(1,128)
q = -32*(psi1-psi3)**2
assert S.cancel(q/S.diff(A,z)-(1-4*z**2)**2/z) == 0
e0,e1,e2 = S.symbols("e0 e1 e2")
assert S.residue(q*(e0+e1*z+e2*z**2)/S.diff(A,z),z,0) == e0

for s in range(1,6):
    D = 2*s
    x,y = S.symbols("x y")
    f = S.Poly(S.expand((x+y)**D-(x-y)**D),x,y)
    assert len(f.terms()) == s
    assert all(monomial[0]%2 for monomial,coefficient in f.terms())
    assert S.expand(f.as_expr().subs({x:t,y:1-t})-(1-(2*t-1)**D)) == 0

print("PASS: sparse derivative formula, support Wronskians, sharp ramification family,")
print("      failure of linear residue detection, and universal quadratic witness.")
