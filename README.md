[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/yangguang155/makefun-perfect-pancakes-one-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/yangguang155/makefun-perfect-pancakes-one-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

# One-Line Recipe for the Perfect Pancakes

> 120g flour, 180ml buttermilk, 1 egg, 15g butter, 1 tsp baking powder; rest 10m, add 1/2 tsp soda+1 tsp lemon last-second, fry 60ml at 190°C, flip when bubbles stay (closing? +15s), 90s/side, 2cm tall.

Exactly 200 characters, one line.

## Why it works

The trick is splitting the leavening into two shifts. Baking powder goes in with the flour and rests with the batter for ten minutes, so the flour hydrates and the slow lift is already underway. The baking soda and lemon are held back until the pan is hot and stirred in at the last second, so their fizz lifts the pancake in the pan instead of escaping into the bowl while you wait.

The second idea is the flip cue. Bubbles appearing means little — early bubbles heal over. Flip when a bubble pops and the hole *stays* open: the underside has set and the middle is no longer liquid. If the holes are still closing, wait fifteen more seconds. That one cue adapts to any stove, which a bare cooking time cannot.

## The amounts

- **120g flour / 180ml buttermilk** — a thick batter that mounds instead of spreading, so it can stack upward. Buttermilk's acidity tenderises during the rest.
- **1 egg** — binds and enriches; two would taste like a sweet omelette.
- **15g butter** (about 1 tbsp, melted) — flavour and faintly crisp edges without greasiness.
- **1 tsp baking powder** — the slow, reliable lift during the rest.
- **1/2 tsp soda + 1 tsp lemon, last-second** — the fast lift, measured to fizz without leaving a soapy taste.
- **60ml per pancake at 190°C, ~90s a side** — roughly five pancakes, about 2cm tall in the centre.

## What was rejected

- **Whipped egg whites** — tall, but an extra bowl, fragile foam, and too many characters to explain properly.
- **Sugar** — browning is fine at 190°C without it, and unsweetened pancakes take syrup or bacon equally well.
- **Vanilla, cinnamon, blueberries** — flavourings, not structure; the characters went to the parts people get wrong.
- **Salt** — the honest omission. A pinch would help; it lost its place to the bubble cue, which prevents a ruined pancake rather than a slightly plainer one.

Weak spots: buttermilk thickness varies by brand, so the first pancake partly tests your carton; 190°C assumes you can judge pan heat; and once the soda goes in, cook promptly — that fizz will not wait.

## Judging the pan, and the first pancake

No thermometer? Flick a few drops of water into the dry pan. At about 190°C they should skitter and dance on a cushion of steam before evaporating — if they sit and simmer, the pan is too cool and the pancake will spread and pale; if they vanish instantly with a sharp hiss, it is too hot and the bottom will scorch before the bubbles tell you to flip. A thin wipe of butter is the other cue: it should foam and smell nutty, not brown on contact.

Treat the first pancake as the test it honestly is. It tells you three things the line cannot: whether your buttermilk made the batter thicker or thinner than intended (a spoonful more buttermilk loosens a batter that mounds too stiffly), whether your dial's idea of medium matches 190°C, and how fast your pan recovers between pancakes. Adjust the heat after that one, not during it, and do not press the pancake flat with the spatula after flipping — that squeezes out the lift the last-second soda just gave you. The second pancake is usually the best-looking of the batch, and the cook eating the first one standing at the stove is tradition, not failure.

## Running it

```sh
python3 main.py
```

This writes the line, with no trailing newline, to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`). To write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/pancakes python3 main.py
cat /tmp/pancakes/entry.txt
```

`main.py` validates that the entry is a single line of at most 200 characters before writing it.
