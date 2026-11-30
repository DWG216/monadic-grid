"""t232: t231's scan at M = 48, 96, 192 (PREDICTIONS_t232.md)."""
import sys
from t231_phase_distinct import run
if __name__ == '__main__':
    Ms = [int(x) for x in sys.argv[3].split(',')]
    for s in range(int(sys.argv[1]), int(sys.argv[2])):
        for M in Ms:
            for e in (0.1, 0.2, 0.3, 0.5, 1.0):
                r = run(s, e, M=M); print(s, M, e, r['C_med'], flush=True)
