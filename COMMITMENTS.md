# Sealed registrations

Some predictions are registered here by fingerprint before their code is written or run, and the text is published later.

Each line is the SHA-256 of a random salt followed by the exact bytes of the registration file. When a registration is opened, its file and salt are published next to its line, and anyone can check it:

```
python3 -c "import hashlib,sys; s=open(sys.argv[2]).read().strip(); print(hashlib.sha256(s.encode()+open(sys.argv[1],'rb').read()).hexdigest())" PREDICTIONS_tNNN.md PREDICTIONS_tNNN.md.salt
```

The commit that adds a line fixes its date; the line is never edited afterwards except to mark it opened.

| Sealed (UTC) | Fingerprint | Status |
|---|---|---|
| 2026-12-02 19:02 UTC | d264a4b57826c0dcd7c077910eaac3361da00fb8cb5c3dadc301e5170675089b | sealed |
| 2026-12-02 19:40 UTC | 0abba5b0fee2124ab30cf5d061133f78b84ee9ecf13f83ac5885605d06b9603a | sealed |
| 2026-12-02 19:49 UTC | b3f07d9053c302882d59397012611b98d2e6803eccc15a330e59d2d82f24030f | sealed |
| 2026-12-02 19:51 UTC | dbe36c86e0f75aa536d41065dea2dd19d94070bd2b216e0b307703ca967212ae | sealed |
| 2026-12-02 19:59 UTC | 103667141e4a287473480ec4de2c78faef8c5a7b93290b93b7b8ae3132c0c29b | sealed |
| 2026-12-02 20:01 UTC | cb146e7e834df73b4f8c88571591fac07ee6f3bcf3aa375755b01b04accd8de9 | sealed |
| 2026-12-02 20:02 UTC | c4abca5d25344968dcfb86d797b33756808ba76f9f7f017dada939734d6874a1 | sealed |
