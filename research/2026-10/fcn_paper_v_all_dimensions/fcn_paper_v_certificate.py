#!/usr/bin/env python3
"""Exact algebra certificates for all-dimensional FC families from EIT Paper V.

Requires Python 3.10+ and SymPy. No numerical quadrature is used.
This verifies finite algebra, not Paper V's analytic/transcendence theorem.
Run: python fcn_paper_v_certificate.py --max-k 100 --output report.json
"""
from __future__ import annotations
import argparse
import json
from functools import lru_cache
from pathlib import Path
import sympy as s

X, Y, h, t = s.symbols('X Y h t')
Q = s.QQ
ZERO2 = (s.Integer(0), s.Integer(0))
ZERO6 = (s.Integer(0),) * 6


def mod5(expr: s.Expr) -> s.Poly:
    p = s.Poly(s.expand(expr), h, domain=Q)
    d = {}
    for mon, c in p.terms():
        if int(c.q) % 5 == 0:
            raise ValueError('A coefficient is not integral at 5.')
        d[mon] = int(c.p) * pow(int(c.q), -1, 5) % 5
    return s.Poly.from_dict(d, h, modulus=5)


@lru_cache(None)
def elliptic_monomial(a: int, b: int) -> tuple[s.Expr, s.Expr]:
    if a < 0 or b < 0:
        raise ValueError('Negative monomial exponent.')
    if b:
        if b == 1:
            return ZERO2
        return tuple(s.expand(-h*(b-1)*v/2) for v in elliptic_monomial(a,b-2))
    if a >= 2:
        u = elliptic_monomial(a-2,0)
        v = elliptic_monomial(a-3,0) if a >= 3 else ZERO2
        return tuple(s.expand(c+h*(a-2)*d/3) for c,d in zip(u,v))
    return (s.Integer(1),s.Integer(0)) if a == 0 else (s.Integer(0),s.Integer(1))


def elliptic_normal_form(poly: s.Expr) -> list[s.Expr]:
    out = [s.Integer(0),s.Integer(0)]
    for (a,b),c in s.Poly(poly,X,Y).terms():
        out = [s.expand(v+c*w) for v,w in zip(out,elliptic_monomial(a,b))]
    return out


@lru_cache(None)
def sextic_monomial(a: int, b: int) -> tuple[s.Expr, ...]:
    if a < 0 or b < 0:
        raise ValueError('Negative monomial exponent.')
    if a >= 3:
        u = sextic_monomial(a-3,b+1)
        v = sextic_monomial(a-4,b) if a >= 4 else ZERO6
        return tuple(s.expand(-c/4-h*(a-3)*d/4) for c,d in zip(u,v))
    if b >= 2:
        u = sextic_monomial(a,b-2)
        v = sextic_monomial(a+1,b-2)
        w = sextic_monomial(a,b-3) if b >= 3 else ZERO6
        return tuple(s.expand(c/3-d/3-h*(b-2)*e/3) for c,d,e in zip(u,v,w))
    out = [s.Integer(0)]*6
    out[a+3*b] = s.Integer(1)
    return tuple(out)


def sextic_normal_form(poly: s.Expr) -> list[s.Expr]:
    out = [s.Integer(0)]*6
    for (a,b),c in s.Poly(poly,X,Y).terms():
        out = [s.expand(v+c*w) for v,w in zip(out,sextic_monomial(a,b))]
    return out


def scaled_elliptic_remainders(max_k: int) -> list[tuple[s.Poly,s.Poly]]:
    # W_k(t)=4^k N_h(ell^k) with h=3t. Coefficients are integers.
    P = lambda e: s.Poly(e,t,domain=s.ZZ)
    W = [(P(1),P(0)),(P(1),P(-2))]
    for k in range(max_k-1):
        pair=[]
        for j in range(2):
            z = 2*W[k+1][j]+P(3-6*(2*k+1)*t)*W[k][j]
            if k >= 1:
                z += P(4*k*t)*W[k-1][j]
            if k >= 2:
                z -= P(36*k*(k-1)*t*t)*W[k-2][j]
            pair.append(z)
        W.append(tuple(pair))
    return W[:max_k+1]


