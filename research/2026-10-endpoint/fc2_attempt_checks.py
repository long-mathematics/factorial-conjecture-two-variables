#!/usr/bin/env python3
"""Exact checks for the FC(2) endpoint/collision continuation note.

These verify algebraic normalizations and identities, not analytic continuation,
the arithmetic input EIT, or a formal proof of any theorem. Requires SymPy.
"""
from __future__ import annotations
import sympy as s


def check_morse_inverse_and_density() -> None:
    z = s.symbols('z')
    h = s.symbols('h', nonzero=True)
    b, c, R1, R2 = s.symbols('b c R1 R2')
    # a=h^2.  The chosen square root fixes one inverse branch.
    a = h**2
    u1 = 1/h
    u2 = -b/(2*h**4)
    u3 = (5*b*b-4*a*c)/(8*h**7)
    v = u1*z+u2*z*z+u3*z**3
    expr = s.series(a*v*v+b*v**3+c*v**4-z*z, z, 0, 5).removeO().expand()
    assert s.simplify(expr) == 0
    # Normalized primitive of E=exp(R0+R1*s+R2*s^2/2+...).
    prim = lambda v: v+R1*v*v/2+(R2+R1**2)*v**3/6
    diff = s.series(prim(v)-prim(v.subs(z,-z)), z,0,4).removeO().expand()
    actual = s.expand(s.diff(diff,z)/(2*z))
    expected = u1/z+(3*u3+3*R1*u1*u2+(R2+R1**2)*u1**3/2)*z
    assert s.simplify(actual-expected) == 0


def check_cubic_classification() -> None:
    t=s.symbols('t')
    a,b,c,d=s.symbols('a b c d', nonzero=True)
    A=a*t**3+b*t**2+c*t+d
    sol=s.solve([A.subs(t,1)-A.subs(t,0),s.diff(A,t).subs(t,1)-s.diff(A,t).subs(t,0)], [b,c], dict=True)
    assert sol == [{b:-3*a/2,c:a/2}]
    r0,r1=s.symbols('r0 r1')
    deriv=3*a*(t-r0)*(t-r1)
    assert s.simplify(s.integrate(deriv,(t,r0,r1))+a*(r1-r0)**3/2)==0
    # A cubic with a repeated root and the two roots 0 and 1 must
    # have top a*t^2*(t-1) or a*t*(t-1)^2.
    for A in [a*t**2*(t-1), a*t*(t-1)**2]:
        assert A.subs(t,0)==A.subs(t,1)==0
        assert s.degree(s.gcd(A,s.diff(A,t)),t)==1


def check_local_exact_cancellation() -> None:
    x,z=s.symbols('x z', positive=True)
    g=s.sqrt(x)
    kernel=-g/(z-x)+s.diff(g,x)*s.log(z-x)
    assert s.simplify(kernel-s.diff(g*s.log(z-x),x))==0
    # c_{1/2}=a_{1/2}+b_{0,-1/2}/(1/2)=-1+2*(1/2).
    assert -1+2*s.Rational(1,2)==0


def check_morse_second_layer() -> None:
    D,v,a,b,c,R0,R1,R2,A2=s.symbols('D v a b c R0 R1 R2 A2',nonzero=True)
    u1=a**s.Rational(-1,2)
    u2=-b/(2*a*a)
    u3=(5*b*b-4*a*c)/(8*a**s.Rational(7,2))
    a_half=3*u3+3*R1*u1*u2+(R2+R1**2)*u1**3/2
    p2=A2/(D*v)-(D-1)*R0**2/2
    b_minus_half=-u1*(p2-R0)/(D*v)
    coeff=a_half+2*b_minus_half
    # A2 is genuinely present and has a nonzero linear coefficient.
    assert s.simplify(s.diff(coeff,A2)+2/(D**2*v**2*s.sqrt(a)))==0


def check_regular_endpoint_second_equation() -> None:
    D,v,d0,h=s.symbols('D v d0 h', nonzero=True)
    da1,da2,da_second=s.symbols('da1 da2 da_second')
    # After equality of A, A', and A1 at the two endpoints:
    delta_Rprime=da1/(D*v)
    delta_p2=da2/(D*v)
    rho=delta_Rprime/d0**2-da_second/d0**3-delta_p2/(D*v*d0)
    numerator=D*v*d0*da1-D**2*v**2*da_second-d0**2*da2
    assert s.simplify(rho-numerator/(D**2*v**2*d0**3))==0


def check_factorial_radial_normalization() -> None:
    # Finite examples only; the uniform limiting argument is in the note.
    x,y,t,r=s.symbols('x y t r')
    polys=[x**3+s.I*x*x*y+y*y+x, (x+y)**4+x*x+y+2,
           (x+y)*(x*x+s.I*x*y+2*y*y)+x*y+3*x+1]
    for f in polys:
        for n in range(4):
            Fn=s.Poly(s.expand(f**n),x,y)
            L=sum(c*s.factorial(i)*s.factorial(j) for (i,j),c in Fn.terms())
            P=s.Poly(s.expand((f**n).subs({x:r*t,y:r*(1-t)},simultaneous=True)),r)
            radial=sum(s.integrate(c,(t,0,1))*s.factorial(k[0]+1) for k,c in P.terms())
            assert s.simplify(L-radial)==0


def main() -> None:
    tests=[check_morse_inverse_and_density,check_cubic_classification,
           check_local_exact_cancellation,check_morse_second_layer,
           check_regular_endpoint_second_equation,check_factorial_radial_normalization]
    for test in tests:
        test()
        print('PASS:',test.__name__)
    print('Scope: exact symbolic checks only; no formal verification of analytic theorems.')


if __name__=='__main__':
    main()
