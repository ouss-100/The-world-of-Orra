# Shade: Animation Frame List

Frame list for **Shade** (Monster). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 256 x 256 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 4 |
| Total frames | **32** per costume or palette |
| Total ticks (all animations once) | 112 (1.87 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_SHADE_<animation>_<frame>.png`, two-digit frames |
| Look | Enemy colour rule: violet-amber outline (#B45CFF to #FFB454), never cyan. Ignores the echo. |
| Notes | Health 40, copies Mira's last 3 seconds (180 ticks). |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Mirrored Run (3 s delay) | 8 | 4 | 32 | 0.53 | 15 fps | Yes |
| 2 | Mirrored Jump (3 s delay) | 8 | 4 | 32 | 0.53 | 15 fps | No |
| 3 | Mirrored Attack (3 s delay) | 8 | 2 | 16 | 0.27 | 30 fps | No |
| 4 | Dissolves when its pattern fails | 8 | 4 | 32 | 0.53 | 15 fps | No |
| | **Total** | **32** | | 112 | 1.87 | | |

## Frame lists

### 1. Mirrored Run (3 s delay) (8 frames, 32 ticks)

The Shade replays Mira's input history from 180 ticks ago; frames follow the matching Mira animation.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Cycle start | Start pose: mirrored run (3 s delay) |
| 02 | 4 | 4 | Cycle |  |
| 03 | 4 | 8 | Cycle |  |
| 04 | 4 | 12 | Cycle |  |
| 05 | 4 | 16 | Cycle | Contact pose (footstep) |
| 06 | 4 | 20 | Cycle |  |
| 07 | 4 | 24 | Cycle |  |
| 08 | 4 | 28 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Mirrored Jump (3 s delay) (8 frames, 32 ticks)

The Shade replays Mira's input history from 180 ticks ago; frames follow the matching Mira animation.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: mirrored jump (3 s delay) |
| 02 | 4 | 4 | Action |  |
| 03 | 4 | 8 | Action |  |
| 04 | 4 | 12 | Action |  |
| 05 | 4 | 16 | Action peak | Peak of the gesture |
| 06 | 4 | 20 | Action |  |
| 07 | 4 | 24 | Action |  |
| 08 | 4 | 28 | End (returns to neutral) | End pose |

### 3. Mirrored Attack (3 s delay) (8 frames, 16 ticks)

The Shade replays Mira's input history from 180 ticks ago; frames follow the matching Mira animation.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Anticipation | Start pose: mirrored attack (3 s delay) |
| 02 | 2 | 2 | Anticipation |  |
| 03 | 2 | 4 | Anticipation |  |
| 04 | 2 | 6 | ACTIVE (hitbox, strongest pose) |  |
| 05 | 2 | 8 | ACTIVE (hitbox, strongest pose) | Peak of the gesture |
| 06 | 2 | 10 | Recovery |  |
| 07 | 2 | 12 | Recovery |  |
| 08 | 2 | 14 | Recovery | End pose |

### 4. Dissolves when its pattern fails (8 frames, 32 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: dissolves when its pattern fails |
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
