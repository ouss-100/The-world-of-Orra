# Brannoch: Animation Frame List

Frame list for **Brannoch** (Side character). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 320 x 320 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 5 |
| Total frames | **40** per costume or palette |
| Total ticks (all animations once) | 216 (3.60 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_BRANNOCH_<animation>_<frame>.png`, two-digit frames |
| Look | Friendly colour rule: warm cream, muted gold and leather tones. |
| Notes | Large character: bigger canvas. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Idle with hook planted | 8 | 8 | 64 | 1.07 | 7.5 fps | Yes |
| 2 | Pruning swing | 8 | 4 | 32 | 0.53 | 15 fps | Yes |
| 3 | Walks heavily | 8 | 5 | 40 | 0.67 | 12 fps | Yes |
| 4 | Kneels by the fig sapling | 10 | 5 | 50 | 0.83 | 12 fps | No |
| 5 | Lowers the hook in trust | 6 | 5 | 30 | 0.50 | 12 fps | No |
| | **Total** | **40** | | 216 | 3.60 | | |

## Frame lists

### 1. Idle with hook planted (8 frames, 64 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 8 | 0 | Cycle start | Start pose: idle with hook planted |
| 02 | 8 | 8 | Cycle |  |
| 03 | 8 | 16 | Cycle |  |
| 04 | 8 | 24 | Cycle |  |
| 05 | 8 | 32 | Cycle | Mid-cycle pose |
| 06 | 8 | 40 | Cycle |  |
| 07 | 8 | 48 | Cycle |  |
| 08 | 8 | 56 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 2. Pruning swing (8 frames, 32 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Cycle start | Start pose: pruning swing |
| 02 | 4 | 4 | Cycle |  |
| 03 | 4 | 8 | Cycle |  |
| 04 | 4 | 12 | Cycle |  |
| 05 | 4 | 16 | Cycle | Contact pose (footstep) |
| 06 | 4 | 20 | Cycle |  |
| 07 | 4 | 24 | Cycle |  |
| 08 | 4 | 28 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 3. Walks heavily (8 frames, 40 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Cycle start | Start pose: walks heavily |
| 02 | 5 | 5 | Cycle |  |
| 03 | 5 | 10 | Cycle |  |
| 04 | 5 | 15 | Cycle |  |
| 05 | 5 | 20 | Cycle | Contact pose (footstep) |
| 06 | 5 | 25 | Cycle |  |
| 07 | 5 | 30 | Cycle |  |
| 08 | 5 | 35 | Cycle end (leads into frame 01) | End pose (cycle returns to frame 01) |

### 4. Kneels by the fig sapling (10 frames, 50 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: kneels by the fig sapling |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action |  |
| 05 | 5 | 20 | Action |  |
| 06 | 5 | 25 | Action peak | Peak of the gesture |
| 07 | 5 | 30 | Action |  |
| 08 | 5 | 35 | Action |  |
| 09 | 5 | 40 | Action |  |
| 10 | 5 | 45 | End (returns to neutral) | End pose |

### 5. Lowers the hook in trust (6 frames, 30 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Start | Start pose: lowers the hook in trust |
| 02 | 5 | 5 | Action |  |
| 03 | 5 | 10 | Action |  |
| 04 | 5 | 15 | Action peak | Peak of the gesture |
| 05 | 5 | 20 | Action |  |
| 06 | 5 | 25 | End (returns to neutral) | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.

