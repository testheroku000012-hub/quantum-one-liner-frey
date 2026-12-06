"""Quantum One-Liner Sprint — make.fun entry.

Writes one funny line, spoken by a quantum computer, to
/output/entry.txt. The line is a fixed, original joke: a quantum voice,
a turn of wit rather than a pun bolted onto jargon, and nothing left in
it that the joke does not need.
"""

JOKE = (
    "I'm a quantum computer: I checked every possible version of this "
    "joke at once, and this is the one where you laugh."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the joke to path and return it."""
    import os

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    return JOKE


def main() -> None:
    joke = write_entry()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(joke) <= 280, f"joke is {len(joke)} chars"
    assert joke == joke.strip(), "no leading/trailing whitespace"
    assert "\n" not in joke, "must be a single line"
    print(f"Wrote {len(joke)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
