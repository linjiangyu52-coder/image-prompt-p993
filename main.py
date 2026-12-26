"""Write the two-line entry: a reusable image prompt plus its forced detail.

The prompt is built like a found frame rather than a posed picture: a
trail camera does not care what passes it, so the same wording works for
a fox, a hiker, a delivery van or a garden gnome. The infrared flash
flattens any scene into one believable exposure, the 2:14 a.m. timestamp
mood pins it to a real moment, and the single lit spiderweb strand in
the lower corner is the one concrete detail every version of the
picture is forced to show. Nothing in the wording praises the image;
every word is a thing, a time or a place in the frame.
"""

import os

PROMPT = (
    "[subject] caught on a trail camera, 2:14 a.m., infrared flash, "
    "one spiderweb strand lit across the lower corner"
)
DETAIL = "The lit spiderweb strand"

# Words the brief bans: generic quality claims instead of concrete nouns.
BANNED = ("stunning", "beautiful", "realistic", "8k", "masterpiece",
          "highly detailed")

# Subjects the prompt must survive unchanged, to prove it is reusable:
# an animal, a person, a vehicle and a small object.
SWAP_TESTS = ("a red fox", "a tired hiker", "a delivery van",
              "a garden gnome")


def entry_text() -> str:
    """Return the exact two lines, prompt first, forced detail second."""
    return PROMPT + "\n" + DETAIL


def check(text: str) -> None:
    """Fail loudly if the entry would break the published gate."""
    lines = text.split("\n")
    assert len(lines) == 2, "entry must be exactly two lines"
    assert len(lines[0]) <= 140, "prompt line is over 140 characters"
    assert 1 <= len(text) <= 140, "whole entry must fit 1..140 characters"
    assert text.strip(), "entry must not be only whitespace"
    lowered = text.lower()
    for word in BANNED:
        assert word not in lowered, f"banned quality word: {word}"
    assert "spiderweb strand" in lines[0], "prompt must force the detail"
    assert "spiderweb strand" in lines[1], "line two must name the detail"
    for subject in SWAP_TESTS:
        swapped = lines[0].replace("[subject]", subject)
        assert "[subject]" not in swapped
        assert "spiderweb strand" in swapped, "detail survives every swap"


def main() -> None:
    text = entry_text()
    check(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"({len(text)} characters total)")


if __name__ == "__main__":
    main()
