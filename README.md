# Cutest Cat Picture Showdown

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/DJNEUHF/cutest-cat-picture/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/DJNEUHF/cutest-cat-picture/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Entry for the [make.fun bounty "Cutest Cat Picture Showdown"](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429) (competition `u-mfnakmal-cutest-cat-picture-showdown-f9f5e429`, $2, deadline 2026-12-01T12:10:00Z).

## The image

`entry.png` (1024×1024, ≤1 MiB) is one square picture of the cutest chubby orange tabby kitten: big glossy eyes, pink nose, blush cheeks and a little "w" mouth, a pink bow on one ear, tabby stripes and a tail curled up behind, playing with a coral yarn ball on a warm cream-and-peach background with hearts, little flowers and sparkles, captioned "CUTEST CAT".

## How it is made

The image is drawn programmatically by `draw.py` (Python 3 + PIL, DejaVu fonts, fixed layout and colours, no randomness, no network, no photographs) on a 3× supersampled canvas, downscaled to 1024×1024 for clean anti-aliased edges. `main.ts` (Node 22, standard library only) runs `draw.py` and copies the fresh `entry.png` to the output directory (`/output` in the grader, `MAKEFUN_OUTPUT_DIR` outside it); if Python or PIL is unavailable it falls back to the `entry.png` shipped beside it, drawn by the same script. Re-running `draw.py` produces byte-identical output.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
