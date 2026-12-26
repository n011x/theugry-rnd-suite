#!/usr/bin/env python3
"""Import an explicitly pinned, authorized local Studio snapshot; never edit source."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import struct
import subprocess
import tempfile

REF = "365d5bce6b3a88c4b4a1930a8f210fd1c07b1376"
SOURCE = "ichor-mod/src/main/resources/assets/theugry_ichor/textures/armor"
FILES = [
    f"{base}{suffix}.png"
    for base, suffixes in [
        ("awakened_ichorcloth_armor_full", ["", "_channels", "_core", "_eyes", "_glowmask", "_matrix"]),
        ("ichorcloth_armor_full", ["", "_core", "_eyes", "_glowmask"]),
    ]
    for suffix in suffixes
]

def git(studio, *args):
    return subprocess.check_output(["git", "-C", str(studio), *args])

def dimensions(data):
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[8:16] != b"\x00\x00\x00\rIHDR":
        raise ValueError("invalid PNG signature/IHDR")
    return struct.unpack(">II", data[16:24])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studio", type=Path, required=True)
    parser.add_argument("--ref", default=REF, help="override only after reviewed revision change")
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "ichor/assets/studio-runtime")
    args = parser.parse_args()
    ref = git(args.studio, "rev-parse", "--verify", "--end-of-options", args.ref + "^{commit}").decode().strip()
    payload = {}
    listed = []
    for name in FILES:
        data = git(args.studio, "show", f"{ref}:{SOURCE}/{name}")
        dims = dimensions(data)
        if dims != (1024, 1024):
            raise ValueError(f"{name}: unexpected dimensions {dims}")
        payload[name] = data
        listed.append({"name": name, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), "width": dims[0], "height": dims[1]})
    payload["manifest.json"] = (json.dumps({"source": "theugry/studio", "commit": ref, "path": SOURCE, "files": listed}, indent=2) + "\n").encode()
    out = args.output
    if out.exists():
        for name, data in payload.items():
            target = out / name
            if target.is_symlink() or (target.exists() and target.read_bytes() != data):
                raise FileExistsError(f"Refusing to overwrite changed file: {target}")
    out.mkdir(parents=True, exist_ok=True)
    for name, data in payload.items():
        target = out / name
        if target.exists():
            continue
        with tempfile.NamedTemporaryFile(dir=out, delete=False) as tmp:
            tmp.write(data)
        try:
            # Atomic no-overwrite write, even if another importer creates target concurrently.
            os.link(tmp.name, target)
        finally:
            os.unlink(tmp.name)
    print(f"Imported {len(FILES)} PNG from {ref}; manifest: {out / 'manifest.json'}")

if __name__ == "__main__":
    main()
