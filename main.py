#!/usr/bin/env python3
"""Editor's pass: one line, two leaveners working different shifts.

Reading the draft as an editor, the line earns its 200 characters
because nothing in it is decoration. Every clause either sets a
ratio, schedules a reaction, or tells the cook when to act. My
revision therefore keeps the wording untouched and only rebuilds
the program around it, so the reasoning below is easier to audit
against the line itself.

The scheduling is the recipe. Baking powder is patient: it can sit
through the ten-minute rest while the flour hydrates, and that rest
is also what keeps a thick batter from tearing or spreading thin.
Soda plus lemon is the opposite kind of leavener — it starts
fizzing on contact and spends itself quickly — so the line holds
it back until the pan is already hot. Mixed in at the last second,
the gas is made where it is needed, inside a batter that is about
to set, instead of sighing away in the bowl.

The flip cue is the other load-bearing clause. Bubbles merely
appearing proves nothing; early bubbles heal over. A bubble whose
hole stays open means the underside has set and the middle has
stopped being liquid, and the parenthetical fallback — fifteen
more seconds if the holes still close — turns a vague instruction
into one that adapts to whatever stove the reader owns. The 90
seconds a side is only a sanity check on that cue, never a rival.
"""

import os
import sys

# The line is stored as three segments — ingredients, timing,
# cooking — and joined without separators. Splitting it this way
# makes each editorial decision visible: what goes in, when the
# second leavener fires, and how the pancake is judged in the pan.
# Joined, the segments reproduce the entry exactly, degree sign
# and all: 200 characters, 201 bytes in UTF-8.
SEGMENTS = (
    "120g flour, 180ml buttermilk, 1 egg, 15g butter, "
    "1 tsp baking powder; ",
    "rest 10m, add 1/2 tsp soda+1 tsp lemon last-second, ",
    "fry 60ml at 190°C, flip when bubbles stay (closing? +15s), "
    "90s/side, 2cm tall.",
)

# Why these amounts survive editing:
#
# The batter is deliberately thick. 120g flour against 180ml
# buttermilk mounds rather than pours, and a mound stacks upward
# where a thin batter only spreads and fries flat. At 60ml a
# pancake the batch makes about five, each near 9-10cm across,
# which is what makes the promised 2cm height plausible rather
# than aspirational.
#
# One egg binds without turning the crumb custardy; a second egg
# pushes the flavour toward sweet omelette and toughens as the
# pancakes sit. 15g of butter, roughly a tablespoon melted, buys
# flavour and faintly crisp edges without frying the rim in its
# own fat. Buttermilk is not a luxury substitution: its acidity
# tenderises through the rest, and the lemon at the end then has
# two jobs — waking the soda instantly, and leaving a brightness
# that survives the pan.
#
# The leavener split is measured, not generous. A teaspoon of
# baking powder gives the slow, reliable lift; half a teaspoon of
# soda gives the last-second push. More soda than that is tasted,
# not seen: soapy, yellowed, over-browned. The teaspoon of lemon
# is matched to the soda, not there to make lemon pancakes.
#
# 190°C sets the bottom fast enough to drive the fizz upward
# before it escapes sideways, yet stays cool enough that ninety
# seconds a side reads as gold rather than scorch. No thermometer?
# Water flicked into the dry pan should skitter on its own steam;
# butter should foam and smell nutty without browning on contact.
#
# What the line leaves out, and why an editor lets it: whipped egg
# whites would add a bowl and a fragile foam for height the soda
# trick mostly delivers with one stir. Sugar is unnecessary for
# browning at this heat, and unsweetened pancakes take syrup, jam,
# or bacon equally well. Vanilla, cinnamon, and blueberries are
# flavour, not structure. Salt is the honest omission — a pinch
# would help, and cooks should add one — but it lost its characters
# to the flip cue, which prevents a ruined pancake where missing
# salt only makes a plainer one.
#
# Two handling notes the line has no room for. Stir the first
# batter only until the flour disappears, lumps and all; working
# it smooth develops gluten and the crumb turns chewy. Fold the
# soda and lemon in with three or four turns from the bottom of
# the bowl, where the lemon pools, because every extra stir knocks
# out gas the timing was designed to keep — and never press the
# pancake flat after flipping, which squeezes out the lift and
# leaves the centre gummy.
#
# Weak spots, stated plainly: buttermilk thickness varies by
# brand, so the first pancake partly tests the carton; 190°C
# assumes the cook can judge or measure pan heat; and the 2cm
# figure is the centre of a good pancake, not a promise for the
# last one from batter that waited. Once the soda goes in, cook
# promptly — that fizz will not wait, and neither should you.

LIMIT = 200


def assemble() -> str:
    """Join the segments into the single entry line."""
    return "".join(SEGMENTS)


def guard(line: str) -> str:
    """Refuse anything that is not one line within the limit."""
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars; limit is {LIMIT}")
    return line


def deliver(line: str) -> str:
    """Write the line, and only the line, to entry.txt.

    The destination directory comes from MAKEFUN_OUTPUT_DIR and
    defaults to /output. No title, no trailing newline: the file
    is the recipe and nothing else.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    return path


def main() -> int:
    deliver(guard(assemble()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
