# The Redactor and Aven (Chapters III and VI): Animation Frame List

Frame list for **The Redactor and Aven (Chapters III and VI)** (Boss). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 512 x 768 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 5 |
| Total frames | **58** per costume or palette |
| Total ticks (all animations once) | 198 (3.30 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_REDACTOR_AVEN_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | Aven reuses these frames in a warmer palette. 4 stagger bars as Aven. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Panel unfold | 16 | 4 | 64 | 1.07 | 15 fps | No |
| 2 | Scan beam sweep | 10 | 3, 3, 3, 3, 2, 2, 3, 3, 3, 3 | 28 | 0.47 | mixed (per-frame holds) | No |
| 3 | Platform delete | 8 | 3, 3, 3, 2, 2, 3, 3, 3 | 22 | 0.37 | mixed (per-frame holds) | No |
| 4 | Crack and glitch | 10 | 3, 3, 3, 3, 2, 2, 3, 3, 3, 3 | 28 | 0.47 | mixed (per-frame holds) | No |
| 5 | Shutdown | 14 | 4 | 56 | 0.93 | 15 fps | No |
| | **Total** | **58** | | 198 | 3.30 | | |

## Frame lists

### 1. Panel unfold (16 frames, 64 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Dormant | Start pose: panel unfold |
| 02 | 4 | 4 | Building |  |
| 03 | 4 | 8 | Building |  |
| 04 | 4 | 12 | Building |  |
| 05 | 4 | 16 | Building |  |
| 06 | 4 | 20 | Building |  |
| 07 | 4 | 24 | Building |  |
| 08 | 4 | 28 | Building |  |
| 09 | 4 | 32 | Building | Midpoint of the build-up |
| 10 | 4 | 36 | Building |  |
| 11 | 4 | 40 | Building |  |
| 12 | 4 | 44 | Building |  |
| 13 | 4 | 48 | Building |  |
| 14 | 4 | 52 | Building |  |
| 15 | 4 | 56 | Building |  |
| 16 | 4 | 60 | Ready (leads into idle) | End pose |

### 2. Scan beam sweep (10 frames, 28 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: scan beam sweep |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 2 | 12 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 06 | 2 | 14 | ACTIVE (hitbox, strongest pose) |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery |  |
| 09 | 3 | 22 | Recovery |  |
| 10 | 3 | 25 | Recovery | End pose |

### 3. Platform delete (8 frames, 22 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: platform delete |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 2 | 9 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 05 | 2 | 11 | ACTIVE (hitbox, strongest pose) |  |
| 06 | 3 | 13 | Recovery |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery | End pose |

### 4. Crack and glitch (10 frames, 28 ticks)

Boss attack: anticipation and recovery frames hold 3 ticks so the windup is readable; active frames hold 2 ticks. The attack telegraph in `BossData` is separate and longer.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Anticipation | Start pose: crack and glitch |
| 02 | 3 | 3 | Anticipation |  |
| 03 | 3 | 6 | Anticipation |  |
| 04 | 3 | 9 | Anticipation |  |
| 05 | 2 | 12 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 06 | 2 | 14 | ACTIVE (hitbox, strongest pose) |  |
| 07 | 3 | 16 | Recovery |  |
| 08 | 3 | 19 | Recovery |  |
| 09 | 3 | 22 | Recovery |  |
| 10 | 3 | 25 | Recovery | End pose |

### 5. Shutdown (14 frames, 56 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: shutdown |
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
