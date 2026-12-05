# Architecture

Technical design of *Echoes of the Void*. Engine: **Godot 4.x stable**, language: **GDScript** (typed wherever practical), renderer: Godot 2D.

## 1. Goals

1. Modular: scenes for reusable objects, components for shared behaviour, Resources for data.
2. Deterministic: puzzles, echo replay and combat run on a fixed 60 Hz physics tick with no randomness.
3. Decoupled: independent systems talk through signals; UI never contains gameplay logic; story data is separate from presentation.
4. Maintainable: no giant scripts, no duplicated responsibilities, no extra autoloads without a written reason in this file.

## 2. Project layout

```text
EchoesOfTheVoid/
├── project.godot
├── docs/                 documentation (this folder)
├── assets/               art, audio, fonts, materials (Git LFS for large files)
├── scenes/               every .tscn
├── scripts/              every .gd, grouped by system
├── resources/            every .tres: data instances
├── tests/                unit, integration, gameplay
├── tools/development/    editor and build helper tools
├── addons/               third-party plugins (only with a written reason)
└── .github/workflows/    continuous integration
```

Folders are added when their milestone starts. If this layout changes, record the change and the reason in the "Layout changes" log at the end of this file.

### Scene folders

| Folder | Contents |
| --- | --- |
| `scenes/main/` | Boot scene, main scene, scene root |
| `scenes/player/` | `mira.tscn` and its `components/` |
| `scenes/echo/` | Echo body, echo visuals, echo marker |
| `scenes/enemies/` | One scene per enemy type |
| `scenes/bosses/` | One scene per boss, plus arena pieces |
| `scenes/weapons/` | Weapon visuals and hitbox scenes |
| `scenes/interactables/` | Levers, beacons, doors, collectibles |
| `scenes/hazards/` | Void edge, thorns, scan beams |
| `scenes/platforms/` | Moving, falling and echo platforms |
| `scenes/puzzles/` | Reusable puzzle assemblies (plate plus gate, mirror chain) |
| `scenes/environments/` | World kits and backgrounds |
| `scenes/levels/chapter_01` to `chapter_07`, `hub/` | Rooms, one scene per room |
| `scenes/ui/` | `hud`, `menus`, `dialogue`, `pause`, `results`, `level_map` |
| `scenes/cinematics/` | One scene per cinematic |

### Script folders

`autoload`, `player`, `echo`, `movement`, `combat`, `weapons`, `enemies`, `bosses`, `puzzles`, `physics`, `missions`, `dialogue`, `cinematics`, `ui`, `audio`, `utilities`.

One script per responsibility. A script longer than about 300 lines is a signal to split it.

## 3. Autoloads

Exactly six. Each one has a single focus.

| Autoload | Responsibility | Must not |
| --- | --- | --- |
| `GameManager` | Game state machine (boot, menu, playing, paused, cinematic, results), current chapter and mission, `combat_enabled` flag, pause | Contain puzzle or combat logic |
| `SceneManager` | Scene transitions, loading screens, safe scene changes, room reload | Decide what to load (callers decide) |
| `SaveManager` | Read and write the save file, settings, checkpoints, best times, flags, versioning, validation | Hold live scene objects |
| `AudioManager` | Music layers, SFX playback, buses, volumes, ducking | Know about gameplay rules |
| `RunManager` | Room timer, run timer, splits, personal bests, medals, statistics | Draw UI |
| `EventManager` | Global signals that have no better owner (mission completed, chapter changed, ending chosen) | Become a dumping ground; prefer direct signals between neighbours |

Adding a seventh autoload requires a written justification here and a review. **Combat is not an autoload.** It is built from components and Resources.

### Autoload start-up order

`EventManager`, `SaveManager`, `GameManager`, `AudioManager`, `SceneManager`, `RunManager`. Events first because everything emits to it; the save file is read before game state is initialised.

## 4. Reusable components

Components are small scenes or nodes attached to a parent. They expose exported parameters and signals, and they never reach into unrelated parents.

| Component | Purpose | Signals (proposal) |
| --- | --- | --- |
| `HealthComponent` | Health value, damage intake, invulnerability windows | `health_changed`, `died` |
| `HitboxComponent` | Deals damage; owns hitbox shapes per frame; knows its layer and mask | `hit_landed` |
| `HurtboxComponent` | Receives damage and applies knockback and hitstop | `hurt` |
| `WeaponController` | Equips, swaps and fires weapon data on the fixed tick | `weapon_changed`, `attack_started` |
| `ComboController` | Parses buffered input against `ComboData`; owns the 8-frame buffer | `combo_started`, `combo_completed` |
| `ParryController` | Parry window, counter reward | `parry_succeeded`, `parry_failed` |
| `EnemyStateMachine` | Deterministic enemy states and fixed loops | `state_changed` |
| `BossPhaseController` | Phases, transitions, puzzle objectives, stagger bars, reset | `phase_changed`, `boss_defeated` |
| `EchoRecorder` | Records per-tick input and interaction events | `recording_started`, `recording_stopped` |
| `EchoPlayback` | Replays a recording through the same movement code | `playback_state_changed` |
| `PuzzleStateComponent` | The five standard states for every mechanism | `state_changed` |

## 5. Data-driven content

Anything a designer might tune is a **Resource**, not a constant in a script. See `DATA_SCHEMAS.md` for every field.

| Resource | Folder |
| --- | --- |
| `MovementConfig` | `resources/settings/` |
| `WeaponData`, `ComboData` | `resources/weapons/`, `resources/combos/` |
| `EnemyData`, `BossData` | `resources/enemies/`, `resources/bosses/` |
| `MissionData` | `resources/missions/` |
| `LevelData` (room metadata, par times, medal thresholds) | `resources/levels/` |
| `DialogueData` | `resources/dialogues/` |
| `CollectibleData` | `resources/collectibles/` |
| `MedalData` | `resources/medals/` |

