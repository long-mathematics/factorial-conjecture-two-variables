# Revision notes — 7 October 2026

## Main proof

The earlier 17-page candidate has been reorganized as a standalone paper.
The new manuscript also has 17 pages, but now contains an expanded internal
path-module argument, the audit's analytic clarifications, and three
appendices. The main proof and provenance paragraph end on page 12;
appendices occupy the remainder of pages 12–16, and references are on page 17.

The revision incorporates the following mathematical clarifications.

1. The canonical logarithmic coefficient at a nonzero diagonal and the
   continued distinguished coefficient on the finite root cover are explicitly
   distinguished (Remark 2.3). No equality between different continued root
   sheets is asserted.
2. The full leaf identity is proved using a finite decomposition into Puiseux
   fractional classes and an exact integration-by-parts formula (Lemma 3.1).
   This replaces the more compressed infinite coefficientwise argument.
3. The continuation proof uses a local product with the fixed curve
   `sigma^D=A(t)` (Theorem 3.3). Fixed compact lifted paths are holomorphic in
   the parameter; lower root changes are retained. Only negative coefficients
   at nonzero terminal critical values are extracted.
4. The zero-leaf relation, endpoint averaging, planar endpoint separation,
   rational projector dichotomy, and actual path-module containment are proved
   explicitly (Section 4). The rational irreducibility theorem remains an
   identified external input (Theorem 4.2). This avoids giving the impression
   that a short elementary proof has replaced the underlying Schur-ring
   classification.
5. The simultaneous block trace, maximal-ramification choice, conjugate
   pairing, grouping of equal exponents, pure-power endpoints, specialization,
   and flat radial limit are all retained with their hypotheses stated.
6. The main result is split into an EIT-independent nonflat theorem and a
   full FC(2) corollary using the exact EIT I nonvanishing statement. The EIT
   manuscript is cited at the audited commit; its own separate source has
   not been modified.

## Attribution and appendices

One paragraph records how the OpenAI release suggested lines of investigation.
It does not attribute the FC(2) result or the classical multiplicity theorem
to the release. No release theorem is a dependency of the main proof.

Appendix A derives the linear jump discrepancy, an all-orders quadratic
logarithmic coefficient with a genuine root-sheet change, and a perfect-power
example with a changed lower root. These make the continuation conventions
checkable without reference to the audit report.

Appendix B credits Claire Moura for the classical multiplicity estimate and
separately cites the manuscript proof and Lean implementation in `openai/math`.
It includes an ordinary-point proof, the explicit rational system for weighted
inverse derivatives, a finite jet identity test, a zero-trace limitation, and a
conditional full-system observation criterion with a complete linear example.
None of these certificate results is needed by the main proof.

Appendix C retains the degree-six Chebyshev example with incomparable
compositions, three colliding critical points, and both endpoint values zero.
The earlier numerical tree figure and the historical repository-audit
section have been omitted. Bibliographic references are pinned or given by
published identifiers, and no earlier FC(2) draft is a cited input.

## Verification performed for this revision

The two scripts were executed successfully: 17 standard-library exact checks
and 405 SymPy exact checks. The LaTeX was compiled with `latexmk`, all labels
and bibliography keys were checked, and all 17 rendered pages were visually
inspected. The scripts test finite identities only. No fresh independent
referee audit or Lean build is claimed.

The earlier source archive's hash and its thirteen manifest entries match.
The currently mounted candidate PDF has a different byte hash from the one
recorded in the historical audit. The cause of that difference has not been
established. This revision is based on the matching source archive and the
readable audit text; it makes no new claim of byte identity for that earlier
PDF. Exact values are recorded in `input_integrity.json`.
