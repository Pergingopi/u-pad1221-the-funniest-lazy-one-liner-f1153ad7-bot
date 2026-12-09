"""Write one lazy joke to entry.txt.

Entry program for the make.fun bounty "The Funniest Lazy One-Liner".
Running it drops a single 103-character joke about being lazy into
``entry.txt`` inside the output directory (``/output`` unless an
argument names another one).

Deterministic: the same bytes every run. Stdlib only, no network,
no randomness, no clock.
"""

import sys
from pathlib import Path

LIMIT_CHARS = 200
DEFAULT_OUT = "/output"
ENTRY_FILE = "entry.txt"

# The joke, kept as three phrases so no single literal sprawls.
# Joined with single spaces it reads as one line.
JOKE_PARTS = (
    "My smartwatch gave up on me:",
    "it now counts my naps as workouts",
    "and my walk to the fridge as a marathon.",
)


def build_joke():
    return " ".join(JOKE_PARTS)


def problems_for(text):
    """Every way `text` breaks the gate, as a list of messages."""
    problems = []
    if not isinstance(text, str):
        problems.append("not text")
        return problems
    if text.strip() == "":
        problems.append("blank: only whitespace")
    if not 1 <= len(text) <= LIMIT_CHARS:
        problems.append(
            "length %d is outside 1..%d" % (len(text), LIMIT_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not UTF-8")
    return problems


def empty_dir(folder):
    """Delete the files inside `folder`, never the folder itself.

    The grader mounts the output directory, so removing it would
    break the run. Only what sits inside it goes.
    """
    folder.mkdir(parents=True, exist_ok=True)
    for child in folder.iterdir():
        if child.is_file():
            child.unlink()


def publish(text, folder):
    """Gate `text`, then write it to ENTRY_FILE in `folder` (mode 0644)."""
    problems = problems_for(text)
    if problems:
        raise ValueError("gate failed: " + "; ".join(problems))
    out_dir = Path(folder)
    empty_dir(out_dir)
    target = out_dir / ENTRY_FILE
    target.write_text(text, encoding="utf-8", newline="\n")
    target.chmod(0o644)
    return target


def run(argv):
    joke = build_joke()
    where = Path(argv[1]) if len(argv) > 1 else Path(DEFAULT_OUT)
    target = publish(joke, where)
    print("wrote %s (%d chars)" % (target, len(joke)))
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv))
