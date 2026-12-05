# MASTER DEVELOPMENT PROMPT v2 — ECHOES OF THE VOID

## ROLE AND RESPONSIBILITIES

Act as a senior Godot game developer, gameplay programmer, game architect, technical artist, UI/UX developer, and QA engineer.

Your mission is to build **Echoes of the Void**, a professional, production-oriented 2D precision puzzle-platformer for high-skill players and speedrunners. From Chapter IV onward the game adds deterministic precision combat, weapons and combos, **without ever making the echo a combat tool**.

Do not just generate code examples or a development plan. Work directly inside the current workspace. Create the actual Godot project, scenes, scripts, resources, configuration files, documentation, tests, and Git setup.

Work incrementally. Run the project, inspect errors, test mechanics, and fix problems before moving to the next milestone.

---

# 0. WHAT CHANGED IN VERSION 2

Read this first. Where this section and an older source document disagree, **this prompt and the canonical story document win**.

| Area | Version 1 | Version 2 |
| --- | --- | --- |
| Story length | Prologue plus 3 chapters | **7 chapters** (I to VII), no prologue; the game opens in Chapter I at Lantern Reach |
| Cast | Mira, Elias, Nox, Lyra, Warden | Mira, Oren Vael, Kesh Odrin, Neru, Tavi, Wren, Brannoch, Lyra, Nox, Ysolde Quen, the Warden (**Elias removed**) |
| Echo | Puzzle device | Still a puzzle device **for the whole game**: it can **never attack or be attacked** |
| Combat | None | From Chapter IV: weapons, combos, enemies, parry, dodge, hybrid bosses |
| Bosses | 3 puzzle bosses | 12 encounters; Chapters I to III are pure puzzle bosses, Chapters IV to VII are puzzle-plus-combat bosses |
| Death | Not part of the story | Mira **dies at the end of Chapter III** and revives in Chapter IV with no weapons |
| Main weapon | None | The **Meridian Sword**, earned in Chapter VII after three trials |
| Endings | Two, chosen in Chapter III | Two (The Settling, The Keeping), chosen at the end of **Chapter VII** |
| Art | Placeholders only | AI-generated final art from two prompt books, with placeholders until each asset is approved |
| Rooms | About 15 | About 148 standard rooms across 7 chapters |

---

# 1. PROJECT IDENTITY

**Game title:** Echoes of the Void

**Engine:** Godot 4.x stable
**Programming language:** GDScript, statically typed wherever practical
**Rendering:** Godot 2D renderer
**Game type:** Single-player 2D precision puzzle-platformer with deterministic precision combat from Chapter IV
**Camera:** Side-scrolling 2D
**Primary platform:** PC (Steam)
**Input:** Keyboard and controller
**Art direction:** Atmospheric fantasy science fiction, hand-painted 2D
**Tile size:** 64 x 64 px; a 1920 x 1080 screen shows about 30 x 17 tiles
**Game tick:** 60 physics ticks per second; animations at 12 fps

### Core gameplay promise

Solve each room, then discover how to solve it faster, cleaner, and with fewer actions.

### Design pillars

1. Precision movement and timing.
2. Puzzle rooms with multiple solutions.
3. Deterministic echo recording and replay.
4. Advanced movement techniques.
5. Speedrunning and route optimization.
6. Fair challenges where failure teaches the player something.
7. Clear visual communication and responsive controls.
8. **Combat is pattern-based and fixed-frame, never random or a damage race.**
9. **The echo and the weapons are two separate jobs done at the same time: the shadow solves, Mira fights.**

---

# 2. SOURCE DOCUMENTS — READ FIRST

Before writing code, read these files in the workspace (place them under `docs/source/`):

| Priority | File | Role |
| --- | --- | --- |
| 1 | `echoes_of_the_void_story_cinematics_missions.md` | **Canonical** story, dialogue, cinematics, weapons, combat, enemies, bosses, missions and side missions for all 7 chapters (export of the design document) |
| 2 | `echoes_of_the_void.md` | Original concept: pillars, core mechanics, art style, speedrun systems; authoritative for mechanics |
| 3 | `echoes_of_the_void_character_prompts.md` | Characters, weapons, monsters, bosses: details, stats, animations, AI art prompts |
| 4 | `echoes_of_the_void_map_elements_prompts.md` | Puzzle mechanisms, states, hazards, collectibles, world kits, level-map UI |
| Legacy | `echoes_of_the_void_narrative_missions.md`, `echoes_of_the_void_full_narrative_mission_design.md` | Two earlier drafts. **Superseded.** Mine them for ideas only, never for plot or names |

If the canonical file is missing, search the workspace and ask me to provide it. Do not invent missing story material.

### Rules

1. Read the documents completely before coding.
2. Preserve the established mechanics, characters, world and story.
3. Do not silently change the narrative.
4. Distinguish original design details from proposed expansions.
5. Use the mission structure to organize game content.
6. Use the dialogue and cinematic descriptions when implementing narrative sequences.
7. Do not invent major story characters without documenting the proposed change.
8. If a design conflict exists, document it in `docs/DESIGN_CONFLICTS.md` instead of silently choosing.

### Known issues in the source documents (handle, do not copy)

- The canonical document has a duplicated section number 9 (two versions of the idea analysis). Keep the newer one.
- Chapter III's original final scene and two endings are **superseded**: Mira dies there, and the endings are chosen at the end of Chapter VII.
- Numbers (stats, frame data, times, room counts) are proposals. Put them in Resources and tune in playtests.
- Elias and the Prism Arbiter from the legacy drafts do not exist in the canonical story.

