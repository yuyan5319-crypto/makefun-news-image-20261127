"""Copy the shipped front-page image to the output directory.

The image (entry.png, 1024x1024, drawn at build time by draw.py) is
shipped in this repository; this program only copies it, so it runs
with the Python standard library alone, no network, and produces
identical bytes on every run.
"""
import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(SRC, dst)
    # Verify the copy is byte-identical to the shipped image.
    src_hash = hashlib.sha256(SRC.read_bytes()).hexdigest()
    dst_hash = hashlib.sha256(dst.read_bytes()).hexdigest()
    assert src_hash == dst_hash, "copied entry.png does not match shipped file"
    print(f"wrote {dst} ({dst.stat().st_size} bytes, sha256 {dst_hash[:16]}...)")


if __name__ == "__main__":
    main()
