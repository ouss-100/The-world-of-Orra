# Gloam Moth (Chapter IV): Animation Frame List

Frame list for **Gloam Moth (Chapter IV)** (Boss). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 768 x 512 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 6 |
| Total frames | **64** per costume or palette |
| Total ticks (all animations once) | 268 (4.47 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_GLOAM_MOTH_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | 3 stagger bars. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Hover | 12 | 8 | 96 | 1.60 | 7.5 fps | Yes |
| 2 | Wing sweep | 10 | 3, 3, 3, 3, 2, 2, 3, 3, 3, 3 | 28 | 0.47 | mixed (per-frame holds) | No |
| 3 | Dust storm | 10 | 3, 3, 3, 3, 2, 2, 3, 3, 3, 3 | 28 | 0.47 | mixed (per-frame holds) | No |
| 4 | Dive | 8 | 3, 3, 3, 2, 2, 3, 3, 3 | 22 | 0.37 | mixed (per-frame holds) | No |
| 5 | Cocoon spin | 12 | 3, 3, 3, 3, 3, 2, 2, 3, 3, 3, 3, 3 | 34 | 0.57 | mixed (per-frame holds) | No |
| 6 | Fall | 12 | 5 | 60 | 1.00 | 12 fps | No |
| | **Total** | **64** | | 268 | 4.47 | | |

## Frame lists

### 1. Hover (12 frames, 96 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: hover |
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

### 2. Wing sweep (10 frames, 28 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: wing sweep |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 2 | 12 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 06 | 2 | 14 | ACTIVE (hitbox, strongest pose) |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery |  |
| 09 | 3 | 22 | Recovery |  |
| 10 | 3 | 25 | Recovery | End pose |

### 3. Dust storm (10 frames, 28 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: dust storm |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 2 | 12 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 06 | 2 | 14 | ACTIVE (hitbox, strongest pose) |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery |  |
| 09 | 3 | 22 | Recovery |  |
| 10 | 3 | 25 | Recovery | End pose |

### 4. Dive (8 frames, 22 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: dive |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 2 | 9 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 05 | 2 | 11 | ACTIVE (hitbox, strongest pose) |  |
| 06 | 3 | 13 | Recovery |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery | End pose |

### 5. Cocoon spin (12 frames, 34 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: cocoon spin |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 3 | 12 | Anticipation |  |
| 06 | 2 | 15 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 07 | 2 | 17 | ACTIVE (hitbox, strongest pose) |  |
| 08 | 3 | 19 | Recovery |  |
| 09 | 3 | 22 | Recovery |  |
| 10 | 3 | 25 | Recovery |  |
| 11 | 3 | 28 | Recovery |  |
| 12 | 3 | 31 | Recovery | End pose |

### 6. Fall (12 frames, 60 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: fall |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action |  |
| 06 | 5 | 25 | Action |  |
| 07 | 5 | 30 | Action peak | Peak of the gesture |
| 08 | 5 | 35 | Action |  |
| 09 | 5 | 40 | Action |  |
| 10 | 5 | 45 | Action |  |
| 11 | 5 | 50 | Action |  |
| 12 | 5 | 55 | End (returns to neutral) | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.
- The echo never interacts with this character (enemies and bosses ignore it).
