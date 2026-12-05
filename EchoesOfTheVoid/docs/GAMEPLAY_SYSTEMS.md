# Gameplay Systems

Movement, echo, puzzles and speedrun systems. Combat is in `COMBAT_SYSTEMS.md`. All numbers are proposals and live in Resources.

## 1. Player movement

Mira is a `CharacterBody2D` that feels responsive and exact.

### Abilities

Horizontal movement with acceleration and deceleration, maximum speed, ground friction, variable jump height, coyote time, jump buffering, air control, controlled landing, momentum preservation, checkpoint respawn, death and reset.

Combat actions (light, heavy, dodge, parry, swap) are enabled only when `combat_enabled` is true, from Chapter IV (see `COMBAT_SYSTEMS.md`).

### `MovementConfig` (one Resource, no hardcoded numbers elsewhere)

| Field | Meaning | Proposal |
| --- | --- | --- |
| `max_speed` | Top ground speed | 6.0 tiles/s (384 px/s) |
| `acceleration` | Ground speed-up | tune |
| `deceleration` | Ground slow-down | tune |
| `jump_velocity` | Initial jump speed | peak about 3.2 tiles |
| `gravity` | Gravity strength | tune |
| `air_control` | Fraction of ground control in air | tune |
| `coyote_time` | Grace after leaving a ledge | about 6 ticks |
| `jump_buffer_time` | Early jump press window | about 6 ticks |
| `input_buffer_frames` | General input buffer | 8 |

### Quality requirements

- No jitter, no accidental double jumps, predictable collisions, consistent landing detection, no uncontrolled momentum changes.
- Keyboard and controller supported.
- Critical physics run in `_physics_process` at 60 Hz.
- **Gravity direction is a variable.** Gravity wells (M08) flip it, so movement code reads the current gravity vector and never assumes "down".
- Momentum is transferred from moving platforms (M05) and launch surfaces (M07) by documented rules.

### Player states

Idle, Run, Jump, Fall, Land, Dodge, Light attack, Heavy attack, Parry, Hurt, Dead, Cinematic. The last six after Land exist only when combat or story requires them.

## 2. Echo system

The echo is **Mira's shadow**, used from the first room to the last. It is a puzzle tool only. **It cannot attack, cannot be attacked and cannot be targeted by enemies.**

### 2.1 Recording

- Up to **6 seconds (360 physics ticks)** per recording.
- Per tick: move axis, jump pressed, jump held, interact.
- Interaction events: which puzzle object and at which tick.
- A position checkpoint every 30 ticks for **drift validation** only (never for playback).
- Never store raw positions per frame as the playback source.

### 2.2 Playback

- The recorded input feeds the **same movement code** on the same fixed tick, so the echo obeys gravity wells, momentum surfaces and platforms exactly as Mira does.
- The echo can press plates, pull levers, rotate mirrors, ride moving platforms, create temporary platforms (M06, from Chapter III) and hold remote mechanisms.
- **Weapon actions:** the echo may repeat a recorded weapon action **on puzzle objects only** (ropes, shielded crystals: M15). **Never on enemies.** Controlled by the project setting `echo_repeats_weapon_on_objects` (default true). This is an open decision (see `DESIGN_CONFLICTS.md`, item 1).
- Multiple simultaneous echoes are allowed from Chapter III. The maximum is a Resource value (open decision 3).

### 2.3 States

| State | Meaning | Visual |
| --- | --- | --- |
| Idle | No recording stored | none |
| Recording | Capturing Mira's input | Pulsing cyan marker on Mira |
| Playing | Replaying | Translucent cyan shadow, next-action marker |
| Paused | Held by a practice tool or time-stop | Frozen, dimmed |
| Blocked | Playback cannot continue (an object is in the way) | Red-violet flicker, short stutter |
| Completed | Playback finished | Fades out |
| Failed | Destroyed by a scan beam or the void edge | Dissolves into static |

Each puzzle defines its own **Blocked rule**: retry or fail.

### 2.4 What affects the echo

| Source | Effect on echo |
| --- | --- |
| Scan beam (M16) | Deletes it (state Failed) |
| Void edge | Removes it |
| Gravity wells, momentum surfaces, platforms | Same effect as on Mira |
| Enemies, bosses, enemy hitboxes, thorns | **None.** The echo ignores them and they ignore it |

### 2.5 Determinism

- Controlled physics tick, tick indices only.
- No randomness in any critical puzzle system.
- Reset and replay return everything to a known state.
- **Repeatability test:** the same recording gives the same result in at least 100 consecutive runs.

### 2.6 Visual design

Translucent duplicate of Mira in her **current costume state**, pale cyan #8FE9FF outline, about 55% opacity, subtle trailing particles, a small marker showing the next recorded action. Enemy echoes (Hollow Echoes, Shades, the Understudy) use a violet-amber outline and are never cyan.

