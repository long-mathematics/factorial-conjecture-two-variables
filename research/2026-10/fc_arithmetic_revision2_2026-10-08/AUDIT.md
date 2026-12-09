# Audit memorandum — revision 2

**Manuscript:** `fc_arithmetic_revision2.tex`  
**Date:** 8 October 2026  
**Scope of this revision:** audit and incorporation of the two proposed extensions,
correction of the transfer framing, explicit transverse FC(3) consequences,
reproduction and extension of the exact regression suite, and preservation of the
suspended smooth-square record.

## 1. Audit outcome

Both proposed extensions have complete proofs in this revision. No extra weighted
hypothesis is required for the general linear-support theorem: a nonzero socle
coefficient of the canonical truncated exponential is automatically terminal.
The codimension-one transfer is purely arithmetic and generalizes to all
dimensions. Its dimension-dependent sign must be retained.

The original author of the supplied comments reports a line-by-line audit of the
original main text. This memorandum records a further check of the proposed
extensions and their supporting arguments; it does not present the reported
review as human refereeing or proof-assistant certification. Novelty has not been
established, and the draft does not settle unrestricted FC(3).

## 2. General transverse linear-support theorem

Write `f = h(z) + sum beta_i(z) x_i + H(x,z)`, where the active coefficients have
`beta_i(0) = alpha_i != 0`, the transverse part `h` has order at least two, and
all monomials of `H` have active degree at least two.

The proof establishes, in the transverse Frobenius algebra,

```
P_p(T) = L_s( E_h(T) B_p(T,z) ),
deg_T B_p <= r(p-1),
[T^(r(p-1))] B_p = prod (-alpha_i)^(p-1) prod alpha_i/(alpha_i+g_i(z)).
```

The last product is a unit with constant term one. The active-degree-one terms
are resummed, not discarded. Active-degree-at-least-two terms have strictly
lower degree in `B_p`. The proof checks integrality before applying transverse
truncation; it does not divide by `n!` in characteristic `p`.

If `E_(h,n) = lambda S_s`, then

```
d E_(h,n+1) = E_(h,n) dh = lambda S_s dh = 0.
```

The coefficients of `dh` belong to the maximal ideal. The only elements killed
by every partial derivative in the Frobenius algebra are scalars, and positive
exponential coefficients vanish at the origin. Therefore `E_(h,j)=0` for every
`j>n`. This establishes the step left implicit in the review's proof sketch.

It follows that

```
deg P_p = r(p-1)+n,
[T^(r(p-1)+n)] P_p = (-1)^s lambda prod (-alpha_i)^(p-1) != 0.
```

For eventual moment vanishing, the reduction of `C_f` is a polynomial of degree
at most a fixed `M`, with constant coefficient one; `Q_p` has degree `rp` and
unit leading coefficient. Taking `n>r+M` is contradictory. If `h=0`, the opposite
degree inequality `deg P_p < rp` is contradictory. The conclusion is infinitely
many nonzero moments, not a quantitative bound on gaps.

The number-field result extends to complex coefficients on finite constructible
charts for which every algebraic member has the certificates. No claim is made
that specialization preserves an arbitrary infinite modular pattern.

## 3. Wilson complement and transfer

For homogeneous `G` of degree `m(p-1)-j`, `0 <= j <= p-1`, the Wilson identity is

```
L_m(G) = (-1)^(m+j) [S_m](G R^j)/j!,  R=sum x_i.
```

It follows by taking the degree-`j` homogeneous part of the product of truncated
exponentials `prod E_p(-x_i)`. The restriction `j<p` is essential to this simple
factorial expression.

For a socle certificate in `m-1` variables, functorial substitution gives the
homogeneous representative `lambda (prod U_i)^(p-1)` in `m` variables. Taking
`j=p-1`, Wilson and the socle determinant law yield

```
c_n(h(U_1,...,U_(m-1))) = (-1)^(m-1) lambda det(U_1,...,U_(m-1),R)^(p-1).
```

The formula is valid also at zero determinant; only the nonvanishing conclusion
requires transversality. In three variables the sign is positive. In even
ambient dimension it is negative at odd primes.

