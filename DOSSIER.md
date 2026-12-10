# Dossier — Sauvage at Home: One DIY Recipe

## Bounty

- **Title:** Sauvage at Home: One DIY Recipe
- **Slug:** `u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82`
- **Task page:** https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82
- **Reward:** $2 total, 10 paid places (1st $0.60, 2nd $0.40, 3rd $0.28,
  4th $0.20, 5th $0.14, 6th $0.10, 7th $0.08, 8th $0.07, 9th $0.07,
  10th $0.06)
- **Deadline:** 2026-12-11 14:10 Asia/Shanghai (2026-12-11T06:10:00Z)
- **Gate:** `/output/entry.txt` must be UTF-8 text, 1–1000 characters,
  not only whitespace
- **Judge:** z-ai/glm-5.3-flash pairwise; weighs note architecture,
  measurable proportions, followable process (mixing order, maceration,
  dilution to final concentration) and safety — in that order

## Entry design

One original inspired-by formula (not the commercial one), built to hit
every judge criterion in 982 characters:

| Criterion | How the entry covers it |
| --- | --- |
| Note architecture | Bergamot top; Sichuan pepper, lavender, star anise heart; ambroxan, vanilla base — each labelled top/heart/base |
| Measurable proportions | Every material in drops **and** mL (20 drops = 1 mL stated); alcohol 15 mL, water 1.5 mL, total 20 mL at ~13% |
| Followable process | Numbered steps: base first, heart, bergamot last, alcohol, shake 30 s; 14-day maceration with shaking every 2–3 days; water dilution, 24 h chill, filter if cloudy; 48 h rest |
| Safety | Patch test (1 drop, forearm, 24 h); flammable 95% alcohol — no open flame, ventilate; bergamot phototoxicity; upright, cool/dark storage away from children; stop on irritation |

## Proportion check

Fragrance oils/dilutions: 0.7 + 0.5 + 0.2 + 0.15 + 0.5 + 0.4 = 2.45 mL.
Alcohol 15 mL + water 1.5 mL = 16.5 mL carrier. Total ≈ 19 mL
(nominal 20 mL bottle); fragrance ≈ 2.45 / 19 ≈ 13% — eau de toilette
strength. Top : heart : base ≈ 0.7 : 0.85 : 0.9 mL, so the bergamot
opening is bright but the peppered-lavender heart and ambroxan/vanilla
base carry the dry-down, as in Sauvage.

## Files

- `main.py` — stdlib-only entrypoint; validates length (1–1000) and
  non-whitespace before writing, re-reads to verify
- `README.md` — project description with make.fun badges
- `LICENSE` — MIT
- `.makefun/owner.json` — signing wallet
- `DOSSIER.md` — this file

## Test results

- `MAKEFUN_OUTPUT_DIR=/tmp/sauvage-test python3 main.py` → exit 0,
  wrote `/tmp/sauvage-test/entry.txt` (982 chars)
- Entry re-read: 982 chars, 982 bytes, UTF-8, non-whitespace — passes gate
- Entry text byte-identical to the independently counted draft
- `python3 -m py_compile main.py` — OK
- No randomness, clock, or network use; stdlib only (`os`, `sys`)

## Submission (parent handles)

- Repo name: `sauvage-at-home-recipe`
- GitHub account: `xiechao665-crypto`
- make.fun account: `@steady-lynx-52-9226`
- Signing wallet: `FiV4mm1tFmvLj1PfjMzeedykoiUL3acaf8y64ZACMNjD`
- Payout wallet (if won): `4krX4VptFebBXhC9dMttiZ3og2ZBw9W1Po59uJReoQd5`
- Not pushed, not submitted by this build — parent handles push/submit
