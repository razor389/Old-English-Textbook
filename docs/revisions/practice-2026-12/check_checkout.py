"""Check a fresh checkout against the accepted TeX bytes before a rebuild."""

import argparse
import hashlib
import json
from pathlib import Path


def differences(root):
    """Only offer a line-ending repair that reproduces the recorded SHA-256."""
    manifest = json.loads((root / "book/preservation.json").read_text(encoding="utf-8"))
    fixes = []
    for entry in manifest["files"]:
        name = entry["path"]
        if not name.endswith(".tex"):
            continue
        path = (root / name).resolve()
        path.relative_to((root / "typesetting").resolve())
        original = path.read_bytes()
        if hashlib.sha256(original).hexdigest() == entry["sha256"]:
            continue
        restored = original.replace(b"\n", b"\r\n")
        if b"\r" in original or hashlib.sha256(restored).hexdigest() != entry["sha256"]:
            raise ValueError(f"{name} differs beyond the expected LF to CRLF conversion")
        fixes.append((path, original, restored))
    return fixes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--restore", action="store_true", help="Restore exact accepted CRLF bytes")
    root = Path(__file__).resolve().parents[3]
    args = parser.parse_args()
    fixes = differences(root)
    for path, original, restored in fixes:
        print(path.relative_to(root))
        if args.restore:
            if path.read_bytes() != original:
                raise ValueError(f"{path} changed during inspection")
            path.write_bytes(restored)
    if args.restore:
        fixes = differences(root)
    print(f"TeX files needing accepted line endings: {len(fixes)}")
    return 1 if fixes else 0


if __name__ == "__main__":
    raise SystemExit(main())
