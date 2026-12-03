import os
from pathlib import Path

# One word, chosen to stand alone: a longing for a home that cannot
# be returned to, or that never was. Written with no trailing newline
# so the entry is exactly the word and nothing else.
WORD = "hiraeth"
assert WORD and " " not in WORD and WORD == WORD.strip()


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
