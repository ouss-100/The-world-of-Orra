# Ysolde Quen: Animation Frame List

Frame list for **Ysolde Quen** (Side character (echo only)). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 256 x 256 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 4 |
| Total frames | **38** per costume or palette |
| Total ticks (all animations once) | 178 (2.97 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_YSOLDE_<animation>_<frame>.png`, two-digit frames |
| Look | Appears only as an echo: pale gold-white translucent outline, never Mira's cyan. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Reaches for the lever | 10 | 5 | 50 | 0.83 | 12 fps | No |
| 2 | Steadies herself | 8 | 5 | 40 | 0.67 | 12 fps | No |
| 3 | Looks at Mira | 8 | 5 | 40 | 0.67 | 12 fps | No |
| 4 | Fades with her last word unfinished | 12 | 4 | 48 | 0.80 | 15 fps | No |
| | **Total** | **38** | | 178 | 2.97 | | |

## Frame lists

### 1. Reaches for the lever (10 frames, 50 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: reaches for the lever |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action |  |
| 06 | 5 | 25 | Action peak | Peak of the gesture |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | Action |  |
| 09 | 5 | 40 | Action |  |
| 10 | 5 | 45 | End (returns to neutral) | End pose |

### 2. Steadies herself (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: steadies herself |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action peak | Peak of the gesture |
| 06 | 5 | 25 | Action |  |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | End (returns to neutral) | End pose |

### 3. Looks at Mira (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: looks at mira |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action peak | Peak of the gesture |
| 06 | 5 | 25 | Action |  |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | End (returns to neutral) | End pose |

### 4. Fades with her last word unfinished (12 frames, 48 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: fades with her last word unfinished |
| 02 | 4 | 4 | Breaking down |  |
| 03 | 4 | 8 | Breaking down |  |
| 04 | 4 | 12 | Breaking down |  |
| 05 | 4 | 16 | Breaking down |  |
| 06 | 4 | 20 | Breaking down |  |
| 07 | 4 | 24 | Breaking down | Midpoint of the collapse |
| 08 | 4 | 28 | Breaking down |  |
| 09 | 4 | 32 | Breaking down |  |
| 10 | 4 | 36 | Breaking down |  |
| 11 | 4 | 40 | Breaking down |  |
| 12 | 4 | 44 | Gone or settled | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.

