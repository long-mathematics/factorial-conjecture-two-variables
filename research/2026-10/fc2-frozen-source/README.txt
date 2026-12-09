FC(2) proof candidate — 7 October 2026
Author: Christopher D. Long

MAIN DOCUMENT
  fc2_proof.tex
  analytic.tex
  monodromy.tex
  closure.tex
  repository_audit.tex
  checks.tex

STATUS
  The manuscript contains a complete candidate proof of the nonflat
  projective-leading case. The general FC(2) corollary additionally uses
  the explicitly stated EIT I single-integral nonvanishing theorem.

  Three independent internal mathematical audits found no concrete
  remaining gap in the final analytic/module/arithmetic chain.
  This is not an independent referee report or a Lean formalization.
  No historical-priority claim is made.

BUILD
  Run from this directory:
    latexmk -pdf -interaction=nonstopmode -halt-on-error fc2_proof.tex

  Alternatively run pdflatex at least twice, until references stabilize.
  A standard TeX Live installation with the packages named in the
  preamble is sufficient.

EXACT CHECKS
  python fc2_degree6_exact_check.py
    Uses only Python's standard library.
    Performs 17 exact checks in Q(sqrt(3)).
    Writes fc2_degree6_exact_check.json next to the script.

  python fc2_quartic_figure.py
    Requires NumPy and Matplotlib for the numerical illustration.
    Its 18 symbolic checks use exact rational arithmetic.
    Regenerates the quartic PDF, PNG, and verification JSON next to the
    script. The numerical plot illustrates topology proved algebraically
    in the manuscript; it is not a proof of FC(2).

  The two JSON files supplied in this bundle record the checked results.
  The 35 exact finite checks do not certify the infinite theorem.

FIGURE
  fc2_quartic_inverse_tree.pdf
  fc2_quartic_inverse_tree.png

SOURCE SNAPSHOTS
  openai/math:
    adc7f1241b42e322a6451854ab7e4b4c146bf78a

  long-mathematics/exponential-integral-theorem:
    22d98c4f27e606b5b25fa673c33f9c56c53cc86b

  Pakovich–Muzychuk, Solution of the polynomial moment problem:
    arXiv:0710.4085v2
    https://arxiv.org/html/0710.4085v2

  The bibliography in fc2_proof.tex provides precise theorem and file
  references. The openai/math Lean source statements were inspected;
  their Lean build was not rerun.

REVIEW PRIORITIES
  1. Exact full-leaf Puiseux extraction.
  2. Continuation of the Volterra correction with every history retained.
  3. Identification of the actual signed-leaf module with the published
     polynomial moment module.
  4. The all-block trace identity and conjugate pairing.
  5. The separate EIT I dependency for the flat stratum.

