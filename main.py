"""One-line Yelp review from a game character about its player."""

import os

# Draft: a romanceable companion reviews the player who save-scummed her.
REVIEW = (
    "Two stars: he reloaded our first conversation 47 times until I "
    "flirted back, then told his friends we had instant chemistry. "
    "Would not be romanced again."
)

BANNED = ("respawn", "afk", "hoard", "cutscene", "rage quit", "loot")


def check(line):
    assert 1 <= len(line) <= 199, len(line)
    assert line.startswith("Two stars:"), "star rating must open the review"
    assert "reloaded" in line and "47 times" in line
    lowered = line.lower()
    for word in BANNED:
        assert word not in lowered, word
    assert "\n" not in line


def main():
    check(REVIEW)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(REVIEW)
    else:
        print(REVIEW)


if __name__ == "__main__":
    main()
