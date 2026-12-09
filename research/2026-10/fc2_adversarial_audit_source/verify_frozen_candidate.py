#!/usr/bin/env python3
"""Verify the exact source/PDF record reviewed in the FC(2) audit.

This checks artifact identity, not the mathematics of FC(2).
Only Python's standard library is used.
"""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

PDF_SHA = "c5f71f16811c26d05e0e6725a419135310d2f84ded5deca0906fea822fcada67"
ZIP_SHA = "721929b67ee9c71d555a63b8b8f972484f77d1f7cf7225896e140e67cfec70a9"
EIT_SHA = "b167f0a441c32e96b4c7dbe115f4eea984e0be48b51666f98a293b7a8f4eaca2"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: expected {expected}, found {actual}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--candidate-pdf", type=Path, required=True)
    ap.add_argument("--candidate-archive", type=Path, required=True)
    ap.add_argument("--candidate-source-dir", type=Path)
    ap.add_argument("--eit-source", type=Path)
    args = ap.parse_args()
    check(digest(args.candidate_pdf.read_bytes()), PDF_SHA, "PDF")
    check(digest(args.candidate_archive.read_bytes()), ZIP_SHA, "Archive")
    entries = []
    with zipfile.ZipFile(args.candidate_archive) as archive:
        manifest_paths = [
            n for n in archive.namelist() if n.endswith("/manifest.json")
        ]
        if len(manifest_paths) != 1:
            raise ValueError("Expected exactly one candidate manifest")
        manifest_path = manifest_paths[0]
        prefix = manifest_path.rsplit("/", 1)[0] + "/"
        manifest = json.loads(archive.read(manifest_path))
        check(manifest["pdf_sha256"], PDF_SHA, "Manifest PDF record")
        for name, expected in manifest["files"].items():
            check(digest(archive.read(prefix + name)), expected, name)
            if args.candidate_source_dir:
                check(
                    digest((args.candidate_source_dir / name).read_bytes()),
                    expected,
                    "Working source: " + name,
                )
            entries.append({"file": name, "sha256": expected, "matched": True})
    if args.eit_source:
        check(digest(args.eit_source.read_bytes()), EIT_SHA, "Pinned EIT source")
    print(json.dumps({
        "identity_verified": True,
        "mathematical_certification": False,
        "candidate_pdf_sha256": PDF_SHA,
        "candidate_archive_sha256": ZIP_SHA,
        "eit_source_checked": bool(args.eit_source),
        "eit_source_sha256": EIT_SHA if args.eit_source else None,
        "working_source_compared": bool(args.candidate_source_dir),
        "manifest_entries": entries,
    }, indent=2))


if __name__ == "__main__":
    main()
