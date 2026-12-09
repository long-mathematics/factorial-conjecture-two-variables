#!/usr/bin/env python3
"""Check the unchanged distributed files against manifest.json."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    manifest = json.loads((root/'manifest.json').read_text(encoding='utf-8'))
    failures = []
    for name, expected in manifest['files'].items():
        path = root/name
        if not path.is_file():
            failures.append(f'missing: {name}')
        elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            failures.append(f'changed: {name}')
    if failures:
        raise SystemExit('\n'.join(failures))
    print(f"All {len(manifest['files'])} distributed file hashes match.")


if __name__ == '__main__':
    main()
