#!/usr/bin/env python3
"""Entry program for "The Worst Pizza Topping"
(u-motasimfuad-the-worst-pizza-topping-062c6893).

One funny line, at most 200 characters, written to
/output/entry.txt: a pitch for a genuinely terrible pizza
topping. The judge's brief, published in full in the
kit's RULES, weighs, in order:

1. It pitches a terrible pizza topping: it names a pizza
   and a topping and makes that topping sound awful.
2. It is funny: a real joke with a surprising turn, not
   just a gross-out or a pun that fizzles.
3. It is a single line that reads as a pitch.
4. It is vivid and specific: a concrete image or detail.
5. It sounds like something a person would actually say
   to sell the idea, clean wording, no filler.

Final version: the silica gel line, chosen from fourteen
candidates written in this session and put through a
strict external review against the five criteria above.
The review scored it first and it won its top-five
tournament 4-0, kept exactly as written: every revision
the reviewer considered weakened it overall. The loose
change line was the runner-up (3-1, the strongest
concrete image and the least crowded premise), but its
closing tooth was judged a partly arbitrary escalation;
the floss line's removal-as-mercy payoff and the mystery
Tupperware line's tasting-menu turn were both cleaner
than most of the field yet more expected, and the
battery line was killed by its own premise — delivery
boxes already carry hot-food warnings, so its "first
time ever" claim collapses on contact with reality.

Why it works on the brief: the topping is an opened
silica gel packet, a real object with a real printed
warning, so criterion 1 is met by the object itself
rather than by an insult added to it. The joke then
reassigns that warning a second job — "do not eat" stops
being a safety label and becomes a review, and not just
any review: the only honest one this pizza will ever
get, which quietly convicts every other voice that has
ever praised it. The turn follows directly from the
topping's own label, needs no setup, is vivid because
the packet and its wording are concrete, and reads in
one breath as something a person would actually say
while sliding the box across a counter.

Python 3.13, standard library only, no network. Writes
the fixed text to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt locally, with a plain
direct write (no temporary files).
"""

TEXT = """\
Pizza, but the topping is an opened silica gel packet: 'do not eat,' it said — the only honest review this pizza will ever get.
"""

import os
from pathlib import Path


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
