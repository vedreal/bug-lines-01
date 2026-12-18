"""Entry for make.fun bounty: Self-Incriminating Bug Lines.

Writes one funny subject line for a bug report the reporter caused
to /output/entry.txt (UTF-8, 1-200 characters). The reporter deleted
his own anniversary reminder so his wife would not see he needed one,
then filed the calendar's silence as a bug.
"""

import os

LINE = (
    "Bug: my calendar forgot our anniversary after I deleted the "
    "reminder so my wife wouldn't see I needed one"
)


def main() -> None:
    # Gate self-check: UTF-8 text, 1-200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    LINE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
