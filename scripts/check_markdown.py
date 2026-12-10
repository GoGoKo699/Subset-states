"""Validate native mathematics and local links in repository Markdown."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


MATH_BLOCK = re.compile(r'^```math\s*\n(.*?)^```\s*$', re.M | re.S)


def validate_math(content: str) -> list[str]:
    """Catch source damage; actual GitHub rendering still needs visual review."""
    errors: list[str] = []
    blocks = MATH_BLOCK.findall(content)
    if len(blocks) != len(re.findall(r'^```math\s*$', content, re.M)):
        errors.append('unclosed native math fence')
    prose = MATH_BLOCK.sub('', content)
    prose = re.sub(r'^```.*?^```\s*$', '', prose, flags=re.M | re.S)
    prose = re.sub(r'\$`([^`\n]+)`\$', r'$\1$', prose)
    prose = re.sub(r'`[^`\n]*`', '', prose)
    expressions = list(blocks)
    for line in prose.splitlines():
        line = re.sub(r'\\\$', '', line)
        if line.count('$') % 2:
            errors.append('unbalanced inline math delimiters')
        expressions.extend(re.findall(r'\$([^$]+)\$', line))
    for expression in expressions:
        # Literal braces are escaped; grouping braces must be balanced.
        grouping = re.sub(r'\\[{}]', '', expression)
        depth = 0
        for char in grouping:
            depth += (char == '{') - (char == '}')
            if depth < 0:
                break
        if depth != 0:
            errors.append('unbalanced mathematical grouping braces')
        environments: list[str] = []
        for kind, name in re.findall(r'\\(begin|end)\{([^}]+)\}', expression):
            if kind == 'begin':
                environments.append(name)
            elif not environments or environments.pop() != name:
                errors.append('mismatched mathematical alignment environment')
        if environments:
            errors.append('unclosed mathematical alignment environment')
        if re.search(r'\\(?:ket|bra|braket|Tr)\b', expression):
            errors.append('undefined macro in native math')
        if re.search(r'\\(?:tag|operatorname)\b', expression):
            errors.append('math macro failed the GitHub rendering review; use an explicit label or upright text')
    if re.search(r'\\(?:documentclass|usepackage|newcommand|renewcommand)\b', prose):
        errors.append('standalone document commands do not belong in Markdown')
    return list(dict.fromkeys(errors))


def anchors(content: str) -> set[str]:
    """Explicit IDs plus GitHub-style heading IDs used by these documents."""
    prose = re.sub(r'^```.*?^```\s*$', '', content, flags=re.M | re.S)
    result = set(re.findall(r'<a id="([^"]+)"></a>', prose))
    counts: Counter[str] = Counter()
    for heading in re.findall(r'^#{1,6}\s+(.+)$', prose, re.M):
        slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        count = counts[slug]
        result.add(f'{slug}-{count}' if count else slug)
        counts[slug] += 1
    return result


def validate_local_links(content: str, path: Path) -> list[str]:
    """Check relative paths and Markdown fragments without fetching external URLs."""
    errors: list[str] = []
    # This repository uses inline links without spaces or optional titles.
    for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', content):
        url = urlsplit(target)
        if url.scheme or url.netloc:
            continue
        destination = path.parent / unquote(url.path) if url.path else path
        if url.path and not destination.exists():
            errors.append(f'broken local link: {target}')
            continue
        if not url.fragment or not destination.is_file() or destination.suffix != '.md':
            continue
        if unquote(url.fragment) not in anchors(destination.read_text(encoding='utf-8')):
            errors.append(f'broken local fragment: {target}')
    return errors