def run(max_k: int) -> dict:
    if max_k < 10:
        raise ValueError('--max-k must be at least 10.')
    ell = (1-2*X-2*Y)/4
    W = scaled_elliptic_remainders(max_k)
    direct_max = 10
    for k in range(direct_max+1):
        rr = elliptic_normal_form(ell**k)
        for j in range(2):
            assert s.expand(4**k*rr[j]-W[k][j].as_expr().subs(t,h/3)) == 0

    seeds = [s.Matrix([mod5(c).as_expr() for c in elliptic_normal_form(ell**k)]) for k in range(5)]
    expected = [s.Matrix([1,0]),s.Matrix([-1,2]),s.Matrix([-2*h,1]),
                s.Matrix([2*h+2,-2*h-1]),s.Matrix([2*h*h+h+1,2*h])]
    for v,w in zip(seeds,expected):
        assert all(mod5(a-b).is_zero for a,b in zip(v,w))
    # Explicit polynomial combinations proving no seed vanishes for ANY h in char. 5.
    combos = [seeds[0][0],3*seeds[1][1],seeds[2][1],
              seeds[3][0]+seeds[3][1],seeds[4][0]+(2-h)*seeds[4][1]]
    assert all(mod5(c-1).is_zero for c in combos)

    M = s.Matrix.hstack(*[s.Matrix([mod5(c).as_expr() for c in elliptic_normal_form(ell**5*b)]) for b in (1,X)])
    expected_M = s.Matrix([[h-1,2*h*h+2],[2,-h-1]])
    assert all(mod5(c).is_zero for c in M-expected_M)
    assert mod5(M.det()-2).is_zero

    # Independent characteristic-zero normal-form annihilation sanity checks.
    qE = Y**2-X**3+3*X
    for a in range(6):
        for b in range(6):
            mon = X**a*Y**b
            for Z in (X,Y):
                r = h*s.diff(mon,Z)+s.diff(qE,Z)*mon
                assert all(v==0 for v in elliptic_normal_form(r))

    gcds=[]
    V=[]
    for k,(a,b) in enumerate(W):
        gg = s.gcd(a,b)
        assert gg.degree() == 0 and not gg.is_zero
        gcds.append({'k':k,'gcd':str(gg.as_expr())})
        V.append(s.Matrix([mod5(p.as_expr().subs(t,h/3)/4**k).as_expr() for p in (a,b)]))
    for k in range(max_k-4):
        assert all(mod5(c).is_zero for c in V[k+5]-M*V[k])

    # Original rank-six route: five seeds and invertible fifth-power action.
    ell6=(1-Y)/2-X
    B6=(1,X,X**2,Y,X*Y,X**2*Y)
    M6=s.Matrix.hstack(*[s.Matrix([mod5(c).as_expr() for c in sextic_normal_form(ell6**5*b)]) for b in B6])
    assert mod5(M6.det()-1).is_zero
    seed_positions=(0,1,2,5,5)
    for k,j in enumerate(seed_positions):
        c=mod5(sextic_normal_form(ell6**k)[j])
        assert c.degree()==0 and not c.is_zero

    # Ordinary Jacobian-algebra Bezout identity for the rank-six phase modulo 5.
    phi=Y**6-Y**4+2*Y**2-2*Y+2
    psi=-2*Y**2+2*Y+2
    bez=(-Y**4-Y**3-Y**2-2*Y)*psi-2*phi-1
    assert s.Poly(s.expand(bez),Y,modulus=5).is_zero

    # Affine map and Jacobian used in the elliptic simplex slicing.
    u,v=s.symbols('u v')
    Phi=s.Matrix([u-s.Rational(1,2),u+2*v-1])
    assert Phi.jacobian([u,v]).det()==2
    assert s.expand(ell.subs({X:Phi[0],Y:Phi[1]})-(1-u-v))==0

    return {
      'status':'all exact assertions passed',
      'paper_v_commit':'22d98c4f27e606b5b25fa673c33f9c56c53cc86b',
      'paper_v_blob':'8dc24031d025452d7410a9eb42f2d6fe20cdf094',
      'sympy_version':s.__version__,
      'elliptic_frobenius_matrix_mod_5':[[str(c) for c in row] for row in M.tolist()],
      'elliptic_frobenius_determinant_mod_5':2,
      'elliptic_seed_count':5,
      'direct_normal_form_recurrence_checks':direct_max+1,
      'twisted_image_monomial_checks':72,
      'fifth_power_recurrence_checks':max_k-4,
      'elliptic_coprimality_range':[0,max_k],
      'parameter_unrestricted_structured_dimension_range':[3,max_k+3],
      'rank_six_frobenius_determinant_mod_5':1,
      'rank_six_seed_count':5,
      'coprimality_results':gcds,
      'limitations':[
        'The all-k conclusion uses the Frobenius proof in the companion note, not extrapolation from a finite scan.',
        'Parameter-unrestricted coprimality is checked only through the reported max_k.',
        'This does not verify Paper V or the unrestricted Factorial Conjecture.'
      ]
    }


def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--max-k',type=int,default=100)
    ap.add_argument('--output',type=Path,default=Path('fcn_paper_v_report.json'))
    args=ap.parse_args()
    report=run(args.max_k)
    args.output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='coprimality_results'},indent=2))

if __name__=='__main__':
    main()
