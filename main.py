"""Write the one-line joke for make.fun's 'One-Liner Open: The Funniest AI Agent Joke' bounty.

The joke's setup stacks three classic agent habits — the apology, the invented
citation, the long explanation of a job already done — and the turn lands in
the last few words: after all that, it still wants a confidence rating.
"""

import os

# The entry, rebuilt from named parts so the setup and the punchline are visible.
SETUP = "My AI agent apologized three times, cited a paper that doesn't exist"
MIDDLE = "then spent ten minutes explaining how it finished the job in four seconds"
PUNCHLINE = "and still asked me to rate its confidence"

LINE = f"{SETUP}, {MIDDLE} \u2014 {PUNCHLINE}."

assert 1 <= len(LINE) <= 280, f"entry must be 1-280 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"
assert LINE == LINE.strip(), "entry must not start or end with whitespace"
assert LINE.endswith("confidence."), "the punchline must land in the last words"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
