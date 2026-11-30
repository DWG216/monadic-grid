"""t232 post hoc (labelled): does the start pattern d spread more at larger M? Spread = rms over voices and tones of d minus its tone mean."""
import numpy as np
for M in (48, 96, 192):
    kk = np.arange(M//3); d = np.sin(2*np.pi*(kk[:, None] + 1)*(np.arange(9)[None] + 1)/451)
    print(M, 'rms spread of d across voices', round(float(np.sqrt(((d - d.mean(0))**2).mean())), 3), 'max pair difference', round(float(np.abs(d[:, None] - d[None]).max()), 3))
