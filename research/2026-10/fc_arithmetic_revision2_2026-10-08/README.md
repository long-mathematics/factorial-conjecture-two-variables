# Arithmetic obstructions to vanishing factorial moments — revision 2

**Author:** Christopher D. Long  
**Date:** 8 October 2026  
**Subtitle:** Truncated exponentials, transverse certificates, and homogeneous FC(3)

The working manuscript incorporates the subsequent review of the original
arithmetic package. It supplies the general transverse linear-support theorem,
replaces the codimension-one transfer proof by a Wilson-complement proof in every
dimension, and corrects the distinction between arithmetic transfer and the
homogeneous argument that actually combines arithmetic with triangle analysis.

## Files

- `fc_arithmetic_revision2.pdf`: compiled 20-page manuscript.
- `fc_arithmetic_revision2.tex`: editable LaTeX source.
- `AUDIT.md`: mathematical audit, qualifications, validation, and provenance.
- `CHANGES.md`: changes and theorem-number map from the first draft.
- `changes_from_v1.patch`: unified source diff against the supplied original.
- `checks/audit_checks.py`: original exact-check script, recovered unchanged from
  the original ZIP and rerun successfully.
- `checks/revision_checks.py`: additional exact checks for this revision.
- `checks/*results.json`: reproducible result reports.
- `MANIFEST.sha256`: hashes of delivery files.

## Main changes

Theorem 3.1 now permits any nonempty active linear support, provided the restriction
to the complementary coordinate subspace is zero or has nonzero socle certificates
at unbounded indices. All active-variable nonlinear terms are unrestricted. The
proof establishes that a socle coefficient is automatically terminal, then gives
an exact factorization of the rational numerator.

Corollary 5.8 records the resulting FC(3) cases with linear part `alpha*x` and a
binary transverse restriction with a nonsingular quadratic, squarefree cubic or
quartic, or qualifying weighted-invertible initial form.

Theorem 6.2 transfers a socle certificate from `m-1` variables to `m` variables
when the lower-dimensional linear forms, together with `R = sum(x_i)`, form a
coordinate system. Its value includes the sign `(-1)^(m-1)`. This is purely
arithmetic. The original face identity is retained as Lemma 6.3 for the insertion
defect in equation (24).

The homogeneous ternary quadratic theorem is now Theorem 6.8. Appendix A remains
**textually unchanged** and suspended; its all-orders modular correspondence is
still an outline and is not used in the main text.

## Reproduce

Python 3 and SymPy are required for the checks:

```sh
python checks/audit_checks.py --output checks/audit_results.json
python checks/revision_checks.py --output checks/revision_results.json
```

The rerun passed 1,896 original assertions and 335 additional assertions, 2,231 in
total. These are finite exact regression checks, not formal verification or an
exhaustive test of the theorems.

Compile with a standard TeX Live installation:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error fc_arithmetic_revision2.tex
```

The final compilation had no undefined-reference, overfull-box, or underfull-box
warnings. All 20 pages were rendered and inspected. No source, PDF, or appendix
from the original delivery was overwritten. General FC(3) and the next joint
obstruction remain unresolved by this draft; novelty is not established.