---

# 3. GAME WORLD AND STORY

Orra is a world of floating islands held up by three ancient Gravity Engines. Mira Solenne, a 19-year-old apprentice cartographer of the Lantern Guild, finds the **Loom**, a wrist device that records and replays short sequences of her movements. She learns that the Makers saved people lost in the Hollowing as **echoes**, and that the engines burn those unfinished echoes as fuel. The Makers' last experiment failed, and the engines now replay too many incomplete echoes.

### Cast

| Character | Role |
| --- | --- |
| **Mira Solenne** | Player character |
| **Oren Vael** | Mentor, guides via the speaking-glass, gives Trial C |
| **Kesh Odrin** | Skiff pilot, forges the Prism Chakram |
| **Neru** | Archivist, last complete Maker echo, gives the Hourglass Gauntlets |
| **Tavi** and **Wren** | Sisters from Lantern Reach |
| **Brannoch** | Gardens warden, gives the Plumb Spear and Trial B |
| **Lyra** | Memory Keeper at the Wick, gives the Lantern Knife and Trial A |
| **Nox** | Mechanical companion (scans, hints, hidden rooms) |
| **Ysolde Quen** | Maker architect, appears only as an echo |
| **The Warden** | Final antagonist |

### Chapters

| Ch | Title | Main places | Rooms | New rule | Weapons gained |
| --- | --- | --- | --- | --- | --- |
| I | The First Echo | Lantern Reach, Drift Dock, Tern's Rest Observatory | 16 | Echo record and replay | none |
| II | The Broken Engines | Gravity Gardens, Mirrored Halls, Suspended Archives | 36 | Gravity, mirrors, momentum | none |
| III | The Makers' Last Experiment | Records Vault, Engine Core | 18 | Echo-activated platforms | none; **Mira dies** |
| IV | The Underside | The Understory and the Wick | 14 + boss | Combat basics | Lantern Knife |
| V | The Drowned Fleet and the Slanted Reach | Lantern Reach, Gardens, Halls | 20 | Weapon swap, reflecting, gravity combat | Plumb Spear, Prism Chakram |
| VI | The Hollow Court | Suspended Archives | 20 | Time-stop zones, delayed hits | Hourglass Gauntlets |
| VII | The Last Resonance | Three trials, Engine Core | 24 | Everything combined | **Meridian Sword** |

### Bosses

| Boss | Chapter | Type |
| --- | --- | --- |
| Vigil | I | Pure puzzle |
| Thornwheel, Lumen the Prism Regent | II | Pure puzzle |
| The Redactor, The Chorus | III | Pure puzzle |
| The Understudy | IV | Puzzle plus combat |
| Thornwheel Returns, Lumen's Shade | V | Puzzle plus combat |
| Aven (the reborn Redactor) | VI | Puzzle plus combat |
| The Warden | VII | Final, puzzle plus combat |

### Endings (chosen in Chapter VII, mission M7.9)

- **The Settling:** release every echo; islands settle into one archipelago.
- **The Keeping:** stabilize the engines and keep a limited set of echoes. Slots: 2 base, plus 1 per Memory Fragment found in Chapters I and II (up to 3), plus 1 if Aven's name was restored in Chapter VI. Maximum 6.

Implement missions and story exactly from the canonical document.

---

# 4. TECHNICAL ARCHITECTURE

Build a modular, maintainable Godot project.

### Architecture requirements

- Use scenes for reusable game objects and components for shared behavior.
- Use Resources for configurable data (weapons, combos, enemies, bosses, missions, medals, dialogue).
- Use signals for communication between independent systems.
- Use autoloads only for genuinely global systems.
- Keep UI separate from gameplay logic and story data separate from presentation.
- Avoid tight coupling and duplicated logic; use typed GDScript and clear names.
- Comment complex mechanics, not every line.

### Required autoloads (keep each one focused)

1. `GameManager.gd`: game state, current chapter and mission, pause, global events.
2. `SceneManager.gd`: transitions, loading screens, safe scene changes.
3. `SaveManager.gd`: progress, settings, checkpoints, best times, collectibles, versioning.
4. `AudioManager.gd`: music, SFX, volumes, buses.
5. `RunManager.gd`: room and run timers, splits, personal bests, medals, statistics.
6. `EventManager.gd`: global signals where needed.

Do not add more autoloads unless justified in `docs/ARCHITECTURE.md`. Combat is built from **components and Resources**, not a global manager.

### Required reusable components

`HealthComponent`, `HitboxComponent`, `HurtboxComponent`, `WeaponController`, `ComboController`, `ParryController`, `EnemyStateMachine`, `BossPhaseController`, `EchoRecorder`, `EchoPlayback`, `PuzzleStateComponent`.

### Collision layers (fixed contract)

| Layer | Contents |
| --- | --- |
| 1 World | Terrain, walls |
| 2 Player | Mira |
| 3 Echo | Mira's shadow echo |
| 4 Enemy | Enemies and bosses |
| 5 Player hitbox | Mira's weapon hitboxes |
| 6 Enemy hitbox | Enemy attack hitboxes |
| 7 Puzzle objects | Plates, gates, platforms, mirrors |
| 8 Hazards | Void edge, thorns, scan beams |
| 9 Ghost | Personal-best ghost, **no collisions at all** |

