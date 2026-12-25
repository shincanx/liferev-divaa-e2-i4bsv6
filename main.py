#!/usr/bin/env python3
"""Excellent Indoor Lighting -- a one-line review of my own 2026.

Craft notes for this second entry, written before the final edit:
The setup promises competence: a man who automated everything.
Automation sounds like progress, delegation, a life upgraded.
Then the exception clause quietly removes the one human part.
Going outside is not a task he failed; it is the part left manual,
and apparently the manual part never got scheduled at all.
That contrast is the engine: total systems, zero sunlight.
The review format matters because a critic would be kinder
to a flawed film than to a flawed year, and kinder still
if the lighting department did its job beautifully.
Four stars is the generous-but-not-deluded rating:
not five, because the protagonist never left the set,
not three, because the set itself was genuinely comfortable.
Indoor lighting becomes the consolation prize he can praise
without lying about the plot, which mostly happened seated.
I kept the year named up front so the review anchors in 2026,
kept the pronoun third-person so it reads like a critic
pretending distance from a life he obviously lived himself,
and kept the sentence to one breath with a comma hinge
where the verdict turns from confession to compliment.
No second joke competes after the lighting line lands.
The word excellent does the deadpan lifting at the end,
because praising bulbs after admitting a year indoors
is funnier than complaining about either one directly.
Revision pass: I replaced the softer draft phrasing
"nearly everything except going outside" because nearly
let him off the hook and going outside sounded like an errand.
The final wording, "everything except the part where he
goes outside", makes the omission structural, almost
like a missing scene the automation script never called.
That small bureaucratic framing, the part where, is
the self-roast: even his absence from the outdoors
gets described like a step in a workflow diagram.
It also lengthens the setup just enough that the
four-stars verdict arrives as a proper critic's turn,
not a tag stapled on for decoration or symmetry.
Final line locked at one sentence, one comma hinge,
one rating, and one absurdly sincere compliment.
"""

import os

# Final locked wording after the revision described above.
TEXT = (
    "In 2026 he automated everything except the part where he goes outside, "
    "then gave the year four stars for its excellent indoor lighting."
)


def main() -> None:
    """Write the single review line where the grader expects it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
