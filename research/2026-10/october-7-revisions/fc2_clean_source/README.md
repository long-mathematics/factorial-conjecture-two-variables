# Factorial Moments in Two Variables

Christopher D. Long — 7 October 2026.

## Contents

- `factorial_conjecture_two_variables.tex`: the complete standalone, 11-point A4 LaTeX manuscript.
- `factorial_conjecture_two_variables.pdf`: the compiled manuscript.
- `verify_degree6.py`: 17 exact checks using only the Python standard library.
- `verify_identities.py`: 405 exact checks using SymPy.
- `verification_*.json`: the results of the exact checks.
- `source_references.json`: precise external source identifiers.
- `validation.json`: build, reference, and page-layout checks.
- `manifest.json` and `verify_manifest.py`: integrity checks for the distributed files.

All LaTeX content is in one file. No external images or bibliography database
are required. Standard installed LaTeX fonts are used; no font files are bundled.

## Build

With a standard TeX Live or comparable installation:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error factorial_conjecture_two_variables.tex
```

Alternatively, run `pdflatex factorial_conjecture_two_variables.tex` twice.
A Makefile is supplied. The PDF byte hash can change on recompilation because
of PDF metadata.

## Exact checks

The degree-six checker has no third-party dependencies. The other checker
requires SymPy.

```sh
python verify_degree6.py
python verify_identities.py
```

The supplied result files record the Python and SymPy versions used where
relevant. These are exact checks of finite identities, not formal verification
of analytic continuation, polynomial monodromy, EIT I, or FC(2).

## Mathematical dependencies

The nonflat argument uses classical Lindemann–Weierstrass and the explicitly
stated rational top-component irreducibility theorem of Pakovich–Muzychuk.
The endpoint averaging, planar separation, actual path-module containment,
full analytic transport, block traces, and arithmetic pairing are proved in
this document. The underlying rational Schur-ring classification is not
silently treated as elementary or reproved.

The flat conclusion uses the precisely stated single-integral nonvanishing
corollary of the pinned EIT I research manuscript. The full FC(2) corollary is
explicit about that input. The manuscript remains unrefereed and is not a
Lean formalization.

No theorem from `openai/math` is needed for the main proof. Its role is
recorded in one research-provenance paragraph. Moura's classical multiplicity
estimate and its formal proof in the release are distinguished in Appendix B;
the appendix includes a proof of the form needed and applications to finite
branch-density certificates. The appendix does not claim an effective bound
for the first nonzero factorial moment in arbitrary degree.

## Integrity

Run `python verify_manifest.py` to check the distributed files against the
manifest. The manifest is a record of this source package, not an assertion
that rebuilding a PDF must produce identical metadata.
