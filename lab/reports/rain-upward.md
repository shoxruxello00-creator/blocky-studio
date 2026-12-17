# QA Report: `rain-upward`

- **Final MP4:** `out/rain-upward.mp4` (`1080x1920`, 30 fps, 2311 frames / 77.03 s, 133.8 MB)
- **Final Score:** **67.2 / 100** (measured `66.8` x 0.7 + visual `68` x 0.3)

## Score Breakdown

### Measured (`66.8 / 100`)
- **sound:** 98 / 100 (silent hold 1.05 s, clean ending)
- **arc:** 84 / 100 (brightness x0.85, warmth x1.51)
- **captions:** 82 / 100 (baseline 0.710, 100% on-screen, 201/203 exact switches)
- **colour:** 78 / 100 (mean luma 97, warmth 1.31)
- **narration:** 65 / 100 (161 wpm vs 188 target; median pause 0.42 s)
- **camera:** 60 / 100 (frame-to-frame change 4.79 vs 9.62; 10% nearly still frames)
- **detail:** 59 / 100 (edge density 10.0% vs 13.6%)
- **pacing:** 30 / 100 (20 shots, mean 3.50 s vs 1.46 s target; 16 cuts/min vs 40)

### Visual Review (`68 / 100`)
- **Captions & faces:** 9/10 — Clean placement below chins, expressive swaps.
- **Character style:** 8/10 — Distinct silhouettes and outfits; darker navy outfits slightly blend in night shots.
- **Camera movement:** 8/10 — Good push-ins, whip-ins, and impact shake.
- **World style & Lighting:** 7/10 — Good arc, though `DAY_SUN` looks slightly overcast and `INTERIOR_NEUTRAL` reads flat.
- **Effects:** 6/10 — Upward rain works well; foreground `steam` puffs partially muddy Shots 6, 7, 8, and 16.
- **Camera angles:** 6/10 — Mostly eye-level after Shot 1; needs high-angle crowd shots and low-angle threat shots.
- **Framing & Staging:** 5/10 — Too many consecutive medium/close-up shots; missing wide town-scale shots and story props.

## Next-Video Improvements
1. Split 20 shots into **35–42 shots** (cut on clause starts and punchline words, ~1.4–1.8 s mean) to lift `pacing` from 30 toward 75+.
2. Alternate shot sizes and heights (high-angle wide crowd shots, low-angle threat shots) instead of long runs of eye-level medium shots.
3. Keep `steam` puffs away from the camera foreground (`z < -12` or `size <= 0.8`) so they never drift across close-up torsos.
4. Keep every shot moving (no still frames; 20–25% push-in on medium/wide shots, 7–8% on close-ups).
