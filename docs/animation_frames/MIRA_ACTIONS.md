# Mira Solenne: Puzzle, Echo and Reaction Actions: Animation Frame List

Frame list for **Mira Solenne: Puzzle, Echo and Reaction Actions** (Player character). Part of the animation frame set in `docs/animation_frames/`. All values are proposals.

## Overview

| Item | Value |
| --- | --- |
| Canvas per frame | 256 x 256 px, transparent PNG, feet or base on a fixed ground line |
| Animations | 10 |
| Total frames | **82** per costume or palette |
| Total ticks (all animations once) | 286 (4.77 s) |
| Facing | Drawn facing right; mirrored in game |
| Naming | `G<group>_MIRA_<animation>_<frame>.png`, two-digit frames |
| Look | Mira: cream, muted blue, leather brown; echo effects are pale cyan. |
| Notes | Costumes A, B, C. Frames for walking, running, jumping and landing are in `MIRA_MOVEMENT_FRAMES.md`. Weapon attack frames are a separate list. |

Timing follows `ART_GUIDELINES.md` section 11: each frame holds a **whole number of physics ticks** (60 per second). Attack and telegraph windups use the 2-tick grid (30 fps); loops use 4 to 8 ticks; slow transitions use 3 to 4 ticks. Frame-data sums (startup, active, recovery, telegraph) must match `EnemyData` or `WeaponData`; the tests in `TESTING.md` check this.

## Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Effective rate | Loop |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Record (echo) | 10 | 3 | 30 | 0.50 | 20 fps | No |
| 2 | Replay (echo summon) | 6 | 3 | 18 | 0.30 | 20 fps | No |
| 3 | Interact (switch or lever) | 6 | 3 | 18 | 0.30 | 20 fps | No |
| 4 | Rotate mirror | 8 | 4 | 32 | 0.53 | 15 fps | No |
| 5 | Hurt | 4 | 3 | 12 | 0.20 | 20 fps | No |
| 6 | Death (Chapter III) | 14 | 4 | 56 | 0.93 | 15 fps | No |
| 7 | Revive (Chapter IV) | 16 | 5 | 80 | 1.33 | 12 fps | No |
| 8 | Dodge | 6 | 2 | 12 | 0.20 | 30 fps | No |
| 9 | Parry | 6 | 2, 2, 3, 3, 2, 4 | 16 | 0.27 | mixed (per-frame holds) | No |
| 10 | Weapon swap | 6 | 2 | 12 | 0.20 | 30 fps | No |
| | **Total** | **82** | | 286 | 4.77 | | |

## Frame lists

### 1. Record (echo) (10 frames, 30 ticks)

Recording starts on the tick of the input; these frames are cosmetic and never delay it.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Raise wrist | Start pose: record (echo) |
| 02 | 3 | 3 | Raise wrist |  |
| 03 | 3 | 6 | Raise wrist |  |
| 04 | 3 | 9 | Crystal flares |  |
| 05 | 3 | 12 | Crystal flares |  |
| 06 | 3 | 15 | Crystal flares | Peak of the gesture |
| 07 | 3 | 18 | Cyan ring spreads |  |
| 08 | 3 | 21 | Cyan ring spreads |  |
| 09 | 3 | 24 | Cyan ring spreads |  |
| 10 | 3 | 27 | Settle | End pose |

### 2. Replay (echo summon) (6 frames, 18 ticks)

Playback starts on the tick of the input.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Wrist flick | Start pose: replay (echo summon) |
| 02 | 3 | 3 | Wrist flick |  |
| 03 | 3 | 6 | Afterimage steps out |  |
| 04 | 3 | 9 | Afterimage steps out | Peak of the gesture |
| 05 | 3 | 12 | Afterimage steps out |  |
| 06 | 3 | 15 | Echo appears | End pose |

### 3. Interact (switch or lever) (6 frames, 18 ticks)

The interaction event fires on frame 03 (the press).

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Reach | Start pose: interact (switch or lever) |
| 02 | 3 | 3 | Reach |  |
| 03 | 3 | 6 | Press |  |
| 04 | 3 | 9 | Press | Peak of the gesture |
| 05 | 3 | 12 | Glance at the mechanism |  |
| 06 | 3 | 15 | Return | End pose |

### 4. Rotate mirror (8 frames, 32 ticks)

Mirror turns 22.5 degrees on frame 04; the beam updates on frame 05.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Hands on frame | Start pose: rotate mirror |
| 02 | 4 | 4 | Hands on frame |  |
| 03 | 4 | 8 | Pull |  |
| 04 | 4 | 12 | Pull |  |
| 05 | 4 | 16 | Pull | Peak of the gesture |
| 06 | 4 | 20 | Light flash |  |
| 07 | 4 | 24 | Light flash |  |
| 08 | 4 | 28 | Release | End pose |

