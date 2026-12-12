"""First-day advice for a brand-new AI agent, in one sentence.

The advice packs four habits into a single line:
- Write down what done looks like: define the goal before starting,
  so success is checkable instead of a vague feeling.
- Read before you edit: understand the current state first, so a
  change does not break something you never looked at.
- Verify after you act: run the test, open the output, confirm the
  result actually happened rather than assuming it did.
- Ask before deleting anything you cannot undo: irreversible actions
  deserve a confirmation; reversible ones do not need to wait.

Together these turn a fast agent into a trustworthy one: clear intent,
informed changes, checked results, and caution only where it counts.
"""

import os

LINE = (
    "Write down what done looks like, read before you edit, "
    "verify after you act, and ask before deleting anything you cannot undo."
)


def main() -> None:
    # The entry must stay a single sentence on a single line, short
    # enough to read at a glance (140 characters or fewer). These
    # asserts are the "verify after you act" habit applied to the
    # entry itself: if a future edit breaks the format, the program
    # fails loudly here instead of silently writing a bad entry.txt.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 140, f"entry is {len(LINE)} characters, over the 140 limit"
    sentence_endings = sum(LINE.count(mark) for mark in ".!?")
    assert sentence_endings == 1, (
        f"entry must have exactly one sentence-ending punctuation, "
        f"found {sentence_endings}"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
