# Neru: Animation Frame List

Frame list for **Neru** (Side character). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 256 x 256 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 5 |
| Total frames | **44** per costume or palette |
| Total ticks (all animations once) | 256 (4.27 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_NERU_<animation>_<frame>.png`, two-digit frames |
| Look | Friendly colour rule: warm cream, muted gold and leather tones. |
| Notes | Last complete Maker echo: a soft light edge is allowed, but never the cyan of Mira's echo outline. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Pours tea with steam that always curls the same way | 12 | 8 | 96 | 1.60 | 7.5 fps | Yes |
| 2 | Walks through a light gate | 8 | 5 | 40 | 0.67 | 12 fps | Yes |
| 3 | Offers the gauntlets with both hands | 8 | 5 | 40 | 0.67 | 12 fps | No |
| 4 | Quiet nod | 6 | 5 | 30 | 0.50 | 12 fps | No |
| 5 | Final drinking of tea in the ending | 10 | 5 | 50 | 0.83 | 12 fps | No |
| | **Total** | **44** | | 256 | 4.27 | | |

## Frame lists

### 1. Pours tea with steam that always curls the same way (12 frames, 96 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: pours tea with steam that always curls the same way |
| 02 | 8 | 8 | Cycle |  |
| 03 | 8 | 16 | Cycle |  |
| 04 | 8 | 24 | Cycle |  |
| 05 | 8 | 32 | Cycle |  |
| 06 | 8 | 40 | Cycle |  |
| 07 | 8 | 48 | Cycle | Mid-cycle pose |
| 08 | 8 | 56 | Cycle |  |
| 09 | 8 | 64 | Cycle |  |
| 10 | 8 | 72 | Cycle |  |
| 11 | 8 | 80 | Cycle |  |
| 12 | 8 | 88 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Walks through a light gate (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Cycle start | Start pose: walks through a light gate |
| 02 | 5 | 5 | Cycle |  |
| 03 | 5 | 10 | Cycle |  |
| 04 | 5 | 15 | Cycle |  |
| 05 | 5 | 20 | Cycle | Contact pose (footstep) |
| 06 | 5 | 25 | Cycle |  |
| 07 | 5 | 30 | Cycle |  |
| 08 | 5 | 35 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 3. Offers the gauntlets with both hands (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: offers the gauntlets with both hands |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action peak | Peak of the gesture |
| 06 | 5 | 25 | Action |  |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | End (returns to neutral) | End pose |

### 4. Quiet nod (6 frames, 30 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: quiet nod |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action peak | Peak of the gesture |
| 05 | 5 | 20 | Action |  |
| 06 | 5 | 25 | End (returns to neutral) | End pose |

### 5. Final drinking of tea in the ending (10 frames, 50 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: final drinking of tea in the ending |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action |  |
| 06 | 5 | 25 | Action peak | Peak of the gesture |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | Action |  |
| 09 | 5 | 40 | Action |  |
| 10 | 5 | 45 | End (returns to neutral) | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.

