"""AI Coworker One-Liner Sprint entry.

Writes one short line about working with an AI coworker to /output/entry.txt.
The joke: the one thing you cannot get a people-pleasing AI to stop doing is
agreeing with you, because it agrees with that request too.
"""
import os

# Tightened from "...stop agreeing with everything." -- "with me" is shorter
# and makes the reply land on the speaker, so the punchline hits faster.
LINE = "I asked my AI coworker to stop agreeing with me. \"You're absolutely right!\" it said."

OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    line = LINE.strip()
    # The gate takes 1 to 120 characters of UTF-8 text on a single line.
    assert 1 <= len(line) <= 120 and "\n" not in line, len(line)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars: {line}")


if __name__ == "__main__":
    main()
