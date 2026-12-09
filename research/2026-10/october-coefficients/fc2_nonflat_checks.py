#!/usr/bin/env python3
"""Exact spot checks for fc2_nonflat_repair_note.tex.

Requires SymPy. These identities check normalizations and the worked example;
they are not a formal verification of the analytic theorems.
"""
from __future__ import annotations
import sympy as s

x, y, z, w, t, r = s.symbols('x y z w t r')

def factorial_functional(p: s.Expr) -> s.Expr:
    return s.expand(sum(c*s.factorial(i)*s.factorial(j)
                        for (i, j), c in s.Poly(s.expand(p), x, y).terms()))

def main() -> None:
    f = 3*x + 2*y + 1
    generating = s.series(s.exp(z)/((1-3*z)*(1-2*z)), z, 0, 9).removeO()
    for n in range(9):
        assert s.simplify(generating.coeff(z, n)
                          - factorial_functional(f**n)/s.factorial(n)) == 0
    derivative = -s.exp(1/w)/((w-3)*(w-2))
    assert s.simplify(s.limit((w-3)*derivative, w, 3)+s.exp(s.Rational(1,3))) == 0
    D, A, E, h0, h1 = s.symbols('D A E h0 h1', nonzero=True)
    old_kernel = -E/(D*A)*s.log(w-A)+h0+(w-A)*s.log(w-A)*h1
    shifted = (2-D)*old_kernel-D*w*s.diff(old_kernel, w)
    assert s.simplify(s.limit((w-A)*shifted, w, A)-E) == 0
    alpha, beta, gamma, delta = s.symbols('alpha beta gamma delta')
    example = x*x*(x+y)+alpha*x*x+beta*(x+y)**2+gamma*(x+y)+delta
    radial = s.expand(example.subs({x:r*t, y:r*(1-t)}, simultaneous=True))
    assert s.expand(radial-(t*t*r**3+(alpha*t*t+beta)*r**2+gamma*r+delta)) == 0
    # Cubic with distinct nonzero critical values, as an explicit nonempty test.
    a = t**3-3*t+3
    crit = s.solve(s.diff(a,t),t)
    vals = [s.simplify(a.subs(t,c)) for c in crit]
    assert set(vals) == {s.Integer(1), s.Integer(5)}
    print('PASS: 9 exact linear-polynomial moments, actual monodromy residue,')
    print('      Euler-shift residue, branch-compatible example, critical-value example.')
    print('Analytic continuation and tree-pruning arguments are not formalized by these checks.')

if __name__ == '__main__':
    main()