**The echo rule is enforced here:** the echo has **no hitbox**, enemy hitboxes **never mask layer 3**, and enemy AI never targets layer 3. Add automated tests proving that enemies cannot see or hurt the echo, and that the echo cannot damage enemies.

---

# 5. REQUIRED PROJECT STRUCTURE

```text
EchoesOfTheVoid/
├── .gitignore  .gitattributes  .editorconfig
├── README.md  CONTRIBUTING.md  CHANGELOG.md  LICENSE
├── project.godot
├── docs/
│   ├── source/            # the four source files from section 2
│   ├── ARCHITECTURE.md  GAMEPLAY_SYSTEMS.md  COMBAT_SYSTEMS.md
│   ├── LEVEL_DESIGN.md  ART_GUIDELINES.md  AUDIO_GUIDELINES.md
│   ├── TESTING.md  ROADMAP.md  DESIGN_CONFLICTS.md
├── assets/
│   ├── characters/ (mira, oren, kesh, neru, tavi, wren, brannoch, lyra, nox, ysolde)
│   ├── enemies/ (hollow_echo, static_bearer, lenser, shade, weight)
│   ├── bosses/ (vigil, thornwheel, lumen, understudy, redactor_aven, chorus, warden)
│   ├── weapons/ (lantern_knife, plumb_spear, prism_chakram, hourglass_gauntlets, meridian_sword)
│   ├── environments/ (lantern_reach, drift_dock, observatory, gravity_gardens,
│   │                  mirrored_halls, archives, understory, engine_core, void)
│   ├── objects/  effects/  ui/  fonts/  materials/
│   └── audio/ (music, sfx, ambience)
├── scenes/
│   ├── main/  player/ (mira.tscn, components/)  echo/  enemies/  bosses/
│   ├── weapons/  interactables/  hazards/  platforms/  puzzles/  environments/
│   ├── levels/ (chapter_01 ... chapter_07, hub/)
│   ├── ui/ (hud, menus, dialogue, pause, results, level_map)
│   └── cinematics/
├── scripts/
│   ├── autoload/  player/  echo/  movement/  combat/  weapons/  enemies/
│   ├── bosses/  puzzles/  physics/  missions/  dialogue/  cinematics/
│   ├── ui/  audio/  utilities/
├── resources/
│   ├── missions/  levels/  dialogues/  collectibles/  medals/  settings/
│   ├── weapons/  combos/  enemies/  bosses/
├── tests/ (unit, integration, gameplay)
├── tools/development/
├── addons/
└── .github/workflows/godot-ci.yml
```

Adjust only when technically necessary and document changes in `docs/ARCHITECTURE.md`. Do not create empty folders without purpose; add folders when their milestone starts.

### Asset conventions

- File names: `G<group>_<CHARACTER>_<state>_<frame>.png` for characters and `MAP_<ID>_<state>_<frame>.png` for map elements (see the prompt books).
- Sprite frames: 256 x 256 px per frame for Mira, larger for bosses; 12 fps animation.
- Import settings for 2D: filter linear for painted art, mipmaps off.

---

# 6. GIT AND VERSION CONTROL

Initialize a Git repository with a professional Godot 4 `.gitignore`:

```gitignore
# Godot 4 generated cache and imported assets (only the generated cache dir)
.godot/

# Exported builds
/build/
/dist/
/exports/

# Logs and crash dumps
*.log
*.dmp
*.stackdump

# Temporary files
*.tmp
*.temp
*.bak
*~

# OS files
.DS_Store
Thumbs.db
Desktop.ini

# IDE settings
.vscode/
.idea/
*.swp
*.swo

# Local environment
.env
.env.*
!.env.example

# Personal notes
*.local
```

Notes on this version:
- `export_presets.cfg` is **kept** in version control (v1 ignored it, which contradicted the rule to keep export presets). Never put credentials in it; use environment variables for any signing secrets.
- Never ignore source assets, `.tscn`, `.tres`, `.gd`, `.gdshader`, or project configuration.
- Never commit credentials, API keys or personal data.
- Large AI-generated source images go under Git LFS (`*.png`, `*.psd`, `*.aseprite` in `assets/`); document this in `.gitattributes` and `CONTRIBUTING.md`.

Create `.gitattributes` (text handling, consistent line endings, LFS rules) and `.editorconfig`.

### Logical commits

1. `chore: initialize Godot project structure`
2. `feat: implement player movement`
3. `feat: implement deterministic echo system`
4. `feat: add puzzle interaction framework`
5. `feat: add speedrun timing system`
6. `feat: create first playable vertical slice`
7. `feat: add combat framework` (Milestone 9)
8. `feat: add weapons and combos`
9. `feat: add enemies and hybrid bosses`

Do not commit broken or untested code.
---

# 7. PLAYER MOVEMENT SYSTEM

Implement Mira as a responsive precision-platforming character with `CharacterBody2D`.

Required abilities: horizontal movement, acceleration and deceleration, maximum speed, ground friction, variable jump height, coyote time, jump buffering, air control, controlled landing, momentum preservation, checkpoint respawn, death and reset handling.

**Added in v2 (enabled only when `combat_enabled` is true, from Chapter IV):** light attack, heavy attack, dodge, parry, weapon swap (see section 10).

### Movement requirements

All values live in one central `MovementConfig` Resource, never scattered as hardcoded numbers:

