"""t225 post hoc (labelled): shape of the partner pattern. In-attention per voice (column sums of q), reciprocity, families of top partners."""
import numpy as np
src = open('t225_partners.py').read().split("if __name__")[0]
src = src.replace("    ds, npts = spectral_dim(q, M)", "    global QQ, FAM\n    QQ, FAM = q.copy(), fam.copy()\n    ds, npts = spectral_dim(q, M)")
ns = {'__file__': 't225_partners.py'}; exec(src, ns)
for seed in (46001, 46003):
    r = ns['run'](seed); q, fam = ns['QQ'], ns['FAM']; M = len(q)
    top = q.argmax(1); inn = q.sum(0); recip = np.mean(top[top] == np.arange(M))
    srt = np.sort(inn)[::-1]
    print(seed, r['C_med'], 'in-attention top5', np.round(srt[:5], 1), 'voices with in>1:', int((inn > 1).sum()),
          'reciprocal top partner:', round(float(recip), 3), 'top partner other family:', round(float(np.mean(fam[top] != fam)), 3), flush=True)
