"""
DEPRECATED — the shipping app is HTML-only (Resources/index.html).

This py2app recipe pointed at the old tkinter UI and is not used for
TiAmoRompino.app. Kept only so accidental `python3 setup.py py2app`
fails clearly instead of packaging the wrong thing.
"""

raise SystemExit(
    "Ti Amo Rompino is HTML-only now. "
    "Use TiAmoRompino.app (opens preview/index.html via Safari). "
    "See optional/app-tkinter.py for the unused legacy UI."
)
