"""One Line, One Excuse — make.fun bounty u-gendhis-one-line-one-excuse-cf344000.

Writes a single funny, believable sentence excusing why a game studio
delayed its biggest game yet again, to /output/entry.txt.

Judge criteria (most important first): the line must be one funny
sentence giving an excuse for the delay; the joke should land with an
unexpected, specific reason pushed one absurd step further; it must feel
fresh, avoiding stock reasons about polish, bugs or a difficult year;
it should read as one clean sentence a person would repeat to a friend;
and it should sound like a real studio statement quietly falling apart.
"""

import os

LINE = (
    "Our lawyers won't let us ship until we prove the horse we "
    "motion-captured actually consented, and the horse's agent isn't "
    "returning our calls."
)


def main():
    # Gate: the entry must be a single line of at most 200 characters.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
