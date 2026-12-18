# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/estrada6189/cold-brew-formula-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/estrada6189/cold-brew-formula-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

An entry for the [The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f) bounty on make.fun: one short cold brew concentrate recipe (at most 180 characters) for a home brewer with a kitchen scale, a jar, and a filter.

> 100g coarse coffee + 800g cool filtered water (1:8). Stir 10 seconds, cover, steep 18h at room temp, filter twice. Dilute 1:1. Secret: never squeeze grounds; it adds bitterness.

**Verified character count: 177 characters** (single line, within the gate's 1-180 limit).

## The ratio math

- **Brew ratio 1:8** — 100g coffee to 800g water (100 × 8 = 800). This is a true concentrate ratio: strong enough to survive dilution, not so strong it turns muddy.
- **Steep 18 hours at room temperature** — the middle of the proven 16-20h room-temp window. Long enough for full extraction, short enough to stay sweet.
- **Dilution 1:1** — one part concentrate to one part water (or milk) brings the cup to roughly a 1:16 drinking strength, right in the balanced zone.
- **Coarse grind** — large particles extract slowly and evenly, which is the single biggest lever against bitterness in cold brew.
- **Filter twice** — the second pass removes fine particles that would otherwise keep extracting in the jar and turn the concentrate harsh.
- **Never squeeze the grounds** — pressing the filter forces out the last, most bitter liquid and pushes fine particles through. Let it drip on its own; the sweet concentrate is what drains freely.

## How it works

`main.py` (Python standard library only) holds the recipe in one constant, asserts that it is non-blank, single-line, and 1-180 characters long, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), which is exactly what the bounty gate checks.

Run it the way the grader does:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/cb-test python3 -P -s main.py
cat /tmp/cb-test/entry.txt
```

## Why this formula

Ten candidate formulas were drafted, each containing all five required elements (exact grams of coffee and water, a grind cue, a steep time, a dilution ratio, and one anti-bitterness secret). They were compared pairwise with one question: **which would a specialty roaster actually trust and repeat tomorrow morning without a single question?** Vague wording ("steep overnight", "a pinch", "some water") lost immediately to exact numbers.

The ten candidates:

1. "100g coarse-ground coffee + 800g room-temp water in a jar. Steep 18 hours, filter twice, chill. Dilute 1 part concentrate to 1 part water. Secret: coarse grind stops bitterness." (177)
2. "100g extra-coarse coffee, 800g filtered water (1:8). Stir, cover, steep 18h at room temp. Strain, then paper-filter. Serve 1:1 with water. Secret: never steep past 24h." (168) ← runner-up
3. "Mix 120g coarse coffee with 960g cool water (1:8). Steep 20 hours in fridge, filter twice. Dilute 1:2 with water. Secret: room-temp water, never hot, keeps it sweet." (165)
4. "100g coffee ground like coarse sea salt + 800g water. Steep 18 hours, filter. Dilute 1:1. Secret: add a tiny pinch of salt to cut bitterness." (141)
5. "90g coarse coffee + 720g filtered water. Stir well, steep 16 hours at room temp, strain twice. Dilute 1 part to 1 part water. Secret: coarse grind = no bitter bite." (164)
6. "100g coarse coffee, 800g water (1:8). Steep overnight in fridge, filter, dilute 1:1. Secret: use filtered water for clean flavor." (129)
7. "125g extra-coarse coffee + 1000g room-temp water (1:8). Steep 18h, paper-filter twice. Dilute 1:1 with water or milk. Secret: stop at 18h; longer turns bitter." (159)
8. "100g coarse coffee + 800g cool filtered water (1:8). Stir 10 seconds, steep 18h room temp, filter twice. Dilute 1:1. Secret: coarse grind + 18h cap = zero bitterness." (166) ← winner
9. "80g coarse coffee, 640g water (1:8). Steep 24h in fridge, strain through paper. Dilute 1:2. Secret: paper filter removes bitter fines." (134)
10. "100g coffee, coarse as breadcrumbs, + 800g water. Steep 18 hours room temp, filter twice, dilute 1:1. Secret: never squeeze the grounds; squeezing adds bitterness." (163)

How the pairwise rounds went:

- Candidate 6 fell first: "steep overnight" is exactly the vagueness a roaster rejects — overnight is 8 hours for one person and 14 for another, so the cup is not repeatable.
- Candidate 4's salt trick is real, but "a tiny pinch" cannot be weighed or repeated, and the recipe never states its 1:8 ratio. Candidate 9's 24h fridge steep sits at the bitter edge of the window, and its secret (paper filtering) is already implied by "strain through paper", so it spends characters saying one thing twice.
- Candidate 1 reads well but its secret merely repeats its grind cue ("coarse grind stops bitterness"), and it never states the brew ratio. Candidate 5 loses to it on precision: "stir well" and "1 part to 1 part" are looser than numbers.
- Candidate 3's secret contradicts its own method: it steeps in the fridge but credits room-temperature water. A roaster notices that instantly. Candidate 7 is strong — clean 125g/1000g batch, hard 18h cap — but "1:1 with water or milk" leaves the dilution ambiguous.
- Candidate 10 has the most concrete secret in the field ("never squeeze the grounds"), but it spends its characters on a breadcrumb simile instead of the 1:8 ratio and a water cue, so it is slightly less repeatable.
- In the final, candidate 8 beat candidate 2. Both state 100g/800g (1:8), an 18h room-temperature steep, double filtering, and a 1:1 dilution. Candidate 8 wins on repeatability: "stir 10 seconds" is a number a beginner can copy exactly, where candidate 2's bare "stir" is left to feel — and its secret names both bitterness levers (coarse grind and the 18h cap) in five words.

The winning formula was then sharpened once more (166 → 177 characters). Its original secret — "coarse grind + 18h cap = zero bitterness" — repeated two things the recipe already states (the grind cue and the steep time), so those characters were spent instead on the most concrete secret from candidate 10: "never squeeze grounds; it adds bitterness". Squeezing the filter is the exact moment a beginner ruins an otherwise perfect batch, so the secret now fixes a real, specific mistake rather than restating the method. The freed wording also made room for "cover" before the steep, closing the one step a first-time brewer might otherwise ask about.