```gdscript
@export var max_speed: float          # proposal: 6.0 tiles/s (384 px/s)
@export var acceleration: float
@export var deceleration: float
@export var jump_velocity: float      # proposal: peak about 3.2 tiles
@export var gravity: float
@export var air_control: float
@export var coyote_time: float
@export var jump_buffer_time: float
@export var input_buffer_frames: int = 8
```

### Movement quality
- No jitter, no accidental double jumps, predictable collisions, consistent landing detection, no uncontrolled momentum changes.
- Keyboard and controller supported.
- Critical physics run in `_physics_process` at a fixed 60 Hz. **Never** use `RigidBody2D` for movement or echo replay.
- Gravity direction is a variable (gravity wells flip it); all movement code reads it instead of assuming "down".
- Document the limits of cross-platform floating-point determinism.

---

# 8. ECHO RECORDING AND REPLAY SYSTEM

This is the most important system in the game. **The echo is Mira's shadow: from the first room to the last it is a puzzle tool only. It cannot attack or damage enemies, and enemies cannot see, target or hurt it.**

### Recording
- Record up to **6 seconds (360 physics ticks)** of Mira's input and interactions.
- Store per-tick input (move axis, jump pressed/held, interact) plus interaction events (which puzzle object, which tick), and a periodic position checkpoint (every 30 ticks) for drift validation.
- Do not just copy position every frame.

### Playback
- Replay by feeding the recorded input into the **same movement code** at the same fixed tick, so the echo obeys the same rules (gravity wells, momentum surfaces, platforms).
- The echo can press plates, pull levers, rotate mirrors, ride moving platforms, create temporary platforms and hold remote mechanisms.
- Weapon actions: the echo may repeat a recorded weapon action **on puzzle objects only** (a rope, a shielded crystal). **Never on enemies.** Make this a project setting (`echo_repeats_weapon_on_objects`, default true) and log it in `docs/DESIGN_CONFLICTS.md` as an open design decision.
- Multiple simultaneous echoes are allowed from Chapter III (Chorus rooms, Core rooms); define the maximum in a Resource.

### States
Idle, Recording, Playing, Paused, Blocked, Completed, Failed.

### Echo versus enemies and hazards
- Enemy AI, enemy hitboxes and boss attacks ignore the echo (layer rules in section 4).
- Only designated puzzle hazards affect the echo: **scan beams delete it** (state: Failed) and the void edge removes it. Document each.

### Determinism
- Controlled physics tick; store tick indices, never render-frame timing.
- Define behavior when playback is blocked (state Blocked, retry or fail rule per puzzle).
- No randomness in critical puzzle systems.
- Reset and replay return everything to a known state.
- **Automated tests for repeatability:** same recording, same result across at least 100 runs.