No face identity, leading-form dominance, or analytic transport theorem is used.
The full polynomial must lie in the displayed linear-form subalgebra; bottom/top
agreement alone is insufficient. The exact face identity remains in the paper
because the derivative-insertion defect still uses it.

## 4. Consequences and reframing

The new Corollary 5.8 gives the previously omitted FC(3) exclusions for linear
part `alpha*x` with nonsingular quadratic, squarefree cubic or quartic, or
qualifying weighted-invertible transverse restriction. Terms involving `x` are
unrestricted. The weighted statement still requires strict higher weight in the
chosen finite formal-coordinate chart.

The transfer is no longer called a joint bottom/top obstruction in the title,
abstract, introduction, or Section 6. The genuine arithmetic/triangle combination
is the all-homogeneous-ternary-quadratics theorem, now Theorem 6.8.

The remaining insertion congruence is unchanged mathematically and is now
numbered (24). It remains a necessary condition, not a general contradiction.
The general geometric observability and descent issues are not solved by this
revision.

## 5. Attribution check

The relevant original source was reopened during this revision: van den Essen,
Wright, and Zhao, *On the Image Conjecture*, arXiv:1008.3962, Section 4.
The following attributions are confirmed:

- Remark 4.5: algebraic-coefficient reduction.
- Proposition 4.7: monomial times a polynomial with nonzero constant term.
- Proposition 4.8: nonzero constant term.
- Proposition 4.11: powers of homogeneous linear forms.
- Proposition 4.14: homogeneous binary quadratics.
- Proposition 4.16: equal-degree diagonal forms.

This checks the particular attribution question raised by the review. It is not a
new comprehensive novelty search; the other bibliography entries and previously
recorded arithmetic inputs were not all re-audited in this revision.

## 6. Exact checks actually rerun

The original ZIP contains `checks/audit_checks.py`; its bytes were recovered and
retained unchanged. A fresh run passed **1,896 assertions**, reproducing the
original report.

The new `checks/revision_checks.py` passed **335 additional assertions**, including
full original-numerator versus factorized-numerator comparisons; terminal socle
coefficients at indices at least `p`; unrestricted active-variable terms;
quadratic/cubic/quartic/weighted transverse examples; coefficients over
`F_5[a]/(a^2-2)` where `a^5 != a`; Wilson complements with terms outside the
Frobenius box; codimension-one transfer in dimensions two, three, and four; and
zero-determinant cases. Selected formulas are also compared with exact integer
factorial moments.

**Total: 2,231 passing finite exact assertions.** The JSON reports give the
per-category counts. These are not 2,231 proofs, exhaustive checks, or formal
certificates. The all-orders smooth-square correspondence is not certified by
these tests and remains outside the main-text proofs.

## 7. PDF validation

The revised source compiled to **20 pages** with pdfLaTeX/latexmk. The final log
contains no undefined-reference, overfull-box, or underfull-box warnings. Every
page was rendered with MuPDF and visually inspected, including the new Section 3
and the replacement Section 6 proof. No extracted text block is outside its page.
No rendered proof formula or table is clipped. Build intermediates and render
images are excluded from the delivery archive.

## 8. Preservation and provenance

The original source, PDF, ZIP, and merged context were not overwritten. The
revision has a separate output directory and filename.

Original LaTeX source SHA-256:
`1ade393b5eafa8150d511696131d1177861556b69af2307449a8b3b268d3c937`

Appendix A is identical as UTF-8 text between the original and revised source.
Its SHA-256, from its section heading up to the Appendix B heading, is:
`9fa19a1bb612a2c996cfe0c7d0a8be8a839ff9927027e3bc0acfab6004d5677a`

The main input merged context is preserved unchanged. Its SHA-256 is:
`ffae46d705badd51066055e05408674fcee8582299f83d7c294989a85c278bf3`

Appendix A remains suspended, retaining `alpha^p`, the primitive-character
restriction, and the uncompleted all-orders outline. The unified patch records
all source changes elsewhere. `MANIFEST.sha256` hashes the delivered files.
No GitHub write, pull request, or persistent-library modification was performed.
