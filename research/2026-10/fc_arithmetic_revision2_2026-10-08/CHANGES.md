# Changes from the first arithmetic draft

## Mathematical changes

1. Replaced the old main linear-support statement by the general transverse
   socle-certificate theorem, Theorem 3.1. The at-least-`m-1` result is retained as
   Corollary 3.2, including the one-variable case with no active linear term.
2. Supplied the missing terminality argument:
   `d E_(h,n+1) = E_(h,n) dh = 0` when `E_(h,n)` is in the socle. The derivative
   kernel and origin normalization force the next coefficient, and hence all later
   coefficients, to vanish. No new terminality hypothesis is needed.
3. Proved the exact numerator factorization after summing active-degree-one terms.
   The leading unit is `prod alpha_i/(alpha_i+g_i(z))`; its constant term is one.
   Active-degree-at-least-two terms strictly lower the active numerator degree.
4. Explicitly retained `C_f(0)=1` and the unit leading coefficient of `Q_p` in the
   eventual-vanishing degree contradiction.
5. Added Corollary 5.8 for one-active-linear-coordinate FC(3), using the binary
   quadratic/cubic/quartic and weighted-invertible certificates already proved.
6. Added the homogeneous Wilson-complement formula, Lemma 6.1, and generalized
   codimension-one transfer to every dimension in Theorem 6.2. The universal sign
   is `(-1)^(m-1)`; the ternary sign is positive.
7. Retained the exact face identity, now Lemma 6.3, and its forced insertion defect,
   now equation (24). The Wilson proof does not use faces.
8. Stated positive-weight homogeneity explicitly in Corollary 4.4.

## Framing and scope

The subtitle and abstract no longer call codimension-one transfer a joint
lowest-form/leading-form obstruction. Section 6 is now “Arithmetic transfer and
the homogeneous quadratic test.” Its arithmetic transfer has no leading-form
asymptotic input. The actual arithmetic/triangle combination is Theorem 6.8.

Section 7.3 records the surviving one-active-linear-variable case as a nonzero
transverse restriction lacking the stated unbounded certificates. It no longer
lists the newly excluded transverse cases as outstanding.

All complex-coefficient extensions retain the finite-parameter constructibility
qualification: every algebraic member of the selected chart must have the required
certificates. Arbitrary prime patterns are not preserved by specialization.

## Preservation

Appendix A has exactly the same UTF-8 text as in the original LaTeX source. Its
suspended status, `alpha^p` prefactor, primitive-character restriction, and outline
status are unchanged. The original files are preserved separately.

The original `checks/audit_checks.py` is included unchanged; it was present in the
original ZIP, though not linked individually in the prior response. The revision
adds a second independently runnable check script rather than changing its counts.

## Number map

| Original | Revision 2 |
|---|---|
| Theorem 3.1, at least `m-1` active coefficients | Corollary 3.2; generalized by new Theorem 3.1 |
| Corollary 4.4 | Same number; positive-weight hypothesis now explicit |
| Proposition 5.7, binary certificates | Same number; followed by new Corollary 5.8 |
| Lemma 6.1, face identity | Lemma 6.3 |
| Theorem 6.2, ternary transfer | Theorem 6.2, generalized to every dimension |
| Corollary 6.3, common-null quadratic | Corollary 6.4 |
| Corollary 6.4, concurrent cubic | Corollary 6.5 |
| Lemma 6.5, triangle Cauchy transform | Lemma 6.6 |
| Lemma 6.6, powers of a linear form | Lemma 6.7 |
| Theorem 6.7, all homogeneous ternary quadratics | Theorem 6.8 |
| Corollary 6.8, radial quadratic lifts | Corollary 6.9 |
| Equation (17), forced insertion defect | Equation (24), same label `eq:forced-defect` |
