# Kesh Odrin: Animation Frame List

Frame list for **Kesh Odrin** (Side character). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 256 x 256 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 6 |
| Total frames | **48** per costume or palette |
| Total ticks (all animations once) | 240 (4.00 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_KESH_<animation>_<frame>.png`, two-digit frames |
| Look | Friendly colour rule: warm cream, muted gold and leather tones. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Idle leans on the skiff rail | 8 | 8 | 64 | 1.07 | 7.5 fps | Yes |
| 2 | Steering the wheel | 8 | 8 | 64 | 1.07 | 7.5 fps | Yes |
| 3 | Painting the hull | 10 | 5 | 50 | 0.83 | 12 fps | No |
| 4 | Sarcastic shrug | 6 | 5 | 30 | 0.50 | 12 fps | No |
| 5 | Forge hammering | 10 | 2 | 20 | 0.33 | 30 fps | No |
| 6 | Skiff dive in the cinematic | 6 | 2 | 12 | 0.20 | 30 fps | No |
| | **Total** | **48** | | 240 | 4.00 | | |

## Frame lists

### 1. Idle leans on the skiff rail (8 frames, 64 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: idle leans on the skiff rail |
| 02 | 8 | 8 | Cycle |  |
| 03 | 8 | 16 | Cycle |  |
| 04 | 8 | 24 | Cycle |  |
| 05 | 8 | 32 | Cycle | Mid-cycle pose |
| 06 | 8 | 40 | Cycle |  |
| 07 | 8 | 48 | Cycle |  |
| 08 | 8 | 56 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Steering the wheel (8 frames, 64 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: steering the wheel |
| 02 | 8 | 8 | Cycle |  |
| 03 | 8 | 16 | Cycle |  |
| 04 | 8 | 24 | Cycle |  |
| 05 | 8 | 32 | Cycle | Mid-cycle pose |
| 06 | 8 | 40 | Cycle |  |
| 07 | 8 | 48 | Cycle |  |
| 08 | 8 | 56 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 3. Painting the hull (10 frames, 50 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: painting the hull |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action |  |
| 06 | 5 | 25 | Action peak | Peak of the gesture |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | Action |  |
| 09 | 5 | 40 | Action |  |
| 10 | 5 | 45 | End (returns to neutral) | End pose |

### 4. Sarcastic shrug (6 frames, 30 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: sarcastic shrug |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action peak | Peak of the gesture |
| 05 | 5 | 20 | Action |  |
| 06 | 5 | 25 | End (returns to neutral) | End pose |

### 5. Forge hammering (10 frames, 20 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Anticipation | Start pose: forge hammering |
| 02 | 2 | 2 | Anticipation |  |
| 03 | 2 | 4 | Anticipation |  |
| 04 | 2 | 6 | Anticipation |  |
| 05 | 2 | 8 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 06 | 2 | 10 | ACTIVE (hitbox, strongest pose) |  |
| 07 | 2 | 12 | Recovery |  |
| 08 | 2 | 14 | Recovery |  |
| 09 | 2 | 16 | Recovery |  |
| 10 | 2 | 18 | Recovery | End pose |

### 6. Skiff dive in the cinematic (6 frames, 12 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Anticipation | Start pose: skiff dive in the cinematic |
| 02 | 2 | 2 | Anticipation |  |
| 03 | 2 | 4 | ACTIVE (hitbox, strongest pose) | Strongest pose: the frame carrying the hitbox |
| 04 | 2 | 6 | Recovery |  |
| 05 | 2 | 8 | Recovery |  |
| 06 | 2 | 10 | Recovery | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.

