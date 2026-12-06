# Mira's Echo: Animation Frame List

Frame list for **Mira's Echo** (Puzzle shadow (never fights)). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 256 x 256 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 5 |
| Total frames | **34** per costume or palette |
| Total ticks (all animations once) | 132 (2.20 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_ECHO_<animation>_<frame>.png`, two-digit frames |
| Look | Pale cyan #8FE9FF, 55% opacity, bright cyan outline. Never violet-amber. |
| Notes | The echo replays **Mira's own animation set** (movement, puzzle actions, combat poses on puzzle objects) frame for frame on the same tick, so it has no separate frames for those. The list below covers only the frames that belong to the echo itself. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Spawn | 8 | 3 | 24 | 0.40 | 20 fps | No |
| 2 | Paused | 6 | 8 | 48 | 0.80 | 7.5 fps | Yes |
| 3 | Blocked | 6 | 2 | 12 | 0.20 | 30 fps | Yes |
| 4 | Success interaction | 6 | 2, 2, 2, 3, 3, 4 | 16 | 0.27 | mixed (per-frame holds) | No |
| 5 | Despawn | 8 | 4 | 32 | 0.53 | 15 fps | No |
| | **Total** | **34** | | 132 | 2.20 | | |

## Frame lists

### 1. Spawn (8 frames, 24 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Peels out of Mira's shadow | Start pose: spawn |
| 02 | 3 | 3 | Peels out of Mira's shadow |  |
| 03 | 3 | 6 | Peels out of Mira's shadow |  |
| 04 | 3 | 9 | Peels out of Mira's shadow |  |
| 05 | 3 | 12 | Peels out of Mira's shadow | Midpoint of the build-up |
| 06 | 3 | 15 | Peels out of Mira's shadow |  |
| 07 | 3 | 18 | Peels out of Mira's shadow |  |
| 08 | 3 | 21 | Peels out of Mira's shadow | End pose |

### 2. Paused (6 frames, 48 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle (outline pulses slowly) | Start pose: paused |
| 02 | 8 | 8 | Cycle (outline pulses slowly) |  |
| 03 | 8 | 16 | Cycle (outline pulses slowly) |  |
| 04 | 8 | 24 | Cycle (outline pulses slowly) | Mid-cycle pose |
| 05 | 8 | 32 | Cycle (outline pulses slowly) |  |
| 06 | 8 | 40 | Cycle (outline pulses slowly) | End pose (cycle returns to frame 01) |

### 3. Blocked (6 frames, 12 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Cycle (outline stutters, red-violet cracks) | Start pose: blocked |
| 02 | 2 | 2 | Cycle (outline stutters, red-violet cracks) |  |
| 03 | 2 | 4 | Cycle (outline stutters, red-violet cracks) |  |
| 04 | 2 | 6 | Cycle (outline stutters, red-violet cracks) | Peak of the gesture |
| 05 | 2 | 8 | Cycle (outline stutters, red-violet cracks) |  |
| 06 | 2 | 10 | Cycle (outline stutters, red-violet cracks) | End pose |

### 4. Success interaction (6 frames, 16 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Flash | Start pose: success interaction |
| 02 | 2 | 2 | Flash |  |
| 03 | 2 | 4 | Ring expands |  |
| 04 | 3 | 6 | Ring expands | Peak of the gesture |
| 05 | 3 | 9 | Fade |  |
| 06 | 4 | 12 | Fade | End pose |

### 5. Despawn (8 frames, 32 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Breaks into cyan particles | Start pose: despawn |
| 02 | 4 | 4 | Breaks into cyan particles |  |
| 03 | 4 | 8 | Breaks into cyan particles |  |
| 04 | 4 | 12 | Breaks into cyan particles |  |
| 05 | 4 | 16 | Breaks into cyan particles | Midpoint of the collapse |
| 06 | 4 | 20 | Breaks into cyan particles |  |
| 07 | 4 | 24 | Breaks into cyan particles |  |
| 08 | 4 | 28 | Breaks into cyan particles | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.

