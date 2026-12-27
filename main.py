"""
Begadang at the pos ronda: a one-line entry about the song that has
stayed on repeat the longest in my life, built for a make.fun bounty
asking for a title plus the exact moment that makes me hit replay.

Why this song and not a grander one: dangdut at 2 a.m. is not taste,
it is infrastructure. The night watch runs on thermos coffee, a deck
of cards, and a chorus everybody at the post already knows by heart.
Pak RT tapping the table on the beat before dealing is the detail
that makes the loop real: the song is not background, it is the
signal that the shift has settled into its rhythm.

Craft notes: one line only, under two hundred characters, no long
lyric quote, just the title, the hour, the place, and one gesture.
The entry text lives in a single constant so the output is exact:
one line plus a trailing newline, written to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR, falling back to the current
directory when that variable is not set by the grader.
"""

import os

ENTRY = (
    'Rhoma Irama, "Begadang" — since 2020 I rewind the intro every '
    "night-watch shift: 2 a.m., thermos coffee at the pos ronda, "
    "Pak RT tapping the table on the beat before dealing cards."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
