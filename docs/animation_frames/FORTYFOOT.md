# Fortyfoot (Chapter V): Animation Frame List

Frame list for **Fortyfoot (Chapter V)** (Boss). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 1024 x 384 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 6 |
| Total frames | **68** per costume or palette |
| Total ticks (all animations once) | 261 (4.35 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_FORTYFOOT_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | 40 legs in 5 groups of 8. 5 stagger bars (one per leg group). Leg groups are separate layers so they can be staggered one at a time. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Leg wave walk | 12 | 5 | 60 | 1.00 | 12 fps | Yes |
| 2 | Mandible snap | 8 | 3, 3, 3, 2, 2, 3, 3, 3 | 22 | 0.37 | mixed (per-frame holds) | No |
| 3 | Wall crawl | 12 | 5 | 60 | 1.00 | 12 fps | Yes |
| 4 | Coil | 14 | 3, 3, 3, 3, 3, 3, 2, 2, 2, 3, 3, 3, 3, 3 | 39 | 0.65 | mixed (per-frame holds) | No |
| 5 | Group stagger | 8 | 3 | 24 | 0.40 | 20 fps | No |
| 6 | Collapse | 14 | 4 | 56 | 0.93 | 15 fps | No |
| | **Total** | **68** | | 261 | 4.35 | | |

## Frame lists

### 1. Leg wave walk (12 frames, 60 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Cycle start | Start pose: leg wave walk |
| 02 | 5 | 5 | Cycle |  |
| 03 | 5 | 10 | Cycle |  |
| 04 | 5 | 15 | Cycle |  |
| 05 | 5 | 20 | Cycle |  |
| 06 | 5 | 25 | Cycle |  |
| 07 | 5 | 30 | Cycle | Contact pose (footstep) |
| 08 | 5 | 35 | Cycle |  |
| 09 | 5 | 40 | Cycle |  |
| 10 | 5 | 45 | Cycle |  |
| 11 | 5 | 50 | Cycle |  |
| 12 | 5 | 55 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Mandible snap (8 frames, 22 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: mandible snap |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 2 | 9 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 05 | 2 | 11 | ACTIVE (hitbox, strongest pose) |  |
| 06 | 3 | 13 | Recovery |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery | End pose |

### 3. Wall crawl (12 frames, 60 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Cycle start | Start pose: wall crawl |
| 02 | 5 | 5 | Cycle |  |
| 03 | 5 | 10 | Cycle |  |
| 04 | 5 | 15 | Cycle |  |
| 05 | 5 | 20 | Cycle |  |
| 06 | 5 | 25 | Cycle |  |
| 07 | 5 | 30 | Cycle | Contact pose (footstep) |
| 08 | 5 | 35 | Cycle |  |
| 09 | 5 | 40 | Cycle |  |
| 10 | 5 | 45 | Cycle |  |
| 11 | 5 | 50 | Cycle |  |
| 12 | 5 | 55 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 4. Coil (14 frames, 39 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: coil |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 3 | 12 | Anticipation |  |
| 06 | 3 | 15 | Anticipation |  |
| 07 | 2 | 18 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 08 | 2 | 20 | ACTIVE (hitbox, strongest pose) |  |
| 09 | 2 | 22 | ACTIVE (hitbox, strongest pose) |  |
| 10 | 3 | 24 | Recovery |  |
| 11 | 3 | 27 | Recovery |  |
| 12 | 3 | 30 | Recovery |  |
| 13 | 3 | 33 | Recovery |  |
| 14 | 3 | 36 | Recovery | End pose |

### 5. Group stagger (8 frames, 24 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Impact | Start pose: group stagger |
| 02 | 3 | 3 | Recoil |  |
| 03 | 3 | 6 | Recoil |  |
| 04 | 3 | 9 | Recoil |  |
| 05 | 3 | 12 | Recoil | Maximum recoil |
| 06 | 3 | 15 | Recoil |  |
| 07 | 3 | 18 | Recoil |  |
| 08 | 3 | 21 | Recovery | End pose |

### 6. Collapse (14 frames, 56 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: collapse |
| 02 | 4 | 4 | Breaking down |  |
| 03 | 4 | 8 | Breaking down |  |
| 04 | 4 | 12 | Breaking down |  |
| 05 | 4 | 16 | Breaking down |  |
| 06 | 4 | 20 | Breaking down |  |
| 07 | 4 | 24 | Breaking down |  |
| 08 | 4 | 28 | Breaking down | Midpoint of the collapse |
| 09 | 4 | 32 | Breaking down |  |
| 10 | 4 | 36 | Breaking down |  |
| 11 | 4 | 40 | Breaking down |  |
| 12 | 4 | 44 | Breaking down |  |
| 13 | 4 | 48 | Breaking down |  |
| 14 | 4 | 52 | Gone or settled | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.
- The echo never interacts with this character (enemies and bosses ignore it).
