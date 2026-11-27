"""Copy the pre-rendered newspaper image to the output directory.

Stdlib only. No network. Deterministic: the same bytes every run.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Verify the copy is byte-identical to the source.
    with open(src, "rb") as f:
        want = f.read()
    with open(dst, "rb") as f:
        got = f.read()
    if want != got:
        print("copy mismatch", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({len(got)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
