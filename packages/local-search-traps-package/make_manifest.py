#!/usr/bin/env python3
"""Write manifest.json: SHA-256 of every file in the package except itself."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = {}
    for root, _, files in os.walk(HERE):
        if "__pycache__" in root:
            continue
        for name in files:
            rel = os.path.relpath(os.path.join(root, name), HERE).replace(os.sep, "/")
            if rel == "manifest.json":
                continue
            with open(os.path.join(HERE, rel), "rb") as f:
                out[rel] = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "manifest.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"algorithm": "SHA-256", "sha256": dict(sorted(out.items()))}, f, indent=2)
        f.write("\n")
    print(f"manifest.json written ({len(out)} files)")


if __name__ == "__main__":
    main()