## 6. Collision layers (contract)

| Layer | Name | Contents |
| --- | --- | --- |
| 1 | World | Terrain, walls |
| 2 | Player | Mira |
| 3 | Echo | Mira's shadow echo |
| 4 | Enemy | Enemies and bosses |
| 5 | Player hitbox | Mira's weapon hitboxes |
| 6 | Enemy hitbox | Enemy attack hitboxes |
| 7 | Puzzle objects | Plates, gates, platforms, mirrors |
| 8 | Hazards | Void edge, thorns, scan beams |
| 9 | Ghost | Personal-best ghost, **no collisions at all** |

### Masks

| Body or area | Layer | Mask |
| --- | --- | --- |
| Mira | 2 | 1, 7, 8 |
| Echo | 3 | 1, 7, 8 (scan beams and void edge only on layer 8; no other hazards) |
| Enemy body | 4 | 1 |
| Player hitbox | 5 | 4 (enemies), 7 (puzzle objects that accept weapons: M15) |
| Enemy hitbox | 6 | 2 only. **Never 3.** |
| Puzzle object sensors | 7 | 2 and 3 (Mira and echo both trigger plates) |
| Hazards | 8 | 2 and 3 only where the hazard is designed to affect that body |
| Ghost | 9 | none (layer and mask empty) |

### The echo rule (contract)

The echo has **no hitbox**. Enemy hitboxes never mask layer 3. Enemy AI never targets layer 3. No code path may call damage, knockback or stagger on the echo, or accept damage from it. Automated tests prove this (see `TESTING.md`). Any change to layers or masks must keep these tests green.

## 7. Signals and communication

- A node talks **up** with signals and **down** with direct calls or exported references.
- Siblings communicate through their shared parent or through `EventManager` when no parent is suitable.
- Never use `get_node` with long absolute paths across systems; export a reference or use groups.
- Signal names are past-tense or state words (`door_opened`, `state_changed`).
- Every signal that crosses a system boundary is listed in the table in section 9.

## 8. Determinism rules

1. All gameplay logic that affects puzzles, echo replay or combat runs in `_physics_process` at 60 Hz.
2. Store and compare **tick indices**, never render-frame time or wall-clock time.
3. No `randf`, `randi` or shuffles in gameplay. Cosmetic particles may be random but must not change any state.
4. No `RigidBody2D` for movement, echo replay, platforms or enemies. Use `CharacterBody2D`, `AnimatableBody2D` or kinematic code driven by the fixed tick.
5. Moving parts follow fixed loops defined in Resources (period, phase offset), so state is a pure function of the tick.
6. Floating-point determinism across different hardware is limited. The project guarantees repeatability on the same build and platform, and documents that limit for leaderboard use.
7. Reset returns everything to a known state: positions, velocities, puzzle states, timers.

## 9. Cross-system signals (starting list)

| Signal | Emitter | Listeners |
| --- | --- | --- |
| `room_started` | Room scene | `RunManager`, HUD, `AudioManager` |
| `room_completed` | Exit door (M14) | `RunManager`, results screen, `SaveManager`, mission system |
| `checkpoint_reached` | Loom beacon (M13) | `SaveManager`, HUD |
| `echo_state_changed` | `EchoRecorder`, `EchoPlayback` | HUD, `AudioManager`, puzzle objects |
| `puzzle_state_changed` | `PuzzleStateComponent` | linked mechanisms, audio, VFX |
| `mission_completed` | Mission system | `EventManager`, `SaveManager`, level map |
| `combat_enabled_changed` | `GameManager` | HUD, player scene, input map |
| `boss_phase_changed` | `BossPhaseController` | HUD, camera, `AudioManager`, cinematics |
| `ending_chosen` | Final choice screen | `GameManager`, `SaveManager`, cinematics |

## 10. Scene and file naming

| Kind | Rule | Example |
| --- | --- | --- |
| Scene files | `snake_case.tscn` | `pressure_plate.tscn` |
| Scripts | `snake_case.gd`, same name as the scene when paired | `pressure_plate.gd` |
| Classes | `PascalCase` via `class_name` | `PressurePlate` |
| Resources | `snake_case.tres` with a type prefix where helpful | `weapon_lantern_knife.tres` |
| Level scenes | `c<chapter>_r<room>_<slug>.tscn` | `c1_r04_say_it_once.tscn` |
| Signals | past-tense verbs | `door_opened` |
| Constants | `UPPER_SNAKE_CASE` | `ECHO_MAX_TICKS` |

Art and audio naming is defined in `ART_GUIDELINES.md` and `AUDIO_GUIDELINES.md`.

## 11. Performance budget

| Item | Budget (proposal) |
| --- | --- |
| Frame rate | 60 FPS on typical PC hardware |
| Physics bodies in a standard room | Under 150 |
| Simultaneous enemies in combat rooms | Under 8 |
| Simultaneous echoes | Defined by a Resource (open decision 3, `DESIGN_CONFLICTS.md`) |
| Per-frame allocations in hot loops | None; reuse buffers |

Profile before optimising. Record findings in `CHANGELOG.md`.

## 12. Error handling

- Missing or corrupt save file: load defaults, keep the bad file as a backup, show a calm message, never crash.
- Missing Resource: log the path and fall back to a marked placeholder.
- Invalid scene reference: caught by headless validation in CI.

## 13. Layout changes log

| Date | Change | Reason |
| --- | --- | --- |
| (none yet) | | |
