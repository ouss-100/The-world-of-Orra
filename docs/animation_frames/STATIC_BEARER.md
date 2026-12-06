# Static Bearer: Animation Frame List

Frame list for **Static Bearer** (Monster). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 256 x 320 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 5 |
| Total frames | **32** per costume or palette |
| Total ticks (all animations once) | 140 (2.33 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_STATIC_BEARER_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | Health 60, telegraph 24 ticks. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Slow march | 8 | 5 | 40 | 0.67 | 12 fps | Yes |
| 2 | Shield up | 4 | 5 | 20 | 0.33 | 12 fps | No |
| 3 | Bash | 6 | 6, 6, 6, 6, 2, 4 | 30 | 0.50 | mixed (per-frame holds) | No |
| 4 | Stagger after parry | 6 | 3 | 18 | 0.30 | 20 fps | No |
| 5 | Death collapses into static | 8 | 4 | 32 | 0.53 | 15 fps | No |
| | **Total** | **32** | | 140 | 2.33 | | |

## Frame lists

### 1. Slow march (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Cycle start | Start pose: slow march |
| 02 | 5 | 5 | Cycle |  |
| 03 | 5 | 10 | Cycle |  |
| 04 | 5 | 15 | Cycle |  |
| 05 | 5 | 20 | Cycle | Contact pose (footstep) |
| 06 | 5 | 25 | Cycle |  |
| 07 | 5 | 30 | Cycle |  |
| 08 | 5 | 35 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Shield up (4 frames, 20 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: shield up |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action peak | Peak of the gesture |
| 04 | 5 | 15 | End (returns to neutral) | End pose |

### 3. Bash (6 frames, 30 ticks)

Frames 01 to 04 sum to 24 ticks = the telegraph in `EnemyData`.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 6 | 0 | Telegraph (24 ticks) | Start pose: bash |
| 02 | 6 | 6 | Telegraph (24 ticks) |  |
| 03 | 6 | 12 | Telegraph (24 ticks) | Strongest pose: the frame carrying the hitbox |
| 04 | 6 | 18 | Telegraph peak |  |
| 05 | 2 | 24 | ACTIVE (hitbox) |  |
| 06 | 4 | 26 | Recovery | End pose |

### 4. Stagger after parry (6 frames, 18 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Impact | Start pose: stagger after parry |
| 02 | 3 | 3 | Recoil |  |
| 03 | 3 | 6 | Recoil |  |
| 04 | 3 | 9 | Recoil | Maximum recoil |
| 05 | 3 | 12 | Recoil |  |
| 06 | 3 | 15 | Recovery | End pose |

### 5. Death collapses into static (8 frames, 32 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: death collapses into static |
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