### Visual design
- Translucent duplicate of Mira in her **current** costume, pale cyan (#8FE9FF) outline, about 55% opacity, subtle trailing particles, a small marker showing the next recorded action.
- Distinct visuals for Recording, Paused, Blocked (red-violet flicker), Success (bright pulse), Fading.
- **Enemy echoes (Hollow Echoes, Shades, the Understudy) use a violet-amber outline, never cyan.**

---

# 9. PUZZLE SYSTEM

Build reusable puzzle components. Every mechanism has the five standard states and **never relies on colour alone** (shape, glyph or animation also changes):

| State | Look | Extra cue |
| --- | --- | --- |
| Inactive | Dim blue-grey, no glow | Closed or lowered shape |
| Active | Steady pale cyan | Open or raised shape, rising particles |
| Blocked | Red-violet flicker | Jagged cracks, short stutter |
| Timed | Gold pulse with a countdown ring | Ring shrinks until the state ends |
| Echo-operated | Cyan ring with a doubled-arc glyph | Ring rotates while the echo holds it |

### Required mechanisms (IDs match the map-element prompt book)

| ID | Mechanism | Notes |
| --- | --- | --- |
| M01 | Pressure plate | Held by Mira or an echo |
| M02 | Lever | Toggles; stays set |
| M03 | Sliding gate | Linked to a switch |
| M04 | Timed gate | Gold countdown ring |
| M05 | Moving platform | Fixed rail loop, transfers momentum |
| M06 | Echo platform | Appears only while an echo stands on it (Chapter III onward) |
| M07 | Launch surface | Fixed direction, preserves or redirects momentum |
| M08 | Gravity well zone | Down, up, left, right |
| M09 | Rotating mirror | 22.5-degree steps |
| M10 | Light emitter and receptor | Beam opens gates |
| M11 | Light gate | Open only while lit |
| M12 | Time-stop zone | Freezes moving objects for 2 s (Chapter VI) |
| M13 | Loom beacon | Checkpoint |
| M14 | Exit door | Opens when the goal is met |
| M15 | Breakable crystal and cuttable rope | Weapon puzzle objects |
| M16 | Scan beam | Hazard, deletes echoes |

Also: falling tiles, void edge, crystal thorns, and the collectibles (Memory Fragment, Star-Chart, Hollow Mark, Wind Recording, Chalk Mark, Name Card, Maker Letter).

### Puzzle architecture
Each puzzle has clear input conditions, clear output, active and inactive states, echo support where relevant, reset behavior, visual and audio feedback, and exported parameters. All moving parts run on **fixed loops**. A puzzle must explain its rules visually: the player should understand why a solution succeeds or fails.

---

# 10. COMBAT SYSTEM (Chapter IV onward)

Combat is **deterministic and pattern-based**. It must never undermine the precision-platformer feel or the speedrun goals.

### Core rules
- No randomness, crits or random drops. Every attack has fixed frame data and fixed damage.
- Frame data format: **startup / active / recovery** in game ticks at 60 Hz.
- Input buffer is a fixed 8 frames; hitstop is a fixed 3 frames; knockback values are fixed per attack.
- Mira has 100 health in combat chapters (3 hits from hazards in Chapters I to III).
- Controls: Light (L), Heavy (H), Dodge (12 invulnerable frames, 2.0 tiles), Parry (8-frame window, rewards a counter), Swap (two weapons equipped at once; the Meridian Sword replaces the second slot in Chapter VII).
- Every fight has a documented **no-hit route**, so combat supports time, action and Clean medals.
- Enemy health is low; fights test pattern and timing, not damage sponges.

### Weapons as Resources (`WeaponData`)
Fields: id, name, damage values, frame data, reach, hitbox shapes per frame, combo list, animation names, unlock chapter. All values are tunable proposals.

| Weapon | Chapter | Light | Heavy | Reach | Combos (input) |
| --- | --- | --- | --- | --- | --- |
| Lantern Knife | IV | 8 (4/2/6) | 14 (9/3/12) | 1.0 | Three-Count (L,L,L), Wick Flick (L,L,H), Snuff Counter (Parry,L), Cinder Dash (Dodge,L) |
| Plumb Spear | V | 10 (7/3/10) | 18 (12/4/16) | 2.5 | Plumb Line (L,L), Tether Pull (H), Plumb Drop (air H), Gravity Skewer (L,H in a gravity well) |
| Prism Chakram | V | 7 (6/2/8) | 12 (10/3/14) | range 6 | Glint (L), Triple Refraction (L,L,L), Mirror Catch (Parry), Halo Guard (hold H) |
| Hourglass Gauntlets | VI | 9 + delayed 9 (8/2/10) | 20 (14/4/18) | 0.8 | Pause Strike (L), Sandfall (L,L,H), Time-Stop Palm (hold H), Rewind Parry (Parry, 10-frame window) |
| Meridian Sword | VII | 12 (6/3/9) | 22 (11/4/15) | 1.6 | Meridian Cut (L,L,L,H), Long Arc (H), Horizon Break (air H), Resonant Stance (Parry,L); every swing has a 6-damage afterstrike half a beat later |

Combos are data (`ComboData` Resources defining an input sequence, windows and effects), parsed by `ComboController`, not hardcoded per weapon.

### Enemies (`EnemyData`, deterministic state machines)

| Enemy | Health | Attack | Speed | Telegraph | Behaviour |
| --- | --- | --- | --- | --- | --- |
| Hollow Echo | 30 | 10 | 2.5 tiles/s | 20 frames | Fixed loop, strikes if touched |
| Static Bearer | 60 | 14 | 1.8 | 24 | Shielded, advances in set steps; parry then counter |
| Lenser | 25 | 12 beam | n/a | timer | Fires a beam on a timer; reflect with Chakram |
| Shade | 40 | 10 | 6.0 | n/a | Copies Mira's last 3 seconds from her input history |
| Weight | 120 | 24 | 1.2 | 40 | Slow area slam; counter with Gauntlets or a trap |

All enemies are **violet-amber**, never cyan. Enemy loops and patterns are fixed and readable.

### Death and revival (scripted story event)
At the end of Chapter III Mira dies. Implement this as a scripted cinematic plus a state change: weapons list becomes empty, `combat_enabled` stays false until she receives the Lantern Knife from Lyra in Chapter IV, and the costume switches to State B (revived). Do not implement it as a normal death/respawn.

---

# 11. BOSS SYSTEM

Create reusable boss architecture (`BossPhaseController`) supporting multiple phases, phase transitions, puzzle objectives, dialogue events, reset behavior, completion conditions and clear visual and audio feedback.

### Rules
- **Chapters I to III:** pure puzzle bosses with no health bar; completion is a puzzle condition.
- **Chapters IV to VII:** hybrid bosses with **stagger bars** (low, fixed values), each phase also requires a puzzle objective solved with the echo while Mira fights.
- Every phase has a documented no-hit route. Bosses are never damage sponges and never use random damage.
- The Warden and every boss ignore Mira's echo (it cannot be targeted).

| Boss | Chapter | Phases | Core challenge |
| --- | --- | --- | --- |
| Vigil | I | Two Locks, Wide Orbit, Collapse | Echo holds switches while Mira climbs rotating rings |
| Thornwheel | II | Roots slam into themselves, timed sweeps, double gravity flip | Gravity wells and timed echoes |
| Lumen the Prism Regent | II | Mirror beams, shards, split reflection | Redirect beams into its own core |
| The Redactor | III | Scan beams, deleting platforms, reversed erase pulse | Keep echoes alive between scans |
| The Chorus | III | Memory Storm, Burning Light, The Unfinished Gesture | Every mechanic combined, finish Ysolde's gesture |
| The Understudy | IV | Mirrors Mira, adds the Three-Count, splits into two Shades | 3 stagger bars; copies her moves |
| Thornwheel Returns and Lumen's Shade | V | As above plus combat | Weapon swapping; 20-second symmetry duel |
| Aven | VI | Scan beams plus combat, then the Name choice | 4 stagger bars; time-stop zones |
| The Warden | VII | Repeating World, Broken Laws, Memory Storm, Final Synchronization | 6 stagger bars; copies Mira's last combo |

---

# 12. SPEEDRUN SYSTEM

Speedrunning is a core part of the game, not an optional feature.

### Room timer, run timer, splits
Start at the room-start event, stop at the completion event, support room reset, never reset accidentally. Track individual room, chapter and full-run times.

### Personal best and ghost
Save the best time per room and the best movement path. The ghost is translucent, has **no collisions (layer 9)**, never activates switches, never affects puzzles, can be toggled, and must look different from Mira's cyan echo (use a faint white-blue outline).

### Medals (configurable thresholds in Resources, never in UI scripts)
- Bronze, Silver, Gold for time; **Actions** medal (jumps, records, replays); **Memory** medal (optional collectible).
- **Combat rooms add a Clean medal** (no hit taken).
- Mastery medals: Purist (no weapon), Master (all combos of all weapons in the trainer).
- Optional perfect or expert medal.

### Practice mode
Room restart, checkpoint restart, echo-step inspection, timer display, independent room practice. Cinematics and dialogue are skippable and never counted in the room timer.

### Leaderboard preparation
Design data structures for deterministic replay validation. Do not invent an online service or implement insecure submission.
---

# 13. GAME UI AND UX

Create a professional, readable interface consistent with the art direction, built from reusable UI components with keyboard and controller navigation, no overlapping elements and proper scaling.

### Main menu
New Game, Continue, Level Select (the interactive world map), Practice Mode, Settings, Credits, Quit.

### In-game HUD
Room timer, chapter and room, echo recording state, echo playback state, checkpoint information, collectible progress, split information. **Combat chapters add:** health, two weapon slots with the active weapon highlighted, a small combo indicator, and boss stagger bars.

### Level map (interactive world map)
- A cartographer's chart of Orra; routes draw themselves as Mira restores them; Nox pings new rooms.
- Node states: **locked, unlocked, in progress, completed, expert, boss**.
- Room cards show a thumbnail, medal slots (Time, Actions, Memory, Clean) and the personal-best ghost tab.

### Pause menu
Resume, Restart Room, Settings, Return to Main Menu.

### Results screen
Completion time, personal best, medal earned (including Clean in combat rooms), action count, collectibles, Restart, Continue.

### Final choice screen (Chapter VII, M7.9)
Two panels: **The Settling** (no slots) and **The Keeping** (slots as defined in section 3, with the collected echoes shown as selectable portraits). No ending is locked behind collecting everything.

### Settings
Master, music and SFX volume; fullscreen; resolution; VSync; screen shake toggle; ghost visibility; control remapping; accessibility options (colour-blind-safe state glyphs, reduced flashing, subtitle size, hold-versus-toggle for inputs).

---

# 14. ART AND VISUAL DIRECTION

Atmospheric 2D fantasy science fiction with luminous ruins.

### Palette
Deep indigo #1B1646, midnight blue #0F1F4D, pale cyan #8FE9FF, violet #7A5CFF, cream #F2E8D5, muted blue #3B5C8F, leather brown #6B4A32, muted gold #D9B35B.

### Colour language (never break)
- **Mira's echo:** pale cyan only.
- **Enemy echoes, Shades, the Understudy:** violet-amber outline (#B45CFF to #FFB454), never cyan.
- **Puzzle mechanisms:** crisp cyan and violet glows with the standard state key (section 9); scenery stays low contrast so mechanisms stand out.
- **Friendly characters:** warm cream, gold and leather tones.

### Mira's three costume states
A Traveler (Chapters I to III), B Revived (Chapters IV to VII, singed cloak, repaired wrist device), C Sword-bearer (Chapter VII).

### Asset policy
- Final art is **generated from the two prompt books** (`echoes_of_the_void_character_prompts.md` and `echoes_of_the_void_map_elements_prompts.md`) using AI image tools, then cleaned by hand.
- Record every asset in `assets/ASSET_LOG.md`: tool, prompt, date, approved reference, and licence or terms of use. **Verify the tool's terms allow commercial use before an asset ships.**
- Do not download copyrighted game assets or use unlicensed sprites; never generate or use existing copyrighted characters.
- Until an asset is approved, use clean, clearly marked placeholders that are easy to replace. Do not present placeholders as final art.
- Keep one consistent scale and art style; do not mix incompatible styles.
- Do not let effects hide hazards or platforms.

---

# 15. CAMERA AND LEVEL DESIGN

### Camera
Smooth follow, configurable dead zone, camera limits, room boundaries, controlled transitions, no jitter, optional look-ahead. In boss arenas the camera must keep the boss and the main puzzle mechanism visible.

### Room template (reusable scene)
Standard room up to 30 x 17 tiles; boss arena up to 40 x 20 tiles. Every room has a Loom beacon at the entrance, a readable objective, a sequence of obstacles, one or more routes, an exit door (M14), a reset or checkpoint strategy and optional advanced routes. Never build huge levels that hide puzzle information.

### Difficulty progression (one new rule at a time)
- Chapter I: echo recording and replay.
- Chapter II: gravity wells, mirrors, momentum.
- Chapter III: multiple echoes, echo platforms, scan beams.
- Chapter IV: combat basics (parry, dodge, first combos).
- Chapter V: weapon swapping, reflecting beams, gravity in combat.
- Chapter VI: time-stop zones, delayed hits, combat plus puzzles together.
- Chapter VII: everything combined.

Total target: about 148 standard rooms (I: 16, II: 36, III: 18, IV: 14, V: 20, VI: 20, VII: 24); treat counts as proposals.

---

# 16. MISSION AND STORY SYSTEM

Implement a data-driven mission framework. A mission definition supports: ID, title, chapter, description, objectives, completion conditions, unlock conditions, collectibles, dialogue references, cinematic references, reward, associated level scene.

### Mission data comes from the canonical document
Mission IDs use the format **`M<chapter>.<n>`** for main missions and **`S<chapter>.<n>`** for side missions (for example M1.4 "Say It Once", S2.2 "Brannoch's Fig Cuttings", M7.9 "The Final Choice"). Read the full lists, names, rooms, objectives and rewards from the canonical document's mission sections (Chapters I to VII). Do not invent or rename missions.

### Story flags (saved)
Memory Fragments found (0 to 3), Hollow Marks collected, **Aven's name restored** (yes or no), weapons unlocked, combos unlocked, ending reached, which echoes were kept in The Keeping.

Implement the complete mission data structure, but develop playable rooms incrementally. **Never mark a mission completed when its real objectives are not implemented.**

---

# 17. DIALOGUE AND CINEMATICS

### Dialogue system
Character name, text, multiple lines, progression, portraits, optional typing effect, skip, dialogue events, localization-ready text. Keep content separate from presentation. Use the **exact dialogue** from the canonical document wherever provided. Support the speaking-glass voice (Oren) and Nox hint pings as dialogue sources.

### Cinematic system
Camera movement, character positioning and animation, dialogue events, scene transitions, audio events, skip, event sequencing. Implement the 17-cinematic plan from the canonical document plus the new cinematics for Chapters IV to VII (Mira's death, her revival, the Meridian Sword forging, both endings). All cinematics are skippable and never interrupt a competitive attempt unnecessarily; add a "skip non-boss cinematics" speedrun option.

---

# 18. SAVE SYSTEM AND PROGRESSION

Implement a reliable local save system. Save: current chapter, unlocked and completed missions, side mission progress, checkpoint, collectibles, **Memory Fragments, Hollow Marks, weapons and combos unlocked, Aven's name flag**, personal bests, medals, settings, story decisions, ending reached.

Requirements: versioned data, safe loading, validation, error handling, graceful behavior when a save is missing, protection against corrupt data, never saving runtime objects or scene trees.

---

# 19. PERFORMANCE AND PRODUCTION QUALITY

Target 60 FPS on typical PC hardware. Avoid unnecessary per-frame work, excess physics bodies, expensive effects and hot-loop allocations; reuse objects when justified; profile before optimizing; keep memory reasonable; avoid unnecessary plugins and monolithic scripts. The game must stay responsive during complex echo playback **and** combat with several enemies. Do not claim production readiness because it ran once.

---

# 20. TESTING AND QUALITY ASSURANCE

Test strategy covers:

- **Player:** movement, jumping, coyote time, jump buffering, landing, death, checkpoints, dodge, parry, weapon swap.
- **Echo:** recording, playback, interaction, blocked playback, reset, repeatability (100 identical runs).
- **Echo rule (critical):** enemies cannot target or hurt the echo; the echo cannot damage enemies; scan beams delete the echo; the echo may repeat weapon actions on puzzle objects only.
- **Combat:** frame data per weapon, combo parsing, input buffer, hitstop, no randomness, enemy telegraphs and loops, no-hit route of every boss phase.
- **Puzzle:** every mechanism M01 to M16 in all five states.
- **Speedrun:** room timer, run timer, splits, personal best, medals (including Clean), ghost.
- **Save:** new, load, missing, invalid, version migration, story flags.
- **Scene and UI:** menus, pause, restart, transitions, settings, results, level map, final choice screen.
- **Story:** death and revival sequence, both endings, Keeping slot count.

Use automated tests where practical and manual checklists for visuals and feel. Run Godot headless validation, for example:

```bash
godot --headless --editor --path . --quit
```

Use the installed executable name and supported options. Fix parser errors, missing resources, invalid scene references and runtime errors before declaring a milestone complete.

---

# 21. CONTINUOUS INTEGRATION

Create a GitHub Actions workflow that checks out the repository, obtains a compatible stable Godot 4.x executable, imports resources, runs headless validation, runs automated tests, and reports failures clearly. No dependence on unavailable proprietary tools. Document the CI.

---

# 22. README AND DOCUMENTATION

Create `README.md` (overview, screenshots, features, Godot version, installation, run, controls, structure, status, tests, Git workflow) and:

- `docs/ARCHITECTURE.md`: structure, autoloads, signals, scenes, resources, collision layers.
- `docs/GAMEPLAY_SYSTEMS.md`: movement, echo, puzzles, speedrun.
- `docs/COMBAT_SYSTEMS.md`: weapons, combos, enemies, bosses, frame data, the echo rule.
- `docs/LEVEL_DESIGN.md`: room template, checkpoints, readability, routes.
- `docs/ART_GUIDELINES.md`: palette, colour language, asset naming, AI asset workflow and log.
- `docs/AUDIO_GUIDELINES.md`, `docs/TESTING.md`, `docs/ROADMAP.md`, `docs/DESIGN_CONFLICTS.md`.

Keep documentation synchronized with the implementation.

---

# 23. PRODUCTION DEVELOPMENT PHASES

Do not build every chapter at once. Complete each milestone and keep the project runnable.

| # | Milestone | Deliverable |
| --- | --- | --- |
| 0 | Project foundation | Clean Godot project, docs, Git, input actions |
| 1 | Player controller | Playable movement test room, camera, death, checkpoints |
| 2 | Echo system | Recording, playback, states, reset, repeatability tests |
| 3 | Puzzle framework | Plates, timed gates, echo and moving platforms, reset, two solutions |
| 4 | Speedrun framework | Timers, bests, splits, medals, ghost, practice mode |
| 5 | **First playable vertical slice** | One room with two different routes and a results screen |
| 6 | Chapter I | 16 rooms, Vigil, side missions, dialogue and cinematics |
| 7 | Chapter II | 36 rooms, Thornwheel and Lumen, side missions |
| 8 | Chapter III | 18 rooms, Redactor, Chorus, **Mira's death** cinematic |
| 9 | **Combat framework** | One combat test room: Lantern Knife, Hollow Echo, parry, dodge, combo tests, echo-vs-enemy tests |
| 10 | Chapter IV | Understory, revival, Lantern Knife, Understudy |
| 11 | Chapter V | Plumb Spear, Prism Chakram, hybrid bosses, weapon swap |
| 12 | Chapter VI | Hourglass Gauntlets, time-stop zones, Aven, the Name choice |
| 13 | Chapter VII | Three trials, Meridian Sword, Warden, both endings |
| 14 | Production polish | Final art integration, animation, audio, accessibility, profiling, export, release docs |

Do not start Milestone 9 before Milestone 5 has been tested, and do not start Chapter IV before Milestone 9 passes its tests.

---

# 24. STRICT DEVELOPMENT RULES

1. Do not generate the entire game in one giant script.
2. Do not leave important features as TODO comments.
3. Do not create fake systems that only look functional.
4. Do not use placeholder logic for movement, echo replay or combat timing.
5. Do not duplicate systems with the same responsibility.
6. Do not silently remove existing functionality.
7. Do not overwrite project files without understanding their purpose.
8. Do not add external dependencies without a reason.
9. Do not ignore parser warnings or runtime errors.
10. Do not report tests as passed unless they were executed.
11. Do not claim a feature is complete if only partly implemented.
12. Do not mix inconsistent scales or art directions.
13. Do not make puzzle rules depend on hidden or arbitrary conditions.
14. Do not break earlier milestones.
15. Keep the project runnable after each milestone.
16. **The echo must never attack, never be attacked, and never be targeted by enemy AI.**
17. **No randomness anywhere in combat or puzzles.**
18. **Do not change the story, names or mission lists silently; log conflicts in `docs/DESIGN_CONFLICTS.md`.**

When something is ambiguous, choose a conservative, maintainable implementation and document it. Ask me when the decision would materially affect gameplay, architecture or story.

### Open decisions to ask me before building the affected feature
1. May the echo repeat weapon actions on puzzle objects (ropes, crystals)? Default: yes.
2. Should The Keeping start with 2 base slots or 1?
3. Maximum number of simultaneous echoes.
4. Final tuning of stats, frame data, par times and medal thresholds (all proposals).

---

# 25. FIRST EXECUTION INSTRUCTIONS

Start now.

**STEP 1:** Inspect the workspace and all four source documents (section 2).
**STEP 2:** Verify the installed Godot version and available tools.
**STEP 3:** Create the folder structure for Milestones 0 to 5 only.
**STEP 4:** Configure `project.godot`, input actions, rendering and window settings.
**STEP 5:** Create `.gitignore`, `.gitattributes` and `.editorconfig`.
**STEP 6:** Initialize Git and create the initial commit.
**STEP 7:** Implement the player controller.
**STEP 8:** Implement and test echo recording and replay.
**STEP 9:** Implement the first puzzle chamber.
**STEP 10:** Implement the timer and speedrun functionality.
**STEP 11:** Build the first playable vertical slice.
**STEP 12:** Run the project and validate every implemented feature.
**STEP 13:** Update documentation and roadmap, then report and stop for my review.

Do not stop after creating the directories. Build working features. Do not jump ahead to Chapters II to VII or to combat before the vertical slice has been tested.

---

# 26. FINAL REPORT AFTER EACH MILESTONE

Report: what was implemented, files and scenes created, architecture decisions, features that work, tests executed, test results, known bugs, remaining tasks, how to launch and test, and the recommended next milestone. Maintain a checklist in `docs/ROADMAP.md` that distinguishes Completed, In progress, Not implemented, Blocked and Needs testing.

---

# FINAL OBJECTIVE

Build a professional, maintainable, scalable Godot 4.x project for **Echoes of the Void** that delivers:

- Excellent precision movement.
- Reliable, deterministic echo recording and replay, **always a puzzle-only shadow**.
- Multiple puzzle solutions and strong visual readability.
- Deterministic, fixed-frame combat with weapons and combos from Chapter IV.
- Hybrid puzzle bosses and a story that ends in Chapter VII with a real choice.
- Advanced speedrunning systems.
- Clean architecture, reusable components, reliable tests and Git history.

The first priority is a genuinely playable vertical slice, not a collection of empty folders or impressive-looking placeholder screens.

**Work like a professional game development team preparing a real commercial game, not like a code generator producing a quick demo.**

