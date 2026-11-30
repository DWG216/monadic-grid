"""t217 post hoc, unscored: are the six d = 44 orbits held, in t209's wider sense, by some sub-key without
its mirror modulo a divisor q of 44 (units mod q carried by H stay among the tones mod q)?"""
import math, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t209_posthoc_full.py")).read().split("for d in (36, 45, 48):")[0]
g = {"__file__": os.path.join(here, "t209_posthoc_full.py")}; exec(src, g)
REPS = [(1, 4, 5, 13, 33, 37, 41, 42), (1, 5, 8, 9, 33, 37, 41, 42), (1, 5, 9, 16, 29, 33, 41, 42),
        (1, 5, 9, 24, 26, 33, 37, 41), (1, 5, 12, 13, 33, 34, 37, 41), (1, 5, 13, 22, 24, 33, 37, 41)]
for w in REPS:
    print(w, {q: g["held_mod"](w, q) for q in (4, 11, 22, 44)})
