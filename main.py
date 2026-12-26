"""Santa's Backup Reindeer: The One-Line Naming Contest.

One line, at most 160 characters, written to entry.txt.
The name is the joke, and it lands in one breath.
"""
import os

# Greg from HR beat a stock pun name; the Rudolph workplace
# complaint gives the second half its closer, and heated
# hooves keep him a reindeer, not just an office joke.
# The name comes first so the line names him immediately.
TEXT = (
    "Greg from HR: refuses to fly without union overtime, "
    "heated hooves, and a written apology from Rudolph for "
    "\"creating a hostile airspace.\""
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
