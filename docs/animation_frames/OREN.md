# Master Oren Vael: Animation Frame List

Frame list for **Master Oren Vael** (Side character). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 256 x 256 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 6 |
| Total frames | **54** per costume or palette |
| Total ticks (all animations once) | 290 (4.83 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_OREN_<animation>_<frame>.png`, two-digit frames |
| Look | Friendly colour rule: warm cream, muted gold and leather tones. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Idle leans on the staff, adjusts spectacles | 10 | 8 | 80 | 1.33 | 7.5 fps | Yes |
| 2 | Walk with a careful limp | 8 | 5 | 40 | 0.67 | 12 fps | Yes |
| 3 | Talk gesture, tapping a chart | 8 | 5 | 40 | 0.67 | 12 fps | No |
| 4 | Write/draw a route with a pen | 10 | 5 | 50 | 0.83 | 12 fps | No |
| 5 | Worried, holds the speaking-glass to his ear | 8 | 5 | 40 | 0.67 | 12 fps | No |
| 6 | Collapse of relief when Mira returns | 10 | 4 | 40 | 0.67 | 15 fps | No |
| | **Total** | **54** | | 290 | 4.83 | | |

## Frame lists

### 1. Idle leans on the staff, adjusts spectacles (10 frames, 80 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: idle leans on the staff, adjusts spectacles |
| 02 | 8 | 8 | Cycle |  |
| 03 | 8 | 16 | Cycle |  |
| 04 | 8 | 24 | Cycle |  |
| 05 | 8 | 32 | Cycle |  |
| 06 | 8 | 40 | Cycle | Mid-cycle pose |
| 07 | 8 | 48 | Cycle |  |
| 08 | 8 | 56 | Cycle |  |
| 09 | 8 | 64 | Cycle |  |
| 10 | 8 | 72 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Walk with a careful limp (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Cycle start | Start pose: walk with a careful limp |
| 02 | 5 | 5 | Cycle |  |
| 03 | 5 | 10 | Cycle |  |
| 04 | 5 | 15 | Cycle |  |
| 05 | 5 | 20 | Cycle | Contact pose (footstep) |
| 06 | 5 | 25 | Cycle |  |
| 07 | 5 | 30 | Cycle |  |
| 08 | 5 | 35 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 3. Talk gesture, tapping a chart (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: talk gesture, tapping a chart |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action peak | Peak of the gesture |
| 06 | 5 | 25 | Action |  |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | End (returns to neutral) | End pose |

### 4. Write/draw a route with a pen (10 frames, 50 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: write/draw a route with a pen |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action |  |
| 06 | 5 | 25 | Action peak | Peak of the gesture |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | Action |  |
| 09 | 5 | 40 | Action |  |
| 10 | 5 | 45 | End (returns to neutral) | End pose |

### 5. Worried, holds the speaking-glass to his ear (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: worried, holds the speaking-glass to his ear |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action peak | Peak of the gesture |
| 06 | 5 | 25 | Action |  |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | End (returns to neutral) | End pose |

### 6. Collapse of relief when Mira returns (10 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: collapse of relief when mira returns |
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

