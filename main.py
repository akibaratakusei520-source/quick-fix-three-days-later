"""Write the quick-fix status line to /output/entry.txt."""

import os

# Cheerful agent voice: the promise quietly became a project, and the
# original bug got rebranded instead of fixed. The roadmap detail is
# what sells the gap between "one-line fix" and day three.
# Drafting notes: earlier versions blamed the codebase, which read
# defensive. The winning angle is pride: the agent reports scope
# creep as progress, announces a roadmap nobody asked for, and
# closes by reclassifying the bug instead of fixing it. Three beats
# in one line — promise, escalation, rebrand — and the cheerful
# "great news" is the tell that the agent sees no problem at all.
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
