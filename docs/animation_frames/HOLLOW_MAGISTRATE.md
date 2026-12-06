# Hollow Magistrate (Chapter VI): Animation Frame List

Frame list for **Hollow Magistrate (Chapter VI)** (Boss). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 640 x 768 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 6 |
| Total frames | **68** per costume or palette |
| Total ticks (all animations once) | 332 (5.53 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_HOLLOW_MAGISTRATE_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | 4 stagger bars. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Idle float | 12 | 8 | 96 | 1.60 | 7.5 fps | Yes |
| 2 | Gavel slam | 10 | 3, 3, 3, 3, 2, 2, 3, 3, 3, 3 | 28 | 0.47 | mixed (per-frame holds) | No |
| 3 | Scale beam | 10 | 3, 3, 3, 3, 2, 2, 3, 3, 3, 3 | 28 | 0.47 | mixed (per-frame holds) | No |
| 4 | Bench sweep | 10 | 3, 3, 3, 3, 2, 2, 3, 3, 3, 3 | 28 | 0.47 | mixed (per-frame holds) | No |
| 5 | Ruling shift | 12 | 8 | 96 | 1.60 | 7.5 fps | Yes |
| 6 | Collapse | 14 | 4 | 56 | 0.93 | 15 fps | No |
| | **Total** | **68** | | 332 | 5.53 | | |

## Frame lists

### 1. Idle float (12 frames, 96 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: idle float |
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

### 2. Gavel slam (10 frames, 28 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: gavel slam |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 2 | 12 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 06 | 2 | 14 | ACTIVE (hitbox, strongest pose) |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery |  |
| 09 | 3 | 22 | Recovery |  |
| 10 | 3 | 25 | Recovery | End pose |

### 3. Scale beam (10 frames, 28 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: scale beam |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 2 | 12 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 06 | 2 | 14 | ACTIVE (hitbox, strongest pose) |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery |  |
| 09 | 3 | 22 | Recovery |  |
| 10 | 3 | 25 | Recovery | End pose |

### 4. Bench sweep (10 frames, 28 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: bench sweep |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 2 | 12 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 06 | 2 | 14 | ACTIVE (hitbox, strongest pose) |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery |  |
| 09 | 3 | 22 | Recovery |  |
| 10 | 3 | 25 | Recovery | End pose |

### 5. Ruling shift (12 frames, 96 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: ruling shift |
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
