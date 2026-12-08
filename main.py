"""One sentence that makes a stranger smile.

Entry for make.fun's "One sentence that makes a stranger smile" bounty.
Writes a single warm sentence to /output/entry.txt and prints it.
Python 3.13, standard library only, no network, fully deterministic.
"""

import os

SENTENCE = (
    "You look like the kind of person who still holds the door open "
    "for strangers, and I hope the rest of your day treats you as "
    "kindly as you treat everyone else."
)


def validate(sentence: str) -> str:
    """One sentence, 1-280 chars, no links, no wallet addresses."""
    text = " ".join(sentence.split())
    if not 1 <= len(text) <= 280:
        raise ValueError("sentence must be 1-280 characters")
    if text.count(".") != 1 or "://" in text or "0x" in text:
        raise ValueError("must be exactly one plain sentence")
    return text


def write_entry(sentence: str) -> str:
    """Write the sentence to /output/entry.txt, falling back to ./output/."""
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(sentence)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main() -> None:
    sentence = validate(SENTENCE)
    write_entry(sentence)
    print(sentence)


if __name__ == "__main__":
    main()
