"""Download the two public input files from their original locations and check SHA-256.

Usage:  python -I fetch_data.py [--offline]

Files are written to data/ next to this script.  A file that is already present
is not downloaded again, but its SHA-256 is always checked.  With --offline no
network access is attempted.  Exit status 0 only if both files match.
"""
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv):
    offline = "--offline" in argv
    sources = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
    ok = True
    for name, info in sources.items():
        target = DATA / name
        if not target.exists():
            if offline:
                print(f"MISSING  {name} (offline mode)")
                ok = False
                continue
            print(f"download {info['url']}")
            request = urllib.request.Request(info["url"], headers={"User-Agent": "python-urllib"})
            with urllib.request.urlopen(request, timeout=60) as response:
                payload = response.read()
            if hashlib.sha256(payload).hexdigest() != info["sha256"]:
                print(f"MISMATCH {name}: downloaded bytes do not have the pinned SHA-256; not saved")
                ok = False
                continue
            target.write_bytes(payload)
        digest = sha256(target)
        if digest == info["sha256"]:
            print(f"OK       {name}  sha256={digest}")
        else:
            print(f"MISMATCH {name}: sha256={digest}, expected {info['sha256']}")
            ok = False
    print("DATA OK" if ok else "DATA NOT OK")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
