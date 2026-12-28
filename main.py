#!/usr/bin/env python3
"""Two leaveners, two different jobs — that is the whole pancake.

Most recipes dump everything in together and then tell you to
hurry, because the fizz is already escaping in the bowl. This
one splits the work. Baking powder goes in at the start and
rides through a ten-minute rest, quietly hydrating the flour.
The soda and lemon wait outside until the pan is hot. Stirred
in at the last second, they fizz where it counts: in the
batter, in the pan, pushing up instead of sighing away on the
counter while you hunt for a spatula.

The flip cue matters as much as the chemistry. "Flip when
bubbles appear" is useless — bubbles appear early and then
heal over. Flip when a bubble pops and the hole stays open.
That means the underside has set enough to hold its shape and
the middle is no longer liquid. If the holes are still closing,
give it fifteen more seconds rather than guessing. It is the
one instruction in the line that adapts to your stove.
"""

import os
import sys
from pathlib import Path

# The amounts, and why they are not rounder numbers:
#
# 120g flour to 180ml buttermilk is deliberately thick — closer
# to a soft dough that slumps than a batter that pours. Thin
# batter spreads wide and fries flat no matter how much lift
# you give it; this ratio stacks upward instead. It also means
# 60ml per pancake (a scant quarter-cup, or four tablespoons)
# lands as a mound about 9-10cm across and can plausibly reach
# the promised 2cm tall. You get roughly five pancakes, which
# is a real breakfast rather than a demonstration.
#
# One egg, whole. It binds and enriches without turning the
# crumb custardy; two eggs make pancakes taste like a sweet
# omelette and toughen as they sit. 15g butter — about a
# tablespoon, melted — is enough for flavour and for edges that
# crisp faintly, but not so much that the batter fries in its
# own fat and goes greasy at the rim. Buttermilk rather than
# milk because its acidity is doing quiet work all through the
# rest, tenderising, and because plain milk pancakes taste
# like nothing in particular. The lemon at the end then has a
# second job: it wakes the soda up fast, and its brightness
# survives cooking better than you would expect.
#
# 1 tsp baking powder for the slow, reliable lift; only
# 1/2 tsp soda for the last-second push. More soda than that
# and you taste it — that soapy, yellowed, over-browned crumb
# that ruins otherwise good pancakes. The lemon is measured
# to match the soda, not to make lemon pancakes.
#
# Rest 10m: flour needs time to drink, and a rested batter
# spreads less and tears less. Longer than ten minutes and the
# baking powder has spent too much of itself before the pan.
# 190°C is hot enough to set the bottom and drive the soda's
# fizz upward before it escapes sideways, cool enough that
# 90 seconds a side gives you gold rather than scorch. The
# 90s/side is a sanity check on the bubble cue, not a rival to
# it: if your pan runs hot, trust the bubbles and ignore the
# clock.
#
# What I left out, on purpose:
#
# Whipped egg whites — the classic route to tall pancakes, and
# a bad fit for one line. "Whip to soft peaks, fold gently"
# eats characters, adds a bowl, and the foam collapses if you
# dawdle. The soda-and-lemon trick gets most of the height for
# one stir. Sugar — a spoonful helps browning, but at 190°C
# these brown fine without it, and unsweetened pancakes take
# syrup, jam, or bacon equally well. Vanilla, cinnamon,
# blueberries — flavourings, not structure; a one-line recipe
# should spend its characters on the part people get wrong.
# Salt — the honest omission. A pinch would help, and if you
# cook from this line, add one. It lost its place to the
# bubble cue, which prevents a ruined pancake; missing salt
# only makes a slightly plainer one. Sifting, "lumps are fine",
# greasing the pan — all true, all things a cook who owns
# buttermilk already knows.
#
# Weak spots, plainly: buttermilk varies in thickness between
# brands, so the first pancake is partly a test of your carton.
# 190°C assumes you can judge or measure pan heat; on an
# unmarked dial you are translating. And "2cm tall" is the
# centre of a good one, not a guarantee for the last pancake
# from batter that sat while the others fried — cook promptly
# once the soda goes in, because that fizz will not wait.
#
# A note on stirring, since the line has no room for it: mix
# the first batter only until the flour disappears, lumps and
# all — overworking it develops gluten and the pancakes come
# out chewy instead of tender. The last-second soda and lemon
# get the same treatment: three or four folds to distribute
# them, no more. You are not trying to make the batter smooth,
# you are trying to keep the gas the lemon just made inside it.
# Every extra stir knocks bubbles back out, which is exactly
# the loss the last-second timing was meant to avoid. If a
# streak of soda survives, it will show as a yellow spot with
# a soapy bite, so fold from the bottom of the bowl where the
# lemon juice pools. And do not press the pancake down with
# the spatula after flipping, tempting as it is: that squeezes
# out the lift you just paid for and the centre stays gummy.

LINE = "120g flour, 180ml buttermilk, 1 egg, 15g butter, 1 tsp baking powder; rest 10m, add 1/2 tsp soda+1 tsp lemon last-second, fry 60ml at 190°C, flip when bubbles stay (closing? +15s), 90s/side, 2cm tall."

MAX_CHARS = 200


def check(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must fit on a single line")
    if not line:
        raise ValueError("recipe is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"recipe is {len(line)} chars; limit is {MAX_CHARS}")


def emit(line: str) -> Path:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    # The line and nothing else — no title, no trailing newline.
    target.write_bytes(line.encode("utf-8"))
    return target


def main() -> int:
    check(LINE)
    emit(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
