"""t224 post hoc (labelled): which part of t224 stops focus? A: listening hears only the tone record (w = Pz, chords off in w). B: chord turning off (gain 0), w as registered."""
import numpy as np, sys
src = open('t224_no_grid.py').read().split("if __name__")[0]
modeA = src.replace("w = np.maximum(Pz[tone], w3)", "w = Pz[tone]")
modeB = src.replace("g = np.minimum(will*a", "g = 0*np.minimum(will*a")
for name, s in (('A_w_tone_only', modeA), ('B_no_chord_turning', modeB)):
    ns = {'__file__': 't224_no_grid.py'}; exec(s, ns)
    for seed in range(45000, 45005):
        r = ns['run'](seed); print(name, seed, {k: r[k] for k in ('C_med', 'n_cubic_locked', 'h_distinct_within')}, flush=True)
