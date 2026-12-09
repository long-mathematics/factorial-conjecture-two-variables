# FC(2) coefficient transport: exact checks

Companion to **Coefficient Insertions and Finite Contact in the FC(2)
Transport Method**, Christopher D. Long, 7 October 2026.

The complete mathematical deliverable is the self-contained TeX source and
the rendered PDF. The checks below verify displayed identities and specific
counterexamples. They do not prove the Strong Factorial Conjecture, infer a
universal bound from sampled indices, or formally verify analytic continuation.

## Run

The scripts require Python 3 and SymPy. From this directory, run:

```sh
python3 fc2_support_principal_parts_check.py
python3 fc2_insertion_extension_check.py
python3 fc2_critical_fiber_completion_check.py
python3 fc2_polynomial_trace_projector_check.py
python3 fc2_finite_bridge_checks.py
```

Each script uses exact arithmetic and raises an assertion error on failure.
The included verification record reports the successful runs used for this
note. SymPy is not bundled.

## Coverage

| Script | Mathematical check |
| --- | --- |
| `fc2_support_principal_parts_check.py` | Exact sparse Wronskians, the sharp ramification family, failure of linear support residue tests, and the quadratic residue repair. |
| `fc2_insertion_extension_check.py` | Top, lower, and constant coefficient directions; gamma normalizations; root filters; logarithmic coefficient prefactors; shifted Mittag–Leffler series; and constant translation of the negative-part formula. |
| `fc2_critical_fiber_completion_check.py` | Simultaneous critical points and nilpotent jets over one nonzero value; the Euler coordinate identity; a homogeneous degree-18 insertion; conjugate normalization; exact positive residues; and a generic-fiber specialization caveat. |
| `fc2_polynomial_trace_projector_check.py` | Block-average polynomial projectors for the incomparable decompositions of the sixth Chebyshev polynomial, including the one-block projector. |
| `fc2_finite_bridge_checks.py` | The nonflat counterexample showing that adjoint constraints cannot replace the original scalar window; Euler and coordinate-face identities; Artin-ring nonclosure; and an exact vanishing exponential period with a nonnegative polynomial weight. |

## Theorems and limitations

The note extends the revised FC(2) full-history kernel and path-module
mechanism. It proves a graded insertion calculus for every original
coefficient direction, a local quadratic support-detection theorem, and a
global critical-fiber realization of the conjugate vector by a fixed plane
of original coefficient directions. The construction has a degree-dependent
insertion-order bound. A hypothetical support-sized zero window gives a
genuine finite adjoint polynomial and a common contour weight for the
inserted transforms.

No implication from those finite scalar values to arbitrary transverse
coefficient-derivative vanishing is assumed. The original scalar window,
complete histories, coordinate faces, regular endpoints, and the contribution
at zero must all be retained. The contact inequality
`ord_(u=0) L((f+u)^m) <= N(f)-1` remains unproved.

The algebraic insertion construction preserves algebraic coefficients and
uses the Lindemann–Weierstrass pairing. The variant for arbitrary complex
coefficients absorbs the nonzero exponential weights into the interpolation
data, and need not have algebraic insertion coefficients. Consequences
invoking the full FC(2) theorem retain its stated flat-case EIT I dependency.

## Rebuild the PDF

With a standard TeX Live installation, place the separately supplied
self-contained source in a working directory and run:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error fc2_coefficient_transport_extension.tex
```

No external proof fragments are required to compile that source.
