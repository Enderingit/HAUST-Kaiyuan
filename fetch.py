"""Download or verify the packed campus model. Python 3.9+, stdlib only."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import sys
import tempfile
import urllib.request

NAME = 'HAUST-Kaiyuan-M7.blend'
URL = 'https://github.com/Enderingit/HAUST-Kaiyuan/releases/download/sources-v1/' + NAME
SIZE = 733174677
SHA256 = '48a3abb82d753961d5786c59a88c00d90ca3c3c1f18f54bc66dbe3e6c68308d0'


def verify(file):
    if file.stat().st_size != SIZE:
        raise ValueError(f'Unexpected size: {file}. Existing files are never overwritten.')
    digest = hashlib.sha256()
    with file.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            digest.update(block)
    if digest.hexdigest() != SHA256:
        raise ValueError(f'SHA-256 mismatch: {file}. Keep any edits and download to a new folder.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--master', action='store_true', help='Download the model (default)')
    mode.add_argument('--verify', action='store_true', help='Only check the local model')
    parser.add_argument('--dir', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    target = args.dir / NAME
    if target.exists() or args.verify:
        verify(target)
    else:
        args.dir.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=args.dir) as folder:
            part = Path(folder) / NAME
            with urllib.request.urlopen(URL, timeout=120) as response, part.open('xb') as out:
                shutil.copyfileobj(response, out, 1024 * 1024)
            verify(part)
            # Install without replacing a local file created during download.
            try:
                os.link(part, target)
            except FileExistsError:
                verify(target)
            except OSError:
                with part.open('rb') as src, target.open('xb') as out:
                    shutil.copyfileobj(src, out)
                verify(target)
    print(f'OK {SHA256}  {target}')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
