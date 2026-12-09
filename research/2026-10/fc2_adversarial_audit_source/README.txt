FC(2): fresh adversarial audit
Audit date: 7 October 2026 (UTC)

MAIN REPORT
  fc2_adversarial_audit.tex

VERDICT
  No fatal gap or concrete counterexample was found in the audited
  nonflat proof chain. The full FC(2) corollary keeps its explicit
  dependency on the pinned EIT I single-integral theorem. The EIT
  proof was itself reviewed and no circularity or substantive gap
  was found relative to its standard external theorems.

  This is internal mathematical review, not formal certification or
  an independent human referee report. The candidate was preserved
  unchanged. The report gives precise scope and recommended wording.

INCLUDED NOTES
  kernel_note.txt
    Exact kernel, all-orders quadratic and perfect-power tests,
    finite fractional-class extraction, and retained histories.
  module_note.txt
    Primary-source module identification, zero leaf, block traces,
    maximal ramification, conjugation, and arithmetic contradiction.
  dependency_note.txt
    Specialization, endpoint closure, uniform radial limit,
    EIT I proof-chain audit, and checked primary references.

IDENTITY CHECK
  verify_frozen_candidate.py uses only the standard library.
  identity_verification.json records the actual checks made here.
  This verifies the reviewed bytes, not the mathematics.

  Example with the earlier candidate artifacts:
    python3 verify_frozen_candidate.py \
      --candidate-pdf /path/to/fc2_proof_candidate.pdf \
      --candidate-archive /path/to/fc2_proof_candidate_source.zip \
      --candidate-source-dir /path/to/fc2_proof_source \
      --eit-source /path/to/eit_paper_i.tex

  The last two arguments are optional.

BUILD
  latexmk -pdf -interaction=nonstopmode -halt-on-error \
    fc2_adversarial_audit.tex

  A standard TeX Live installation with the packages in the preamble
  is sufficient. The delivered PDF was compiled and visually checked.

SOURCE RECORD
  audit_manifest.json gives checksums of this report's source files,
  supporting notes, and delivered PDF. No original candidate source
  files were changed or duplicated into this archive.

MATHEMATICAL STRESS TESTS
  The report's quadratic coefficient identity was derived for the
  whole series by an independent beta-integral calculation.
  The perfect-power identity is an exact elementary calculation.
  Their proofs are in the report and kernel note. They are not
  claims that a finite numerical computation proves FC(2).
