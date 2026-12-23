#!/usr/bin/env python3
"""
Retired Undefeated -- a one-line New Year resolution autopsy.

The joke is built on a very specific piece of human bookkeeping.
Flossing is the classic resolution nobody witnesses. There is no
audience, no scoreboard, no before-and-after photo, just a small
plastic container in the bathroom cabinet judging you quietly
every time you reach for the toothpaste instead.

Most resolutions fail loudly: the gym membership lapses, the
planner gathers dust, the budget spreadsheet gets one heroic
tab and then silence. Flossing fails in private, which makes it
the perfect stage for a private reinterpretation of the rules.

The line opens with the resolution stated plainly -- floss
daily -- because the setup has to sound sincere for exactly
half a second. Sincerity is the runway. Without it, the twist
has nothing to take off from, and the reader needs to believe
this person briefly meant it on December 31st.

Then comes the date: January 2nd. Not January 1st, because
January 1st still has hangover immunity and nobody counts it.
January 2nd is the first real day, the day the resolution was
supposed to become a habit, and it is precisely there that
our hero chooses accounting over effort.

Flossing twice to cover the year is the heart of the gag.
It treats a daily habit like a bulk purchase, as if dental
hygiene were a subscription you could prepay. Two sessions,
front-loaded, and the remaining 363 days are declared handled.
The math is confident, total, and completely indefensible,
which is exactly the energy of every broken resolution ever.

The phrase "cover the year" does quiet heavy lifting. It
borrows the language of insurance and warranties, as though
the gums had been issued a policy. Nobody who says "cover"
about floss is planning to floss again. The word itself is
the white flag, dressed up as a receipt.

And then the landing: retired undefeated. Not "gave up", not
"failed", but retired -- a word athletes use when they leave
at the top, on their own terms, with the record intact. The
speaker has played exactly one match, against a piece of
string, and walks away with a perfect season.

That final reframing is the relatable part. Everyone has
renamed a surrender into a strategy at least once. The line
just says the quiet part with a straight face and a trophy.

Structurally the sentence is one breath: resolution, date,
double session, retirement. No wasted clause, no explanation
after the punchline, because explaining "undefeated" would
deflate it. The reader fills in the imaginary press conference.

For the program itself there is deliberately almost nothing:
one exact line, written once, to the output directory the
harness provides. The comedy lives in the sentence, not in
machinery around it, so the code stays as small as the effort
the speaker put into flossing after January 2nd.

Revision note, added after the first local run verified the
output byte for byte: the twice-in-one-day detail survived
every alternative considered, because flossing three times
would sound like effort and once would sound like honesty.
Twice is the exact dosage of self-deception -- enough to
claim a streak, few enough to retire before lunch. The
dentist, notably, was not consulted and remains undefeated
in a completely different sense of the word.
"""

import os

TEXT = (
    "I resolved to floss daily, so on January 2nd I flossed twice "
    "to cover the year and retired undefeated."
)


def main():
    # Write the single funny line exactly as authored, plus newline.
    # The harness output directory is read inline at the point of use
    # so the destination is unambiguous; locally we fall back to cwd.
    try:
        out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    except KeyError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
