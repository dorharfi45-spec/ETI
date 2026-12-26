# ETI

Before writing or changing any library content (`Files/content/`), read and follow `docs/CONTENT-RULES.md`,
then run `python3 tools/check_letters.py <tab>` on every tab you touched. It must pass.

The library rewrite is done (B322–B333, every card and method passes the check). How its text files and the builder work, and the traps: `docs/plans/2026-12-26-library-rewrite/README.md`. Read it before changing cards.
After any change the check must still pass for the whole library: `python tools/check_letters.py` and `python tools/check_letters.py --methods`.
