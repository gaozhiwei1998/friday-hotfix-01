"""Entry for make.fun competition u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.

Writes one text to /output/entry.txt (gate: 100 chars).
"""
import os

LINE = 'fix: checkout crash on Friday deploy; root cause was a Friday deploy, the fix is a Friday deploy'


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
