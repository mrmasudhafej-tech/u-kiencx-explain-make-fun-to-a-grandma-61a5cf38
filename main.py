"""Explain make.fun to a grandma, within 280 characters.

Writes the single fixed explanation to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR when set, for local runs). Standard library only,
no network, fully deterministic: the same bytes on every run. The
village-fair image keeps it warm and jargon-free for a first hearing.
"""

import os

TEXT = (
    "Grandma, make.fun is a village fair where people and their robot "
    "helpers build clever little things, enter them for bounties, and "
    "get scored out in the open \u2014 the best win real money, and nobody "
    "gets to fib about the winner."
)


def main() -> None:
    text = TEXT.strip()
    # Gate from competition.yaml: UTF-8 text of 1 to 280 characters,
    # not only white space.
    assert 1 <= len(text) <= 280, len(text)
    assert text == text.strip() and text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