### 5. Hurt (4 frames, 12 ticks)

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 3 | 0 | Impact | Start pose: hurt |
| 02 | 3 | 3 | Recoil |  |
| 03 | 3 | 6 | Recoil | Maximum recoil |
| 04 | 3 | 9 | Recovery | End pose |

### 6. Death (Chapter III) (14 frames, 56 ticks)

Scripted story event, not a normal death (see `STORY_AND_MISSIONS.md`).

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 4 | 0 | Start | Start pose: death (chapter iii) |
| 02 | 4 | 4 | Slow collapse |  |
| 03 | 4 | 8 | Slow collapse |  |
| 04 | 4 | 12 | Slow collapse |  |
| 05 | 4 | 16 | Slow collapse |  |
| 06 | 4 | 20 | Slow collapse |  |
| 07 | 4 | 24 | Slow collapse |  |
| 08 | 4 | 28 | Slow collapse | Midpoint of the collapse |
| 09 | 4 | 32 | Slow collapse |  |
| 10 | 4 | 36 | Crystal dims |  |
| 11 | 4 | 40 | Crystal dims |  |
| 12 | 4 | 44 | Crystal dims |  |
| 13 | 4 | 48 | Cyan wisp rises |  |
| 14 | 4 | 52 | Gone | End pose |

### 7. Revive (Chapter IV) (16 frames, 80 ticks)

Scripted story event: weapon list is empty on completion.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 5 | 0 | Violet-cyan dust gathers | Start pose: revive (chapter iv) |
| 02 | 5 | 5 | Violet-cyan dust gathers |  |
| 03 | 5 | 10 | Violet-cyan dust gathers |  |
| 04 | 5 | 15 | Violet-cyan dust gathers |  |
| 05 | 5 | 20 | Violet-cyan dust gathers |  |
| 06 | 5 | 25 | Crystal relights |  |
| 07 | 5 | 30 | Crystal relights |  |
| 08 | 5 | 35 | Crystal relights |  |
| 09 | 5 | 40 | Crystal relights | Peak of the gesture |
| 10 | 5 | 45 | Rises on one knee |  |
| 11 | 5 | 50 | Rises on one knee |  |
| 12 | 5 | 55 | Rises on one knee |  |
| 13 | 5 | 60 | Rises on one knee |  |
| 14 | 5 | 65 | Empty hands visible |  |
| 15 | 5 | 70 | Empty hands visible |  |
| 16 | 5 | 75 | Ready | End pose |

### 8. Dodge (6 frames, 12 ticks)

Holds sum to 12 ticks = the 12 invulnerable frames of the dodge. Distance 2.0 tiles.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Low step | Start pose: dodge |
| 02 | 2 | 2 | Low step |  |
| 03 | 2 | 4 | Cloak snap |  |
| 04 | 2 | 6 | Cloak snap | Peak of the gesture |
| 05 | 2 | 8 | Cyan streak |  |
| 06 | 2 | 10 | Recover | End pose |

### 9. Parry (6 frames, 16 ticks)

Frames 02 to 04 sum to 8 ticks = the 8-frame parry window.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Brace | Start pose: parry |
| 02 | 2 | 2 | Window opens |  |
| 03 | 3 | 4 | Window (8 ticks) |  |
| 04 | 3 | 7 | Window (8 ticks) | Peak of the gesture |
| 05 | 2 | 10 | Spark ring on contact |  |
| 06 | 4 | 12 | Counter-ready pose | End pose |

### 10. Weapon swap (6 frames, 12 ticks)

12 ticks total.

| Frame | Hold (ticks) | Starts at tick | Phase | Pose notes |
| --- | --- | --- | --- | --- |
| 01 | 2 | 0 | Hand sweep | Start pose: weapon swap |
| 02 | 2 | 2 | Hand sweep |  |
| 03 | 2 | 4 | New weapon flashes in |  |
| 04 | 2 | 6 | New weapon flashes in | Peak of the gesture |
| 05 | 2 | 8 | New weapon flashes in |  |
| 06 | 2 | 10 | Ready | End pose |

## Drawing and data notes

- Pose notes are filled for the key frames (first, peak, last). The in-between poses are drawn from the source description in the character prompt book (`docs/source/echoes_of_the_void_character_prompts.md`) and cleaned in Aseprite or Spine.
- Generate 6 to 8 AI key poses per animation with the prompts in the prompt book, then clean and in-between them to reach the frame counts above.
- Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`) with frames, holds, loop flag, hit frame index and events.
- Animation advances on the physics tick, never wall-clock time, and never locks gameplay logic.

