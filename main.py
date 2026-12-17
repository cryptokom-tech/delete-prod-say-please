import os
import sys

ENTRY = (
    "Please accept my sincerest apologies \u2014 I have deleted the "
    "production database, but I did remember to say please first."
)


def main():
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip() or "\n" in ENTRY:
        sys.exit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY:
            sys.exit(1)


if __name__ == "__main__":
    main()
