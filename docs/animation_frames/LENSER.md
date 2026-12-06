# Lenser: Animation Frame List

Frame list for **Lenser** (Monster). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 192 x 192 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 5 |
| Total frames | **32** per costume or palette |
| Total ticks (all animations once) | 140 (2.33 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_LENSER_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | Health 25, fires a beam on a timer. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Idle hover | 8 | 8 | 64 | 1.07 | 7.5 fps | Yes |
| 2 | Charge | 6 | 3 | 18 | 0.30 | 20 fps | No |
| 3 | Beam fire | 4 | 2 | 8 | 0.13 | 30 fps | No |
| 4 | Stunned | 6 | 3 | 18 | 0.30 | 20 fps | No |
| 5 | Shatter | 8 | 4 | 32 | 0.53 | 15 fps | No |
| | **Total** | **32** | | 140 | 2.33 | | |

## Frame lists

### 1. Idle hover (8 frames, 64 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: idle hover |
| 02 | 8 | 8 | Cycle |  |
| 03 | 8 | 16 | Cycle |  |
| 04 | 8 | 24 | Cycle |  |
| 05 | 8 | 32 | Cycle | Mid-cycle pose |
| 06 | 8 | 40 | Cycle |  |
| 07 | 8 | 48 | Cycle |  |
| 08 | 8 | 56 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Charge (6 frames, 18 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Telegraph (warning builds) | Start pose: charge |
| 02 | 3 | 3 | Telegraph (warning builds) |  |
| 03 | 3 | 6 | Telegraph (warning builds) |  |
| 04 | 3 | 9 | Telegraph (warning builds) | Brightest warning pose |
| 05 | 3 | 12 | Telegraph (warning builds) |  |
| 06 | 3 | 15 | Telegraph peak (attack begins next) | End pose |

### 3. Beam fire (4 frames, 8 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Anticipation | Start pose: beam fire |
| 02 | 2 | 2 | Anticipation |  |
| 03 | 2 | 4 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 04 | 2 | 6 | Recovery | End pose |

### 4. Stunned (6 frames, 18 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Impact | Start pose: stunned |
| 02 | 3 | 3 | Recoil |  |
| 03 | 3 | 6 | Recoil |  |
| 04 | 3 | 9 | Recoil | Maximum recoil |
| 05 | 3 | 12 | Recoil |  |
| 06 | 3 | 15 | Recovery | End pose |

### 5. Shatter (8 frames, 32 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: shatter |
| 02 | 4 | 4 | Breaking down |  |
| 03 | 4 | 8 | Breaking down |  |
| 04 | 4 | 12 | Breaking down |  |
| 05 | 4 | 16 | Breaking down | Midpoint of the collapse |
| 06 | 4 | 20 | Breaking down |  |
| 07 | 4 | 24 | Breaking down |  |
| 08 | 4 | 28 | Gone or settled | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.
- The echo never interacts with this character (enemies and bosses ignore it).
