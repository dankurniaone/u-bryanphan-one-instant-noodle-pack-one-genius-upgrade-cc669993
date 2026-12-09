#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Tournament of 7 candidate lines, scored 1-5 on specificity / surprise /
freshness (max 15) against the judge brief: single best real-world
upgrade, deliciousness, practicality, vivid detail, single focus.
The sibling competition was won by an anchovy-garlic-oil aglio e olio
line (concrete scene + power reversal); this entry uses a genuinely
different technique, so it is not a copy of it.

Candidates and scores:
  C1 frozen dashi cube            5/4/4 = 13  (obvious ramen move)
  C2 parmesan rind, simmer        5/5/4 = 14
  C2b parmesan rind, drop + melt  5/5/4 = 14  (winner, tighter voice)
  C3 charred scallion oil         5/4/4 = 13  (simile payoff weaker)
  C5 kimchi brine                 5/4/5 = 14  (payoff more abstract)
  C6 peanut butter + chili crisp  5/4/4 = 13  (two ingredients)
  C7 black vinegar + garlic       5/4/4 = 13  (two ingredients)
Tie-break C2b vs C5: C2b's payoff is a more restaurant-grade
transformation and its single focus is cleaner. Maximize pass added
"let it melt" for a visible transformation beat. Winner is 168 chars.
"""
import os

CANDIDATES = [
    ("Drop one frozen dashi cube into the broth and the fifty-cent packet "
     "tastes like a Tokyo ramen bar \u2014 smoky, salty, worth twelve dollars.", 13),
    ("Simmer the parmesan rind from last week's pasta in the broth for 3 "
     "minutes and the fifty-cent packet turns into a creamy, salty bowl a "
     "trattoria would charge $14 for.", 14),
    ("Drop last week's parmesan rind into the broth and let it melt for 3 "
     "minutes, and the fifty-cent packet turns into a creamy, salty bowl a "
     "trattoria would charge $14 for.", 14),
    ("Char scallions in oil until blackened, pour it over the noodles, and "
     "the fifty-cent packet smokes like a street stall in Taipei.", 13),
    ("Pour 3 spoonfuls of kimchi brine into the broth and the fifty-cent "
     "packet wakes up sour, spicy and alive, like a Seoul stall at 2 a.m.", 14),
    ("Stir a spoonful of peanut butter and chili crisp into the broth and "
     "the fifty-cent packet becomes dan dan noodles \u2014 nutty, fiery, "
     "worth $13.", 13),
    ("Splash black vinegar and smashed garlic over the noodles and the "
     "fifty-cent packet sharpens into something a Chengdu noodle shop would "
     "serve at midnight.", 13),
]

# Winner: highest score; ties broken by the maximize pass (C2b, index 2).
WINNER_INDEX = 2
WINNER = CANDIDATES[WINNER_INDEX][0]

assert 1 <= len(WINNER) <= 180, f"entry length {len(WINNER)} outside 1-180 gate"
# Tie-break is explicit: among the three 14-point candidates the maximize
# pass picked index 2 for the tighter imperative voice and the melt beat.
assert CANDIDATES[WINNER_INDEX][1] == max(c[1] for c in CANDIDATES)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(WINNER)
