"""news-25-b118-numbers entry runner (stdlib only).

Copies the pre-rendered entry.png into the grader output directory.
No third-party imports: the grader image is stdlib-only, so this file
imports os and shutil and nothing else.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"copied entry.png ({os.path.getsize(dst)} bytes) -> {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
