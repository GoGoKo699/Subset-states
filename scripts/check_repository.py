#!/usr/bin/env python3
"""Check the Markdown-only documentation policy and frozen evidence checksums."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

from check_markdown import validate_local_links, validate_math

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'.git', '.venv', 'venv', 'env', 'generated', '__pycache__', 'build', 'dist'}
FORBIDDEN = {'.tex', '.bib', '.sty', '.cls', '.aux', '.bbl', '.blg', '.pdf'}


def main() -> None:
    errors: list[str] = []
    manifest = json.loads((ROOT / 'validation/evidence_sha256.json').read_text())
    for name, expected in manifest['files'].items():
        path = ROOT / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            errors.append(f'released evidence changed or missing: {name}')
    files = [p for p in ROOT.rglob('*') if p.is_file()
             and not any(part in SKIP or part.endswith('.egg-info') for part in p.relative_to(ROOT).parts)]
    for path in files:
        rel = path.relative_to(ROOT)
        if path.suffix.lower() in FORBIDDEN:
            errors.append(f'unsupported document/build artifact: {rel}')
        if path.suffix == '.txt' and path.name not in {'requirements.txt', 'requirements-tested.txt'}:
            errors.append(f'narrative text should be Markdown: {rel}')
        if path.suffix != '.md':
            continue
        content = path.read_text(encoding='utf-8')
        errors.extend(f'{rel}: {message}' for message in validate_math(content))
        errors.extend(f'{rel}: {message}' for message in validate_local_links(content, path))
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        raise SystemExit(1)
    docs = sum(p.suffix == '.md' for p in files)
    print(f'PASS: {len(manifest["files"])} evidence checksums; {docs} Markdown documents; '
          'native mathematics; local link paths and fragments; no TeX/PDF artifacts.')


if __name__ == '__main__':
    main()
