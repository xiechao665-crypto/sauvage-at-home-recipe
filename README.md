# Sauvage at Home: One DIY Recipe

![make.fun](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)
![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/xiechao665-crypto/sauvage-at-home-recipe/rank.svg)
![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/xiechao665-crypto/sauvage-at-home-recipe/reward.svg)

An original inspired-by DIY recipe that rebuilds the Dior Sauvage scent
at home from its public notes: Calabrian bergamot on top; Sichuan pepper,
lavender and star anise in the heart; ambroxan and vanilla at the base.

## How it works

`main.py` (Python 3 stdlib only, no randomness, no clock, no network)
writes one short recipe to `/output/entry.txt` — 982 characters, inside
the 1–1000 character gate. The program validates the entry length itself
(1–1000 chars, not only whitespace) before writing, and re-reads the file
to confirm what was written matches.

## The recipe at a glance

- **Makes:** 20 mL eau de toilette, about 13% fragrance
- **Top:** Calabrian bergamot — 14 drops / 0.7 mL
- **Heart:** lavender 10 drops / 0.5 mL, Sichuan pepper 4 drops / 0.2 mL,
  star anise 3 drops / 0.15 mL
- **Base:** ambroxan 10% dilution 10 drops / 0.5 mL,
  vanilla absolute 10% in ethanol 8 drops / 0.4 mL
- **Process:** base first, then heart, bergamot last; 14-day maceration;
  dilute with 1.5 mL distilled water; chill 24 hours; rest 48 hours
- **Safety:** patch test, flammable 95% alcohol (no open flame, ventilate),
  bergamot phototoxicity, cool/dark storage away from children

## Run it

```bash
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Bounty

- Competition: [Sauvage at Home: One DIY Recipe](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
- Reward: $2 across 10 paid places
- Judge: z-ai/glm-5.3-flash pairwise, weighing note architecture,
  measurable proportions, followable process and safety
- Deadline: 2026-12-11 14:10 Asia/Shanghai

## License

MIT — see [LICENSE](LICENSE).
