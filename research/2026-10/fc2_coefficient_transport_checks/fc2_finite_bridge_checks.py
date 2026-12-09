"""Exact adversarial checks for the FC(2) coefficient-insertion extension.

Run with SymPy on PYTHONPATH. These are checks of explicit identities and
counterexamples, not numerical evidence for the unproved SFC bound.
"""
import sympy as S

x, y, z, T, t, a, b = S.symbols('x y z T t a b')

def L(expr):
    return S.expand(sum(coef*S.factorial(i)*S.factorial(j)
                        for (i,j), coef in S.Poly(S.expand(expr),x,y).terms()))

r = x*x + y*y
p = lambda u: u*u-S.Rational(188,5)*u+S.Rational(472,5)
h = lambda u: u**3/3-S.Rational(94,5)*u*u+S.Rational(472,5)*u
assert [L(r**k) for k in range(4)] == [1,4,56,1728]
assert L(p(r)) == L(r*p(r)) == 0
assert [L(m*p(r)) for m in [1,x*x,y*y]] == [0,0,0]
assert L(h(r)) == -S.Rational(496,5)

C = 5*z**3-282*z*z+1416*z+1488
assert S.gcd(C,z*(4-z)) == 1
f = r-z
Hf = h(r)-h(z)
Hp = p(r)
Hpp = 2*r-S.Rational(188,5)
reduce_C = lambda expr: S.rem(S.together(expr),C,z)
assert all(reduce_C(L(m*Hf)) == 0 for m in [1,x,y])
Exf, Eyf = x*S.diff(f,x), y*S.diff(f,y)
for left,right in [(Exf**2,x*x),(Exf*Eyf,x*y),(Eyf**2,y*y)]:
    assert reduce_C(L(Hpp*left)-L(right*Hf)) == 0
for m in [1,x*x,y*y]:
    assert L(Hpp*Exf*m)-L(x*Hp*m) == 0
    assert L(Hpp*Eyf*m)-L(y*Hp*m) == 0

Lx = lambda expr: S.expand(sum(coef*S.factorial(i)
                     for (i,),coef in S.Poly(S.expand(expr),x).terms()))
Ly = lambda expr: S.expand(sum(coef*S.factorial(i)
                     for (i,),coef in S.Poly(S.expand(expr),y).terms()))
Bx = lambda expr: Ly(S.expand(expr).subs(x,0))
By = lambda expr: Lx(S.expand(expr).subs(y,0))
fx, fy = S.diff(f,x), S.diff(f,y)
assert reduce_C(L(Hpp*fx**2)+Bx(Hf)+Bx(Hp*fx)+L(Hp*S.diff(f,x,2))) == 0
assert reduce_C(L(Hpp*fx*fy)+Bx(Hf)+By(Hf)-Hf.subs({x:0,y:0})
                +L(Hp*S.diff(f,x,y))) == 0
assert L(f) == 4-z

mom = {k:L((a+b*x*x)**k) for k in (3,4,5)}
gb = S.groebner([mom[3],mom[4]],a,b,order='lex')
assert gb.reduce(mom[5])[1] == -S.Rational(25712640,61)*b**5
assert gb.reduce(b**5)[1] == b**5

w = t*t*(1-t)**2
phase = 4*S.I*t
primitive_factor = S.diff(w,t)/4-S.I*w
weight = (t-S.Rational(1,2))**2+4*(t-S.Rational(1,2))**4
assert S.expand(S.diff(primitive_factor,t)+4*S.I*primitive_factor-weight) == 0
assert primitive_factor.subs(t,0) == primitive_factor.subs(t,1) == 0

print('PASS: nonflat adjoint-certificate counterexample with a nonzero first moment;')
print('      Euler quadratic and coordinate-face identities; Artin nonclosure;')
print('      exact vanishing exponential period with a nonnegative weight.')
