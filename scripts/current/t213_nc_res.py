"""t213 post hoc: chords missed by joins alone (no cycle rule), d = 25 to 48, for the no-cycle closure check."""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t206_fermat_joins.py")).read().split("b1 = run(")[0]
ns = {}; exec(src, ns)
for d in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    bal, reached = ns["make"](d)
    miss = [ms for ms in ns["chords"](d, 6) if bal(ms) and not reached(ms)]
    if miss:
        json.dump(miss, open(os.path.join(here, f"t213nc_res_{d}.json"), "w"))
    print(d, len(miss), flush=True)
