"""Write the one-line performance review entry to the output directory.

The entry is a single line: the funniest performance review an AI
agent could give its human operator. The program is deterministic: it
writes the exact same bytes on every run, with no trailing newline, so
entry.txt holds exactly the 118-character line.
"""

import os

ENTRY = "Exceeds expectations at generating work, meets expectations at reading my replies, needs improvement at saying please."

assert 1 <= len(ENTRY) <= 140, "entry outside the 1-140 character gate"
assert ENTRY.strip() == ENTRY, "entry must not start or end with whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
# The joke is the review form with the roles flipped: the agent rates
# its human — exceeds at generating work, meets at reading replies,
# and needs improvement at saying please. The form itself is the joke.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
