"""Exact algebraic checks for fc2_insertion_extension.tex.

Requires SymPy.  From the research workspace:
    PYTHONPATH=./cubic_cas python tmp/fc2_insertion_extension_check.py

These checks audit coefficient identities, finite root-filter subtractions,
and the graded normalization.  They do not numerically validate analytic
continuation, convergence, or retained histories; those are proved in the
accompanying mathematical argument.
"""

from itertools import product
import sympy as S


def factorial_functional(poly, x, y):
    return S.expand(sum(
        coefficient * S.factorial(a) * S.factorial(b)
        for (a, b), coefficient in S.Poly(poly, x, y).terms()
    ))


def coefficient_jet_checks():
    x, y, t, r = S.symbols("x y t r")
    a, b, c, d, e = S.symbols("a b c d e")
    variables = (a, b, c, d, e)
    monomials = (x**3, y**3, x*y, x, S.Integer(1))
    degrees = (3, 3, 2, 1, 0)
    D = 3
    f = sum(v*m for v, m in zip(variables, monomials))
    powers = [S.Poly(f**k, x, y).as_expr() for k in range(6)]
    moments = [factorial_functional(g, x, y) for g in powers]

    # Top, lower, constant, and mixed derivatives through order three.
    choices = (
        (0,), (2,), (3,), (4,),
        (0, 1), (0, 2), (2, 4), (4, 4),
        (0, 0, 0), (0, 2, 4), (1, 3, 4), (2, 3, 4), (4, 4, 4),
    )
    checked = 0
    for indices in choices:
        ell = len(indices)
        insertion = S.prod(monomials[i] for i in indices)
        actual_degree = sum(degrees[i] for i in indices)
        sigma = ell * D
        assert sigma >= actual_degree
        for k in range(3):
            m = k + ell
            lhs = moments[m] / S.factorial(D*m + 1)
            for i in indices:
                lhs = S.diff(lhs, variables[i])
            inserted = factorial_functional(insertion * powers[k], x, y)
            # Coefficient of w^(-k-ell-1) in (-d/dw)^ell G_{Q;sigma}.
            rhs = (S.factorial(k + ell) / S.factorial(k)
                   * inserted / S.factorial(D*k + sigma + 1))
            assert S.expand(lhs - rhs) == 0
            checked += 1

    # A lower-layer derivative cannot silently use the actual insertion degree.
    assert S.diff(moments[1] / S.factorial(D + 1), e) == S.Rational(1, 24)
    assert S.Rational(1, 24) != 1 / S.factorial(1)

    radial = S.Poly(S.expand(f.subs({x:r*t, y:r*(1-t)})), r)
    A, A1 = radial.coeff_monomial(r**D), radial.coeff_monomial(r**(D-1))
    assert S.diff(A, e) == 0 and S.diff(A1, e) == 0
    E = S.exp(A1/(D*A))
    assert S.diff(E/S.diff(A, t), e) == 0
    # This is formula-level invariance only.  The proof supplies its
    # interpretation as invariance of transported negative principal parts.
    return checked


def root_filter_and_shift_checks():
    X, z, rho, A = S.symbols("X z rho A", nonzero=True)
    root_checks = shift_checks = prefactor_checks = 0
    for D, L, deficit in product(range(1, 5), range(6), range(4)):
        sigma = L + deficit
        maximum = sigma + 1 + 5*D
        # Exact coefficient form of the D-th roots-of-unity filter.
        selected = sum(X**h/S.factorial(h)
                       for h in range(maximum + 1)
                       if (h - sigma - 1) % D == 0)
        removed = sum(X**h/S.factorial(h)
                      for h in range(sigma + 1)
                      if (h - sigma - 1) % D == 0)
        desired = sum(X**(D*k + sigma + 1)/S.factorial(D*k + sigma + 1)
                      for k in range(6))
        assert S.expand(selected - removed - desired) == 0
        # Each exterior correction is w^(j-1) P^(-j), with j>=1.
        for h in range(sigma + 1):
            if (h - sigma - 1) % D == 0:
                j = (sigma + 1 - h) // D
                assert j >= 1
        root_checks += 1

        # 1/(D*w*rho^(sigma+1)) with w=A/rho^D.
        lhs = 1/(D*(A/rho**D)*rho**(sigma+1))
        rhs = rho**(D-sigma-1)/(D*A)
        assert S.cancel(lhs - rhs) == 0
        prefactor_checks += 1

    for D, sigma, n in product(range(1, 5), range(7), range(5)):
        maximum = n + 5
        whole = sum(z**k/S.factorial(D*k + sigma + 1)
                    for k in range(maximum + 1))
        prefix = sum(z**k/S.factorial(D*k + sigma + 1) for k in range(n))
        tail = z**n * sum(z**k/S.factorial(D*k + D*n + sigma + 1)
                          for k in range(maximum - n + 1))
        assert S.expand(whole - prefix - tail) == 0
        shift_checks += 1
    return root_checks, prefactor_checks, shift_checks


def graded_log_checks():
    eta, c, Y = S.symbols("eta c Y")
    checked = 0
    # D=1 and P=A*r+b have chi=Y-c, c=b/A, and
    # F_L=e^c*(1-c/Y)^(L+1).  This gives a finite exact Laurent fixture.
    for L, deficit in product(range(7), range(5)):
        coefficients = [S.binomial(L+1, m)*(-c)**m for m in range(L+2)]
        F = sum(coefficients[m]*Y**(-m-deficit) for m in range(L+2))
        assert S.expand(F - Y**(-deficit)*(1-c/Y)**(L+1)) == 0
        # Factor e^c and the cover prefactor out of the logarithmic series.
        log_series = S.expand(sum(
            (-1)**(m+deficit)*coefficients[m]
            * eta**(m+deficit-1)/S.factorial(m+deficit-1)
            for m in range(L+2) if m+deficit >= 1
        ))
        pole_coefficient = coefficients[0] if deficit == 0 else 0
        assert pole_coefficient == (1 if deficit == 0 else 0)
        if deficit:
            assert all(log_series.coeff(eta, j) == 0 for j in range(deficit-1))
            assert log_series.coeff(eta, deficit-1) == (
                S.Integer(-1)**deficit/S.factorial(deficit-1))
        else:
            assert log_series.coeff(eta, 0) == (L+1)*c
        checked += 1
    return checked


if __name__ == "__main__":
    jets = coefficient_jet_checks()
    roots, prefactors, shifts = root_filter_and_shift_checks()
    logs = graded_log_checks()
    print(f"PASS: {jets} exact graded coefficient-jet identities (orders 1--3).")
    print(f"PASS: {roots} exact root-filter subtractions; {prefactors} rho prefactors.")
    print(f"PASS: {shifts} exact shifted Mittag--Leffler series identities.")
    print(f"PASS: {logs} exact graded Laurent/logarithmic fixtures.")
    print("PASS: constant translation preserves A, A1, and E/A' at formula level.")
    print("Analytic continuation and full-history claims are established by proof,")
    print("not by these finite algebraic checks.")
