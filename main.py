#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes an original inspired-by DIY eau de toilette recipe to
/output/entry.txt. Python 3 stdlib only; no randomness, no clock,
no network. The entry is validated (1-1000 chars, not only
whitespace) before it is written.
"""

import os
import sys

ENTRY = (
    "Sauvage at Home - inspired-by DIY eau de toilette "
    "(20 mL, ~13%).\n\n"
    "MATERIALS (20 drops = 1 mL): perfumer's alcohol 15 mL; "
    "distilled water 1.5 mL; Calabrian bergamot 14 drops / "
    "0.7 mL (top); lavender 10 / 0.5 mL (heart); Sichuan pepper "
    "4 / 0.2 mL (heart); star anise 3 / 0.15 mL (heart); "
    "ambroxan 10% dilution 10 / 0.5 mL (base); vanilla absolute "
    "10% in ethanol 8 / 0.4 mL (base).\n\n"
    "METHOD: 1) In a 30 mL amber glass bottle add the base "
    "first: ambroxan, then vanilla. 2) Add the heart: lavender, "
    "Sichuan pepper, star anise; swirl. 3) Add bergamot last, "
    "then the alcohol; cap, shake 30 seconds. 4) Macerate 14 "
    "days, cool and dark, shaking every 2-3 days. 5) Add water, "
    "chill 24 hours, filter if cloudy. 6) Rest 48 hours before "
    "use.\n\n"
    "SAFETY: Patch-test 1 drop on the forearm; wait 24 hours. "
    "95% alcohol is flammable: no open flame, ventilate while "
    "mixing. Bergamot is phototoxic: avoid sun on sprayed skin. "
    "Store upright, cool and dark, away from children. Stop use "
    "if irritation occurs."
)


def main() -> int:
    text = ENTRY
    # Gate check: the sealed scorer only accepts 1-1000 UTF-8 chars,
    # not only whitespace. Refuse to write anything invalid.
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range 1-1000"
    assert text.strip(), "entry is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Re-read and verify what was actually written.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry differs from validated entry"
    assert 1 <= len(written) <= 1000 and written.strip()
    print(f"wrote {path} ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
