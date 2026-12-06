# The Understudy (Chapter IV): Animation Frame List

Frame list for **The Understudy (Chapter IV)** (Boss). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 256 x 256 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 4 |
| Total frames | **34** per costume or palette |
| Total ticks (all animations once) | 134 (2.23 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_UNDERSTUDY_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | Same size as Mira so the mirror reads clearly. 3 stagger bars. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Mirror run | 8 | 4 | 32 | 0.53 | 15 fps | Yes |
| 2 | Three-Count | 8 | 5 | 40 | 0.67 | 12 fps | No |
| 3 | Split into two | 8 | 3, 3, 3, 2, 2, 3, 3, 3 | 22 | 0.37 | mixed (per-frame holds) | No |
| 4 | Collapse | 10 | 4 | 40 | 0.67 | 15 fps | No |
| | **Total** | **34** | | 134 | 2.23 | | |

## Frame lists

### 1. Mirror run (8 frames, 32 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Cycle start | Start pose: mirror run |
| 02 | 4 | 4 | Cycle |  |
| 03 | 4 | 8 | Cycle |  |
| 04 | 4 | 12 | Cycle |  |
| 05 | 4 | 16 | Cycle | Contact pose (footstep) |
| 06 | 4 | 20 | Cycle |  |
| 07 | 4 | 24 | Cycle |  |
| 08 | 4 | 28 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Three-Count (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: three-count |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action peak | Peak of the gesture |
| 06 | 5 | 25 | Action |  |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | End (returns to neutral) | End pose |

### 3. Split into two (8 frames, 22 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: split into two |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 2 | 9 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 05 | 2 | 11 | ACTIVE (hitbox, strongest pose) |  |
| 06 | 3 | 13 | Recovery |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery | End pose |

### 4. Collapse (10 frames, 40 ticks)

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
