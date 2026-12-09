# Factorial Moments in Two Variables

Christopher D. Long — revised 7 October 2026.

## Contents

- `fc2_revised.tex`: the complete standalone, 11-point A4 LaTeX manuscript.
- `fc2_revised.pdf`: the compiled 17-page manuscript.
- `verify_degree6.py`: 17 exact checks using only the Python standard library.
- `verify_identities.py`: 405 exact checks using SymPy.
- `verification_*.json`: the results of the checks actually run for this revision.
- `REVISION_NOTES.md`: the mathematical and editorial changes.
- `source_references.json`: precise external source identifiers.
- `input_integrity.json`: checks of the earlier source archive used for this revision.
- `validation.json`: build, reference, and page-layout checks for this revision.
- `manifest.json` and `verify_manifest.py`: integrity checks for the distributed files.

The manuscript does not load or cite any earlier partially repaired FC(2) draft.
All LaTeX content is in one file. No external images or bibliography database
are required. Standard installed LaTeX fonts are used; no font files are bundled.

## Build

With a standard TeX Live or comparable installation:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error fc2_revised.tex
```

Alternatively, run `pdflatex fc2_revised.tex` twice. A Makefile is supplied.
The PDF's byte hash can change on recompilation because of PDF metadata.

## Exact checks

The degree-six checker has no third-party dependencies. The other checker
requires SymPy (`python -m pip install sympy` when it is not already installed).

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

Run `python verify_manifest.py` before changing or rebuilding any distributed
files. The manifest is a record of this distribution, not an assertion that
rebuilding a PDF must produce identical metadata. Neither the earlier
candidate nor the separate EIT repository was modified by this revision.
