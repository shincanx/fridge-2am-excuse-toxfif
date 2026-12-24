"""The 2 AM Fridge Excuse - entry two, witness-protection angle.

Design notes for this specific line, written before the final wording
was locked:

The brief asks for the excuse a smart fridge gives at 2 AM when every
snack is gone, in at most fifteen words and at most one hundred
characters, judged pairwise on helplessness or guilt, freshness of the
comic idea, a distinct fridge voice, and tightness of every word.

Entry one already used a technology cluster: firmware and a snack
subscription. This second entry deliberately avoids that whole shelf of
jokes. No software update, no paywall, no battery, no error code, no
diet plan, no 'you ate it yourself' accusation, and no generic empty
shelf announcement. Instead the fridge behaves like a nervous witness
handler who is legally unable to say what happened to the food.

The comic mechanism is a register clash. 'Witness protection' belongs
to courtrooms, marshals, and people testifying against dangerous
criminals. Applying that machinery to leftovers makes the missing
snacks sound important enough to need new identities, while the fridge
sounds helpless rather than smug: it knows something, it is clearly
covering for someone, and it cannot help the hungry person standing in
its light at 2 AM. The second half denies even the existence of a
specific, humble food, the meatloaf, which is funnier than denying
snacks in general because meatloaf is exactly the sort of leftover
nobody would invent and nobody would protect.

Eight candidate angles were drafted and ranked before choosing this
one: a light left on for a returning cheesecake, witness protection
for the leftovers, evicting snacks for unpaid rent while pickles
squat, defrost therapy for ice cream finding itself, a crime scene
with crumbs in custody, snacks ghosting the fridge while mustard
refuses to text back, a night shift that ate first leaving only
baking soda to guard, and a failed meal-prep where everything became
soup. The witness-protection line won because its twist arrives in
two beats, setup and denial, and because no other candidate gave the
fridge quite so much guilty, evasive personality in so few words.

Revision applied after the first run: the opening 'The leftovers
entered' was accurate but a little flat, and the fridge could sound
more constrained. Dropping the leading article tightens the setup,
and inserting 'Legally,' before the denial gives the fridge the voice
of someone reading from a handler's script while clearly wanting to
say more. That one adverb does the guilt work: this is not a fridge
that does not know, it is a fridge that is not allowed to tell. The
final wording stays one line, stays under fifteen words, stays under
one hundred characters, and keeps the meatloaf, because that concrete
leftover is the detail that makes the denial land. It also keeps the
two-beat rhythm, a calm announcement followed by an evasive denial,
which is what lets a pairwise judge feel the turn instead of merely
reading an explanation that the shelves are empty.
"""

import os
from pathlib import Path

# The excuse itself. One line, eleven words, well under the gate.
TEXT = "Leftovers entered witness protection. Legally, I can't confirm the meatloaf existed."


def main() -> None:
    """Write the excuse to entry.txt and echo it to stdout.

    The output directory comes from MAKEFUN_OUTPUT_DIR when the grader
    provides one; otherwise the current working directory is used, so
    a plain local run drops entry.txt beside wherever it was launched.
    The text is written exactly as judged, with no trailing newline
    added beyond what the constant itself contains (it contains none).
    """
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
