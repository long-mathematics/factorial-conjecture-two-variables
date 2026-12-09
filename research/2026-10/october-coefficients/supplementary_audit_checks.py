#!/usr/bin/env python3
"""Focused exact checks for FC(2), source commit 49f36a4c0e3d691c5d4a2c432308987ef07d62fc.
Requires SymPy. These finite algebraic checks do not certify the general proof,
analytic continuation, or EIT I. Run: python supplementary_audit_checks.py
"""
import sympy as s
import math
from fractions import Fraction
checks = {}

# Appendix B.2: recompute the rational connection in C(w)[t]/(t^2+1-w).
t,w=s.symbols('t w')
A=t*t+1; B=t; D=2
mod=s.Poly(A-w,t,domain=s.QQ.frac_field(w))
invAp=s.invert(s.Poly(s.diff(A,t),t,domain=s.QQ.frac_field(w)),mod).as_expr()
rows=[]
for j in range(2):
    raw=(0 if j==0 else j*t**(j-1)*invAp) - t**j*s.diff(A,t,2)*invAp**2 + t**j*s.diff(B,t)*invAp/(D*w)-t**j*B/(D*w*w)
    red=s.rem(s.Poly(raw,t,domain=s.QQ.frac_field(w)),mod).as_expr().expand()
    rows.append([s.factor(red.coeff(t,k)) for k in range(2)])
R=s.Matrix(rows)
R_target=s.Matrix([[-1/(2*(w-1)),(2-w)/(4*w*w*(w-1))],[(2-w)/(4*w*w),0]])
checks["connection_B2"] = R.applyfunc(s.factor)==R_target.applyfunc(s.factor)

# Appendix B.3: recompute three observation rows and their determinant.
a,b,c=s.symbols('a b c')
q=(w-a)*(w-b)
M=s.Matrix([[0,-1/q,0],[0,-c/w**2,0],[0,0,0]])
ells=[s.Matrix([[1,0,-1/w]])]
for _ in range(2):
    ells.append((ells[-1].diff(w)+ells[-1]*M).applyfunc(s.factor))
det=s.factor(s.Matrix.vstack(*ells).det())
target=(-(a+b+c)*w**2+(2*a*b+c*(a+b))*w-c*a*b)/(q*q*w**4)
checks["observation_determinant_B3"] = s.factor(det-target)==0

# Appendix C: critical points, local quadratic coefficients, and weights.
A6=s.chebyshevt(6,2*t-1)-1
cs=[(2-s.sqrt(3))/4,s.Rational(1,2),(2+s.sqrt(3))/4]
quad=[s.simplify(s.diff(A6,t,2).subs(t,z)/2) for z in cs]
checks["collision_values_C"]=all(s.simplify(A6.subs(t,z)+2)==0 for z in cs)
checks["collision_coefficients_C"]=quad==[288,72,288]
weights=[1/(2*x) for x in quad]
checks["collision_weights_C"]=weights==[s.Rational(1,576),s.Rational(1,144),s.Rational(1,576)]

# Lemma 6.1: exact integer bound over ALL feasible K,J for D<=6,n<30.
count=0
for D0 in range(1,7):
    for n0 in range(30):
        facts=[math.factorial(i) for i in range(D0*n0+2)]
        for K0 in range(n0+1):
            falling=math.factorial(n0)//math.factorial(n0-K0)
            for J0 in range(K0,D0*K0+1):
                assert 0 < falling*facts[D0*n0-J0+1] <= facts[D0*n0+1]
                count+=1
checks["radial_coefficient_grid"]=count
checks, R, det, weights
rho,u,c=s.symbols('rho u c')
# For A=1, P=r^2+c: F(Y)=exp(Y-sqrt(Y^2-c)).
# Retain c-degree <=5: coefficients are polynomials in u=1/Y.
delta=sum((-s.binomial(s.Rational(1,2),j))*(-c)**j*u**(2*j-1) for j in range(1,6))
Fseries=s.series(s.exp(delta),c,0,6).removeO().expand()
BfromF=0
for m in range(1,10):
    BfromF += rho*s.Rational(1,2)*(-1)**m*Fseries.coeff(u,m)*(1-rho)**(m-1)/s.factorial(m-1)
BfromBeta=-c*rho/s.Integer(4)*sum((c*(rho**2-1)/4)**j/(s.factorial(j)*s.factorial(j+1)) for j in range(5))
checks["quadratic_sheet_coefficient_A2_through_c5"]=s.expand(BfromF-BfromBeta)==0

# A.3: exact differential identity, in the unrestricted variables L,s0,c.
L,s0,D0,aa=s.symbols('L s0 D0 aa', nonzero=True)
density = (L/s0)**(D0-1)/(D0*L**D0) * (c/L)*s.exp(c/L)
# Integer D specialization to avoid symbolic complex-power simplification.
checks["moving_lower_root_A3_D2to8"] = all(
    s.simplify(density.subs(D0,j) + aa*s.diff(s.exp(c/L),L)/(j*aa*s0**(j-1)))==0
    for j in range(2,9)
)
checks
if __name__ == "__main__":
    import json
    print(json.dumps(checks, indent=2))
