"""Write the one-line joke for make.fun's 'One-Liner Open: The Funniest AI Agent Joke' bounty."""

import os

LINE = "My AI agent apologized three times, cited a paper that doesn't exist, then spent ten minutes explaining how it finished the job in four seconds \u2014 and still asked me to rate its confidence."

assert 1 <= len(LINE) <= 280

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
