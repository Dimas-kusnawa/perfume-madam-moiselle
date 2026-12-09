"""Madam Moiselle perfume DIY recipe entry.

Writes one short 'inspired by' recipe (279 chars) to entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""
import os

LINE = (
    "30ml perfumer's alcohol: top 3 drops orange, 2 mandarin, 2 bergamot, "
    "2 orange blossom; heart 3 Turkish rose, 2 jasmine, 2 ylang ylang, "
    "1 mimosa; base 2 patchouli, 2 vanilla, 1 vetiver, 1 tonka, "
    "1 opoponax, 1 white musk. Rest 4 weeks, shake daily. "
    "Patch-test; never use oils neat."
)


def main():
    assert 1 <= len(LINE) <= 280, "entry must fit the 1-280 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