## 3. Puzzle system

### 3.1 The five standard states

Every mechanism implements these through `PuzzleStateComponent`. **Colour is never the only cue.**

| State | Look | Extra cue |
| --- | --- | --- |
| Inactive | Dim blue-grey, no glow | Closed or lowered shape |
| Active | Steady pale cyan | Open or raised shape, rising particles |
| Blocked | Red-violet flicker | Jagged cracks, short stutter |
| Timed | Gold pulse with a countdown ring | Ring shrinks until the state ends |
| Echo-operated | Cyan ring with a doubled-arc glyph | Ring rotates while the echo holds it |

### 3.2 Mechanisms

| ID | Mechanism | Behaviour | From |
| --- | --- | --- | --- |
| M01 | Pressure plate | Active while held by Mira or an echo | I |
| M02 | Lever | Toggles; stays set | I |
| M03 | Sliding gate | Opens and closes by a linked switch | I |
| M04 | Timed gate | Opens, then closes after a visible countdown | I |
| M05 | Moving platform | Fixed rail loop; transfers momentum | I |
| M06 | Echo platform | Exists only while an echo stands on it | III |
| M07 | Launch surface | Fixed direction; preserves or redirects momentum | II |
| M08 | Gravity well zone | Down, up, left or right gravity | II |
| M09 | Rotating mirror | Rotates in 22.5-degree steps | II |
| M10 | Light emitter and receptor | Beam opens gates | II |
| M11 | Light gate | Open only while lit | II |
| M12 | Time-stop zone | Freezes moving objects for 2 s | VI |
| M13 | Loom beacon | Checkpoint | I |
| M14 | Exit door | Opens when the goal is met | I |
| M15 | Breakable crystal and cuttable rope | Weapon puzzle objects | IV |
| M16 | Scan beam | Hazard that deletes echoes | III |

Also: falling tiles, void edge, crystal thorns, and collectibles (Memory Fragment, Star-Chart, Hollow Mark, Wind Recording, Chalk Mark, Name Card, Maker Letter).

### 3.3 Puzzle architecture rules

Each puzzle has: clear input conditions, a clear output, active and inactive states, echo support where relevant, reset behaviour, visual and audio feedback, exported parameters. All moving parts run on **fixed loops**. A puzzle explains its rules visually: the player should understand why a solution succeeds or fails. Rules never depend on hidden or arbitrary conditions.

### 3.4 Multiple solutions

Every room documents at least **two valid routes**: a safe route and a fast route. The fast route usually uses a movement technique or a cleverer echo placement. Both are recorded in the room's `LevelData` for testing.

### 3.5 Boss puzzle objectives

Chapters I to III: pure puzzle bosses (no health bar). Chapters IV to VII: each phase also has a puzzle objective solved with the echo while Mira fights. See `COMBAT_SYSTEMS.md`.

## 4. Speedrun system

Speedrunning is a core feature.

### 4.1 Timers

- **Room timer:** starts at the room-start event, stops at the completion event, survives room reset rules, never resets by accident.
- **Run timer and splits:** room, chapter and full-run times.
- Cinematics and dialogue are skippable and never counted in the room timer.

### 4.2 Personal best and ghost

- Save the best time per room and the best movement path.
- The ghost is translucent, on **layer 9 with no collisions**, never activates switches, never affects puzzles, can be toggled, and uses a faint **white-blue** outline so it never looks like the cyan echo.

### 4.3 Medals (thresholds in `MedalData` Resources, never in UI scripts)

| Medal | Condition |
| --- | --- |
| Bronze, Silver, Gold | Completion time |
| Actions | Fewest jumps, records and replays |
| Memory | Optional collectible found |
| Clean | Combat rooms: no hit taken |
| Purist | Combat room cleared without a weapon (where designed) |
| Master | All combos of all weapons done in the trainer |
| Expert | Optional perfect run |

### 4.4 Practice mode

Room restart, checkpoint restart, echo-step inspection, timer display, independent room practice, skippable cinematics and dialogue.

### 4.5 Leaderboard preparation

Design deterministic replay validation: a run is the build version plus the per-tick input stream plus the room ID. Do not invent an online service and do not implement insecure submission.

## 5. Checkpoints and death

- Loom beacons (M13) are the checkpoints. A beacon sits at every room entrance.
- Hazard death (Chapters I to III): Mira has 3 hits from hazards; death returns her to the last beacon in under 1 second with all puzzle states reset.
- **The Chapter III death is not a normal death.** It is a scripted story event (see `STORY_AND_MISSIONS.md`).

## 6. Camera

Smooth follow, configurable dead zone, camera limits, room boundaries, controlled transitions, no jitter, optional look-ahead. In boss arenas the camera keeps the boss and the main puzzle mechanism in view. Details in `LEVEL_DESIGN.md`.
