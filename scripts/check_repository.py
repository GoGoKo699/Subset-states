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
    new = json.loads((ROOT / 'validation/entropy_maximum_sha256.json').read_text())
    if set(manifest['files']) & set(new['files']):
        errors.append('new and historical evidence manifests overlap')
    actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / 'data/entropy_maximum').glob('*.csv')}
    if actual != set(new['files']):
        errors.append('December CSV files differ from their manifest inventory')
    for name, expected in (manifest['files'] | new['files']).items():
        path = ROOT / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            errors.append(f'released evidence changed or missing: {name}')
    for name, expected in new['reconstructed_raw_csv_sha256'].items():
        stem = Path(name).stem
        shards = sorted((ROOT / 'data/entropy_maximum').glob(f'{stem}_*.csv'))
        digest = hashlib.sha256()
        header = None
        for path in shards:
            first, sep, rest = path.read_bytes().partition(b'\n')
            if header is None:
                header = first
                digest.update(first + sep)
            elif first != header:
                errors.append(f'raw CSV shard header differs: {path.name}')
            digest.update(rest)
        if not shards or digest.hexdigest() != expected:
            errors.append(f'reconstructed raw CSV has changed: {name}')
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
    print(f'PASS: {len(manifest["files"]) + len(new["files"])} evidence checksums; {docs} Markdown documents; '
          'native mathematics; local link paths and fragments; no TeX/PDF artifacts.')


if __name__ == '__main__':
    main()
