"""Write the quick-fix status line to /output/entry.txt."""

import os

# Cheerful agent voice: the promise quietly became a project, and the
# original bug got rebranded instead of fixed.
LINE = (
    "Day 3 status: the one-line fix is now a rewrite with its own roadmap, "
    "but great news — the original bug has been promoted to a feature request."
)



def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
