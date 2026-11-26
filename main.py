"""One Star, Five Stars for the Food — alien tourist review.

Writes the single-sentence review from entry.txt to the output
directory make.fun expects, then verifies the copy byte for byte.
Python 3.13 standard library only; no network, no subprocess, no eval.
"""

import hashlib
import os
import sys
from pathlib import Path


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.txt"

    data = source.read_bytes()
    if len(data) > 200:
        print(f"entry too long: {len(data)} bytes (max 200)", file=sys.stderr)
        return 1
    text = data.decode("utf-8")
    if len(text) > 200:
        print(f"entry too long: {len(text)} chars (max 200)", file=sys.stderr)
        return 1

    destination.write_bytes(data)

    written = destination.read_bytes()
    if written != data:
        print("verification failed: output differs from entry.txt",
              file=sys.stderr)
        return 1
    if len(written) != len(data):
        print("verification failed: size mismatch", file=sys.stderr)
        return 1

    print(f"wrote {destination} ({len(written)} bytes, "
          f"sha256 {sha256_hex(written)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
