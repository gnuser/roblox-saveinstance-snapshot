"""Verify the vendored Luau sources offline; never execute them."""
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SOURCES = {'loader.luau.txt', 'saveinstance.luau.txt', *(
    f'deps/{name}.luau.txt' for name in
    ('Base64', 'llz4', 'StreamBuffer', 'UniversalMethodFinder'))}


def verify():
    seen = set()
    for manifest in ('SHA256SUMS', 'deps/SHA256SUMS'):
        for line in (ROOT / manifest).read_text().splitlines():
            digest, filename = line.split(maxsplit=1)
            name = Path(filename).as_posix()
            if name not in SOURCES or name in seen:
                raise ValueError(f'unexpected or duplicate entry: {name}')
            source = ROOT / name
            if source.resolve() != source or sha256(source.read_bytes()).hexdigest() != digest:
                raise ValueError(f'invalid snapshot: {name}')
            seen.add(name)
    if seen != SOURCES:
        raise ValueError(f'missing entries: {sorted(SOURCES - seen)}')
    print(f'OK: {len(seen)} local sources verified; no network or Luau execution.')


if __name__ == '__main__':
    try:
        verify()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
