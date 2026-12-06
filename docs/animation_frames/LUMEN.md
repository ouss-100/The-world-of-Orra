# Lumen, the Prism Regent (Chapter II) and Lumen's Shade (Chapter V): Animation Frame List

Frame list for **Lumen, the Prism Regent (Chapter II) and Lumen's Shade (Chapter V)** (Boss). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 512 x 640 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 5 |
| Total frames | **46** per costume or palette |
| Total ticks (all animations once) | 186 (3.10 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_LUMEN_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | Lumen's Shade reuses these frames with a darker palette and 3 stagger bars (proposal). |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Stands | 8 | 8 | 64 | 1.07 | 7.5 fps | Yes |
| 2 | Beam charge | 8 | 3 | 24 | 0.40 | 20 fps | No |
| 3 | Shard rain | 10 | 3, 3, 3, 3, 2, 2, 3, 3, 3, 3 | 28 | 0.47 | mixed (per-frame holds) | No |
| 4 | Split reflection | 8 | 3, 3, 3, 2, 2, 3, 3, 3 | 22 | 0.37 | mixed (per-frame holds) | No |
| 5 | Core dims | 12 | 4 | 48 | 0.80 | 15 fps | No |
| | **Total** | **46** | | 186 | 3.10 | | |

## Frame lists

### 1. Stands (8 frames, 64 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: stands |
| 02 | 8 | 8 | Cycle |  |
| 03 | 8 | 16 | Cycle |  |
| 04 | 8 | 24 | Cycle |  |
| 05 | 8 | 32 | Cycle | Mid-cycle pose |
| 06 | 8 | 40 | Cycle |  |
| 07 | 8 | 48 | Cycle |  |
| 08 | 8 | 56 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Beam charge (8 frames, 24 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Telegraph (warning builds) | Start pose: beam charge |
| 02 | 3 | 3 | Telegraph (warning builds) |  |
| 03 | 3 | 6 | Telegraph (warning builds) |  |
| 04 | 3 | 9 | Telegraph (warning builds) |  |
| 05 | 3 | 12 | Telegraph (warning builds) | Brightest warning pose |
| 06 | 3 | 15 | Telegraph (warning builds) |  |
| 07 | 3 | 18 | Telegraph (warning builds) |  |
| 08 | 3 | 21 | Telegraph peak (attack begins next) | End pose |

### 3. Shard rain (10 frames, 28 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: shard rain |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 2 | 12 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 06 | 2 | 14 | ACTIVE (hitbox, strongest pose) |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery |  |
| 09 | 3 | 22 | Recovery |  |
| 10 | 3 | 25 | Recovery | End pose |

### 4. Split reflection (8 frames, 22 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: split reflection |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 2 | 9 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 05 | 2 | 11 | ACTIVE (hitbox, strongest pose) |  |
| 06 | 3 | 13 | Recovery |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery | End pose |

### 5. Core dims (12 frames, 48 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: core dims |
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
- The echo never interacts with this character (enemies and bosses ignore it).
