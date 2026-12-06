# Weight: Animation Frame List

Frame list for **Weight** (Monster). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 384 x 384 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 5 |
| Total frames | **36** per costume or palette |
| Total ticks (all animations once) | 144 (2.40 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_WEIGHT_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | Health 120, telegraph 40 ticks. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Heavy step | 8 | 5 | 40 | 0.67 | 12 fps | Yes |
| 2 | Slam telegraph | 8 | 5 | 40 | 0.67 | 12 fps | No |
| 3 | Slam impact with ring shockwave | 6 | 2 | 12 | 0.20 | 30 fps | No |
| 4 | Frozen by Time-Stop Palm | 4 | 3 | 12 | 0.20 | 20 fps | No |
| 5 | Collapse | 10 | 4 | 40 | 0.67 | 15 fps | No |
| | **Total** | **36** | | 144 | 2.40 | | |

## Frame lists

### 1. Heavy step (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Cycle start | Start pose: heavy step |
| 02 | 5 | 5 | Cycle |  |
| 03 | 5 | 10 | Cycle |  |
| 04 | 5 | 15 | Cycle |  |
| 05 | 5 | 20 | Cycle | Contact pose (footstep) |
| 06 | 5 | 25 | Cycle |  |
| 07 | 5 | 30 | Cycle |  |
| 08 | 5 | 35 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Slam telegraph (8 frames, 40 ticks)

Holds sum to 40 ticks = the telegraph in `EnemyData`.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Telegraph (warning builds) | Start pose: slam telegraph |
| 02 | 5 | 5 | Telegraph (warning builds) |  |
| 03 | 5 | 10 | Telegraph (warning builds) |  |
| 04 | 5 | 15 | Telegraph (warning builds) |  |
| 05 | 5 | 20 | Telegraph (warning builds) | Brightest warning pose |
| 06 | 5 | 25 | Telegraph (warning builds) |  |
| 07 | 5 | 30 | Telegraph (warning builds) |  |
| 08 | 5 | 35 | Telegraph peak | End pose |

### 3. Slam impact with ring shockwave (6 frames, 12 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Anticipation | Start pose: slam impact with ring shockwave |
| 02 | 2 | 2 | Anticipation |  |
| 03 | 2 | 4 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 04 | 2 | 6 | Recovery |  |
| 05 | 2 | 8 | Recovery |  |
| 06 | 2 | 10 | Recovery | End pose |

### 4. Frozen by Time-Stop Palm (4 frames, 12 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Impact | Start pose: frozen by time-stop palm |
| 02 | 3 | 3 | Recoil |  |
| 03 | 3 | 6 | Recoil | Maximum recoil |
| 04 | 3 | 9 | Recovery | End pose |

### 5. Collapse (10 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: collapse |
| 02 | 4 | 4 | Breaking down |  |
| 03 | 4 | 8 | Breaking down |  |
| 04 | 4 | 12 | Breaking down |  |
| 05 | 4 | 16 | Breaking down |  |
| 06 | 4 | 20 | Breaking down | Midpoint of the collapse |
| 07 | 4 | 24 | Breaking down |  |
| 08 | 4 | 28 | Breaking down |  |
| 09 | 4 | 32 | Breaking down |  |
| 10 | 4 | 36 | Gone or settled | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.
- The echo never interacts with this character (enemies and bosses ignore it).
