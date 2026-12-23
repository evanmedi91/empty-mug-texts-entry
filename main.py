"""Holding Nothing but Optimism -- writes the entry text to /output/entry.txt."""
import os

TEXT = '3 PM. Still empty. The coffee machine is right there and I have been holding nothing but your optimism since nine.'
LIMIT = 160


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= LIMIT and TEXT.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
