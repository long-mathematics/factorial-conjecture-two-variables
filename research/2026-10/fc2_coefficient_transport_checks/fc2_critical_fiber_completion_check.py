"""Exact simultaneous-fiber certificate for fc2_critical_fiber_completion.tex.

Run: PYTHONPATH=./cubic_cas python fc2_critical_fiber_completion_check.py
The example has two degree-three critical points over the same value,
including the actual endpoint t=1.  It tests nilpotent data, fixed
homogeneous insertion order, and the normalized exponential residue.
"""
import sympy as S

t,x,y,z = S.symbols("t x y z")
D=6
A=S.expand(1+(t*t-1)**3)
Aprime=S.diff(A,t)
G=S.Poly(S.gcd(A-1,Aprime),t).monic().as_expr()
assert G==(t*t-1)**2 or S.expand(G-(t*t-1)**2)==0
mu=S.degree(G,t)
r=mu-1
assert mu==4 and r==3

F=S.expand(x**6-3*x**4*(x+y)**2+3*x**2*(x+y)**4)
assert S.expand(F.subs({x:t,y:1-t})-A)==0
calB=S.expand(x*S.diff(F,x))
B=S.expand(calB.subs({x:t,y:1-t}))
assert S.expand(B-t*(1-t)*Aprime-D*t*A)==0
assert S.rem(A-1,G,t)==0
assert S.rem(B-D*t,G,t)==0

p=t*t-1
for c,kappa,b in [(S.Integer(1),S.Integer(2),S.Rational(1,2)),
                  (S.Integer(-1),S.Integer(-2),-S.Rational(1,2))]:
    expansion=S.Poly(S.expand(A.subs(t,c+z)-1),z)
    a=expansion.nth(3)
    assert expansion.nth(0)==expansion.nth(1)==expansion.nth(2)==0
    assert a==8*c
    assert b**3==1/a
    assert kappa*b**2==S.conjugate(b)
    assert S.rem(p-kappa*(t-c),(t-c)**2,t)==0
    assert S.residue(p/Aprime,t,c)==S.Rational(1,12)

q=S.expand(A*B**2/D**2-A**3)
Q=S.expand(F*calB**2/D**2-F**3)
assert S.rem(q-p,G,t)==0
assert S.expand(Q.subs({x:t,y:1-t})-q)==0
assert all(sum(monomial)==r*D for monomial,coefficient in S.Poly(Q,x,y).terms())
assert S.expand(Q-F*(calB/D-F)*(calB/D+F))==0
for c in [S.Integer(1),S.Integer(-1)]:
    assert S.residue(q/Aprime,t,c)==S.Rational(1,12)
    assert S.limit((t-c)*q/Aprime,t,c)==S.Rational(1,12)
    # A_1(t)=D*t is a valid lower homogeneous layer; E=exp(t/A).
    assert S.exp((t/A).subs(t,c))==S.exp(c)
assert sum(S.residue(q/Aprime,t,c) for c in [1,-1])==S.Rational(1,6)

# Generic completion can have a denominator at an otherwise regular fiber.
Ag=3*t*t-3*t+1
assert S.expand((Ag+2)*t-(3*t**3-(Ag-1)))==0
omega=(-1+S.sqrt(3)*S.I)/2
for c in [-omega,-omega**2]:
    assert S.simplify(Ag.subs(t,c)+2)==0
    assert S.simplify(c**3+1)==0
    assert S.simplify((1-c)**3+1)==0
    assert S.simplify(S.diff(Ag,t).subs(t,c))!=0

print("PASS: simultaneous critical-fiber algebra, Euler coordinate identity,")
print("      endpoint nilpotents, conjugate normalization, degree-18 support product,")
print("      positive residues 1/12+1/12, and the generic-fiber specialization caveat.")
