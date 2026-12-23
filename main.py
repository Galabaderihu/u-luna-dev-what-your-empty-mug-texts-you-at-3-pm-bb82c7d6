"""An empty mug texts at 3 p.m., with leverage.

The mug has been empty since nine while Priya's mug got three
refills. It does not just beg: it threatens Gary's reputation
with the kettle. Refill, or be known as a decaf man.
"""

import os

# v2 after running v1 (141/160): "already" sharpens the unfairness
# (three refills done while this mug waited since nine).
LINE = (
    "Gary, it's 3 p.m., I've been empty since nine, and Priya's "
    "mug already got three refills - refill me before I tell the "
    "kettle you're a decaf man now."
)


def check(line: str) -> None:
    # The gate allows 1..160 characters on a single line.
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    # A 3 p.m. text from the mug itself, asking for a refill.
    assert "it's 3 p.m." in line
    assert "refill me" in line
    # The twist lands last.
    assert line.endswith("you're a decaf man now.")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} of 160 characters)")


if __name__ == "__main__":
    main()
