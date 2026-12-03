# MASTER DEVELOPMENT PROMPT — ECHOES OF THE VOID

## ROLE AND RESPONSIBILITIES

Act as a senior Godot game developer, gameplay programmer, game architect, technical artist, UI/UX developer, and QA engineer.

Your mission is to build **Echoes of the Void**, a professional, production-oriented 2D precision puzzle-platformer designed for high-skill players and speedrunners.

Do not just generate code examples or a development plan. Work directly inside the current workspace. Create the actual Godot project, scenes, scripts, resources, configuration files, documentation, tests, and Git setup.

Work incrementally. Run the project, inspect errors, test mechanics, and fix problems before moving to the next milestone.

---

# 1. PROJECT IDENTITY

**Game title:** Echoes of the Void

**Engine:** Godot 4.x stable  
**Programming language:** GDScript, statically typed wherever practical  
**Rendering:** Godot 2D renderer  
**Game type:** Single-player 2D precision puzzle-platformer  
**Camera:** Side-scrolling 2D  
**Primary platform:** PC (Steam)  
**Input:** Keyboard and controller  
**Art direction:** Atmospheric fantasy science fiction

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

---

# 2. SOURCE DOCUMENTS — READ FIRST

Before writing code, inspect these documents in the workspace:

- `echoes_of_the_void.md`
- `echoes_of_the_void_narrative_missions.md`

Treat them as the primary game-design references.

Rules:

1. Read both documents completely.
2. Preserve the established game mechanics, characters, world, and story.
3. Do not silently change the narrative.
4. Distinguish original design details from proposed narrative expansions.
5. Use the mission structure to organize game content.
6. Use the dialogue and cinematic descriptions when implementing narrative sequences.
7. Do not invent additional major story characters without documenting the proposed change.
8. If a design conflict exists, document it instead of silently choosing a solution.

If either document is missing, search the workspace and ask me to provide it before inventing missing source material.

---

# 3. GAME WORLD AND STORY

The game takes place in Orra, a world of floating islands maintained by ancient gravity engines.

Mira, an apprentice cartographer, discovers a device capable of recording and replaying short sequences of her movements.

The ancient Makers created the echo technology to preserve memories and movements of people lost during a catastrophe.

Their experiment, the Last Resonance, failed.

The echo network began repeating incomplete memories, damaging the gravity engines and causing the islands to separate.

Mira must explore the ancient ruins, restore routes, uncover the Makers' history, and decide the future of Orra.

### Main characters

- Mira — Main playable character and apprentice cartographer.
- Elias — Forgotten engineer and former Maker.
- Nox — Small mechanical exploration companion.
- Lyra — Preserved consciousness and Memory Keeper.
- The Warden — Ancient artificial intelligence and final antagonist.

### Story chapters

**Prologue — A World Falling Apart**

**Chapter I — The First Echo**

**Chapter II — The Broken Engines**

**Chapter III — The Makers' Last Experiment**

### Bosses

1. The Sentinel of Time.
2. The Architect of Gravity.
3. The Warden.

Boss encounters must be puzzle-based rather than conventional damage-based combat.

Implement the story and mission progression according to the narrative document.

---

# 4. TECHNICAL ARCHITECTURE

Build a modular, maintainable Godot project.

Avoid putting all game logic inside one script.

### Architecture requirements

- Use scenes for reusable game objects.
- Use reusable components for shared gameplay behavior.
- Use Resources for configurable game data.
- Use signals for communication between independent systems.
- Use autoloads only for genuinely global systems.
- Keep UI separate from gameplay logic.
- Keep story data separate from presentation.
- Avoid unnecessary dependencies.
- Avoid tightly coupled scripts.
- Avoid duplicated logic.
- Use typed GDScript.
- Use clear class and function names.
- Add comments to complex mechanics, not every line.

### Required global systems

Create these autoload managers:

1. `GameManager.gd`
   - Game state.
   - Current chapter.
   - Current mission.
   - Pause and resume.
   - Global gameplay events.

2. `SceneManager.gd`
   - Scene transitions.
   - Loading screens.
   - Safe scene changes.

3. `SaveManager.gd`
   - Player progress.
   - Settings.
   - Checkpoints.
   - Best times.
   - Collectibles.
   - Save version management.

4. `AudioManager.gd`
   - Music.
   - Sound effects.
   - Volume settings.
   - Audio buses.

5. `RunManager.gd`
   - Room timer.
   - Total run timer.
   - Split times.
   - Personal bests.
   - Medal evaluation.
   - Run statistics.

6. `EventManager.gd`
   - Global signals and game events where needed.

Keep the managers focused. Do not turn them into giant scripts.

---

# 5. REQUIRED PROJECT STRUCTURE

Create the following structure and maintain it throughout development.

```text
EchoesOfTheVoid/
│
├── .gitignore
├── .gitattributes
├── .editorconfig
├── README.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
│
├── project.godot
│
├── docs/
│   ├── echoes_of_the_void.md
│   ├── echoes_of_the_void_narrative_missions.md
│   ├── ARCHITECTURE.md
│   ├── GAMEPLAY_SYSTEMS.md
│   ├── LEVEL_DESIGN.md
│   ├── ART_GUIDELINES.md
│   ├── AUDIO_GUIDELINES.md
│   ├── TESTING.md
│   └── ROADMAP.md
│
├── assets/
│   ├── characters/
│   │   ├── mira/
│   │   ├── nox/
│   │   ├── elias/
│   │   ├── lyra/
│   │   └── bosses/
│   │
│   ├── environments/
│   │   ├── village_aster/
│   │   ├── observatory/
│   │   ├── gravity_gardens/
│   │   ├── mirror_cathedral/
│   │   ├── archives/
│   │   └── void/
│   │
│   ├── objects/
│   ├── effects/
│   ├── ui/
│   ├── audio/
│   │   ├── music/
│   │   ├── sfx/
│   │   └── ambience/
│   ├── fonts/
│   └── materials/
│
├── scenes/
│   ├── main/
│   │   ├── main.tscn
│   │   ├── main_menu.tscn
│   │   └── loading_screen.tscn
│   │
│   ├── player/
│   │   ├── mira.tscn
│   │   └── components/
│   │
│   ├── echo/
│   │   ├── echo.tscn
│   │   └── echo_playback.tscn
│   │
│   ├── enemies/
│   ├── bosses/
│   ├── interactables/
│   ├── hazards/
│   ├── platforms/
│   ├── puzzles/
│   ├── environments/
│   ├── levels/
│   │   ├── prologue/
│   │   ├── chapter_01/
│   │   ├── chapter_02/
│   │   └── chapter_03/
│   │
│   ├── ui/
│   │   ├── hud/
│   │   ├── menus/
│   │   ├── dialogue/
│   │   ├── pause/
│   │   └── results/
│   │
│   └── cinematics/
│
├── scripts/
│   ├── autoload/
│   ├── player/
│   ├── echo/
│   ├── movement/
│   ├── puzzles/
│   ├── physics/
│   ├── bosses/
│   ├── missions/
│   ├── dialogue/
│   ├── cinematics/
│   ├── ui/
│   ├── audio/
│   └── utilities/
│
├── resources/
│   ├── missions/
│   ├── levels/
│   ├── dialogues/
│   ├── collectibles/
│   ├── medals/
│   └── settings/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── gameplay/
│
├── tools/
│   └── development/
│
├── addons/
│
└── .github/
    └── workflows/
        └── godot-ci.yml
```

You may adjust the structure when technically necessary, but document important changes in `docs/ARCHITECTURE.md`.

Do not create empty folders without purpose.

---

# 6. GIT AND VERSION CONTROL

Initialize a Git repository.

Create a professional `.gitignore` file specifically for Godot 4.

Use this baseline:

```gitignore
# Godot 4 generated cache and imported assets
.godot/

# Godot editor and temporary files
.import/
.export/
export.cfg
export_presets.cfg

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

Review the ignore rules against the actual Godot version and project.

Important:

- Never ignore source assets.
- Never ignore `.tscn`, `.tres`, `.gd`, `.gdshader`, `.godot`, or project configuration files.
- Do not ignore `.godot/` source files; only the generated `.godot/` cache directory should be ignored.
- Never commit credentials, API keys, personal data, or local secrets.
- Keep reproducible project assets and source files under version control.
- Keep export presets when they are non-sensitive and useful for the team.
- Explain which generated files should not be committed.

Create `.gitattributes` with suitable text-file handling and consistent line endings.

Create `.editorconfig` for consistent formatting.

### Initial Git commits

Use logical commits:

1. `chore: initialize Godot project structure`
2. `feat: implement player movement`
3. `feat: implement deterministic echo system`
4. `feat: add puzzle interaction framework`
5. `feat: add speedrun timing system`
6. `feat: create first playable vertical slice`

Do not commit broken or untested code.

---

# 7. PLAYER MOVEMENT SYSTEM

Implement Mira as a responsive precision-platforming character.

Use `CharacterBody2D` for the player.

Required abilities:

- Horizontal movement.
- Acceleration and deceleration.
- Maximum horizontal speed.
- Ground friction.
- Variable jump height.
- Coyote time.
- Jump buffering.
- Air control.
- Controlled landing.
- Momentum preservation.
- Checkpoint respawn.
- Death and reset handling.

### Movement requirements

Movement must feel responsive and consistent.

Provide configurable parameters:

```gdscript
@export var max_speed: float
@export var acceleration: float
@export var deceleration: float
@export var jump_velocity: float
@export var gravity: float
@export var air_control: float
@export var coyote_time: float
@export var jump_buffer_time: float
```

Do not scatter hardcoded physics values across multiple scripts.

Create a central movement configuration resource.

### Movement quality

- No unexpected movement jitter.
- No accidental double jumps.
- Predictable collision behavior.
- Consistent landing detection.
- No uncontrolled momentum changes.
- Support keyboard and controller.
- Allow movement parameters to be tuned without rewriting logic.

Critical gameplay physics should use a controlled, fixed-step implementation where practical.

Do not rely on uncontrolled `RigidBody2D` simulation for the core movement or echo replay system.

Document the limits of cross-platform physics determinism.

---

# 8. ECHO RECORDING AND REPLAY SYSTEM

This is the most important system in the game.

Implement a robust recording and playback architecture.

### Recording

The echo device must record a short sequence of Mira's actions.

Record the information required to reproduce gameplay accurately:

- Movement input.
- Horizontal movement.
- Jump input.
- Interactions.
- Relevant movement state.
- Position and timing information where needed.
- Required puzzle events.

Use a well-defined data structure.

Do not simply duplicate Mira's current position every frame without considering gameplay interactions.

### Playback

The echo must:

- Reproduce the recorded actions in the correct order.
- Follow the same movement rules.
- Interact with compatible puzzle objects.
- Activate pressure switches.
- Operate remote mechanisms.
- Create temporary platforms when specified.
- Display the next recorded action.
- Clearly communicate playback status.

### Echo states

Implement:

- Idle.
- Recording.
- Playing.
- Paused.
- Blocked.
- Completed.
- Failed.

### Determinism

Echo playback must be reproducible under the same game build and gameplay conditions.

Requirements:

- Use a controlled physics tick.
- Store recording timestamps or physics-frame indices.
- Avoid depending on render-frame timing.
- Define how collision and blocked playback are handled.
- Avoid uncontrolled random behavior in critical puzzle systems.
- Ensure reset and replay return the system to a known state.
- Create automated tests for repeatability.

The echo cannot improvise. It must repeat exactly the recorded action sequence.

### Visual design

- Translucent duplicate of Mira.
- Pale cyan outline.
- Subtle trailing particles.
- Playback indicator.
- Different visuals for blocked, paused, and successful playback.

---

# 9. PUZZLE SYSTEM

Create reusable puzzle components.

Required objects:

1. Pressure switches.
2. Timed gates.
3. Temporary platforms.
4. Moving platforms.
5. Gravity switches.
6. Gravity wells.
7. Rotating mirrors.
8. Light receivers.
9. Momentum launch surfaces.
10. Checkpoints.
11. Puzzle reset mechanisms.

### Puzzle architecture

Each puzzle should have:

- Clear input conditions.
- Clear output behavior.
- Active and inactive states.
- Echo interaction support where appropriate.
- Reset behavior.
- Visual feedback.
- Audio feedback.
- Configurable parameters.

Use reusable scenes and scripts rather than creating a separate hardcoded system for every puzzle room.

A puzzle must explain its rules visually.

The player should understand why a solution succeeds or fails.

---

# 10. SPEEDRUN SYSTEM

Speedrunning is a core part of the game, not an optional feature.

Implement:

### Room timer

- Starts at the defined room-start event.
- Stops at the room-completion event.
- Displays elapsed time.
- Supports room reset.
- Does not accidentally reset during ordinary movement.

### Full-run timer

Track total time across rooms and chapters.

### Personal best

Save the player's best time for each room.

### Ghost system

Display the player's previous best movement path.

Requirements:

- Translucent appearance.
- Does not interfere with collision.
- Does not activate switches.
- Does not affect puzzles.
- Can be enabled or disabled.

### Split times

Track:

- Individual room times.
- Chapter times.
- Full-run times.

### Medal system

Implement configurable medal thresholds:

- Bronze.
- Silver.
- Gold.
- Optional perfect or expert medal.

Evaluate performance using:

- Completion time.
- Number of actions where applicable.
- Optional collectibles.

Do not hardcode medal thresholds inside UI scripts.

### Practice mode

Allow:

- Room restart.
- Checkpoint restart.
- Echo-step inspection.
- Timer display.
- Independent room practice.

### Leaderboard preparation

Design the data structures so online leaderboards can be added later.

Do not invent an online service or implement insecure leaderboard submission.

---

# 11. GAME UI AND UX

Create a professional, readable interface consistent with the art direction.

### Main menu

Include:

- New Game.
- Continue.
- Level Select.
- Practice Mode.
- Settings.
- Credits.
- Quit.

### In-game HUD

Display:

- Room timer.
- Current chapter and room.
- Echo recording state.
- Echo playback state.
- Checkpoint information.
- Optional collectible progress.
- Speedrun split information.

### Pause menu

Include:

- Resume.
- Restart Room.
- Settings.
- Return to Main Menu.

### Results screen

Display:

- Completion time.
- Personal best.
- Medal earned.
- Action count where supported.
- Collectibles.
- Restart.
- Continue.

### Settings

Include:

- Master volume.
- Music volume.
- SFX volume.
- Fullscreen.
- Resolution.
- VSync.
- Screen shake toggle.
- Ghost visibility.
- Control remapping.
- Accessibility options.

### UI principles

- Consistent typography.
- Clear visual hierarchy.
- Keyboard navigation.
- Controller navigation.
- Readable text.
- No overlapping interface elements.
- Proper scaling.
- Clear interaction feedback.

Use reusable UI components.

---

# 12. ART AND VISUAL DIRECTION

The art style is atmospheric 2D fantasy science fiction.

### Color palette

- Deep indigo.
- Midnight blue.
- Pale cyan.
- Violet.
- Muted cream for Mira's clothing.

### Visual elements

- Floating architecture.
- Luminous crystals.
- Geometric mechanisms.
- Ancient machinery.
- Cosmic void backgrounds.
- Restrained particle effects.
- Strong character silhouettes.

### Readability

Interactive objects must clearly communicate:

- Inactive.
- Active.
- Blocked.
- Timed.
- Echo-operated.

Do not let visual effects hide hazards or platforms.

### Asset policy

- Do not download copyrighted game assets.
- Do not use unlicensed character sprites.
- Keep assets organized by character, environment, object, and UI category.
- Use original assets or properly licensed assets.
- Use clean placeholder graphics when final art is unavailable.
- Keep placeholders easy to replace.
- Do not pretend placeholder artwork is final production art.

Use consistent pixel density, scale, and animation conventions if pixel art is chosen.

Do not mix incompatible art styles.

---

# 13. CAMERA AND LEVEL DESIGN

Create a reusable 2D camera system.

Requirements:

- Smooth camera follow.
- Configurable dead zone.
- Camera limits.
- Room boundaries.
- Controlled camera transitions.
- No camera jitter.
- Optional camera look-ahead.

### Level structure

Each room should be a compact puzzle chamber.

A room must have:

1. A clear starting point.
2. A readable objective.
3. A sequence of obstacles and puzzles.
4. One or more possible routes.
5. A clear completion condition.
6. A reset or checkpoint strategy.
7. Optional advanced route opportunities.

Create reusable room templates.

Do not build enormous levels that hide puzzle information.

### Difficulty progression

- Prologue: Basic movement.
- Chapter I: Echo recording and replay.
- Chapter II: Gravity, mirrors, and momentum.
- Chapter III: Multiple echoes and advanced combined systems.

Introduce one new puzzle rule at a time.

---

# 14. MISSION AND STORY SYSTEM

Implement a data-driven mission framework.

A mission definition should support:

- Mission ID.
- Mission title.
- Chapter.
- Description.
- Objectives.
- Completion conditions.
- Unlock conditions.
- Collectibles.
- Dialogue references.
- Cinematic references.
- Reward.
- Associated level scene.

Implement the missions from the narrative document.

### Prologue

- P01 — The Falling World.
- P02 — The Forgotten Path.
- P03 — The Observatory Entrance.

### Chapter I — The First Echo

- C1-M01 — The Forgotten Observatory.
- C1-M02 — The Silent Bridge.
- C1-M03 — The Observatory Guardian.
- C1-M04 — The First Memory.

Side missions:

- The Missing Surveyor.
- A Message in the Wind.
- Forgotten Mechanisms.

### Chapter II — The Broken Engines

- C2-M01 — The Gravity Gardens.
- C2-M02 — The Mirror Cathedral.
- C2-M03 — The Suspended Archives.
- C2-M04 — The Gravity Engine.
- C2-M05 — The Hidden Truth.

Side missions:

- The Garden's Last Seed.
- The Three Reflections.
- Voices of Orra.
- The Lost Engineer.

### Chapter III — The Makers' Last Experiment

- C3-M01 — The Edge of the Void.
- C3-M02 — The City That Remembers.
- C3-M03 — The Last Experiment.
- C3-M04 — The Warden.
- C3-M05 — The Final Choice.

Side missions:

- The Last Cartographer.
- The Family Portrait.
- The Makers' Promise.
- The Final Challenge.

Implement the complete mission data structure, but develop actual playable rooms incrementally.

Do not mark missions as completed when their real objectives have not been implemented.

---

# 15. DIALOGUE AND CINEMATICS

Create reusable dialogue and cinematic systems.

### Dialogue system

Support:

- Character name.
- Dialogue text.
- Multiple dialogue lines.
- Dialogue progression.
- Character portraits.
- Optional typing effect.
- Skip functionality.
- Dialogue events.
- Localization-ready text structure.

Keep dialogue content separate from dialogue presentation.

Use the exact dialogue in the narrative document where provided.

### Cinematic system

Support:

- Camera movement.
- Character positioning.
- Character animation.
- Dialogue events.
- Scene transitions.
- Audio events.
- Skip functionality.
- Event sequencing.

Create the cinematic sequence structure from the narrative document.

Cinematics must not interrupt competitive speedrun attempts unnecessarily.

---

# 16. BOSS SYSTEM

Create reusable boss encounter architecture.

Bosses are puzzle encounters, not conventional health-bar combat.

### Boss 01 — The Sentinel of Time

Mechanics:

- Movement pattern observation.
- Echo sequence reproduction.
- Simultaneous switch activation.
- Final alignment puzzle.

### Boss 02 — The Architect of Gravity

Mechanics:

- Gravity changes.
- Moving platforms.
- Momentum transfer.
- Three-core synchronization.

### Boss 03 — The Warden

Mechanics:

- Repeating movement patterns.
- Gravity manipulation.
- Mirror reflection.
- Multiple echoes.
- Timed mechanisms.
- Final synchronization.

Boss architecture must support:

- Multiple phases.
- Phase transitions.
- Puzzle objectives.
- Dialogue events.
- Reset behavior.
- Completion conditions.
- Clear visual and audio feedback.

Do not implement fake boss combat using arbitrary damage values.

---

# 17. SAVE SYSTEM AND GAME PROGRESSION

Implement a reliable local save system.

Save:

- Current chapter.
- Unlocked missions.
- Completed missions.
- Side mission progress.
- Checkpoint.
- Collectibles.
- Personal bests.
- Medal results.
- Settings.
- Story decisions.
- Ending reached.

Requirements:

- Versioned save data.
- Safe loading.
- Validation of loaded data.
- Reasonable error handling.
- Graceful behavior when a save file is missing.
- Protection against corrupt save data where practical.

Do not save temporary runtime objects or entire scene trees.

---

# 18. PERFORMANCE AND PRODUCTION QUALITY

Target smooth gameplay at 60 FPS on typical PC hardware.

Requirements:

- Avoid unnecessary per-frame processing.
- Use object reuse when justified.
- Avoid excessive physics bodies.
- Avoid expensive visual effects.
- Avoid unnecessary allocations in hot gameplay loops.
- Use signals responsibly.
- Profile before optimizing.
- Keep memory usage reasonable.
- Avoid unnecessary plugins.
- Avoid large monolithic scripts.

The game should remain responsive during complex echo playback.

Do not claim the game is production-ready merely because it runs once.

---

# 19. TESTING AND QUALITY ASSURANCE

Create a testing strategy.

Test the following systems:

### Player

- Movement.
- Jumping.
- Coyote time.
- Jump buffering.
- Landing.
- Death.
- Checkpoints.

### Echo

- Recording.
- Playback.
- Interaction.
- Blocked playback.
- Reset.
- Repeated playback consistency.

### Puzzle

- Pressure switch.
- Timed gate.
- Moving platform.
- Gravity switch.
- Mirror.
- Temporary platform.

### Speedrun

- Room timer.
- Run timer.
- Splits.
- Personal best.
- Medal evaluation.
- Ghost playback.

### Save system

- New save.
- Load save.
- Missing save.
- Invalid data.
- Version migration.

### Scene and UI

- Main menu.
- Pause.
- Restart.
- Level transitions.
- Settings.
- Results.

Use automated tests where practical and create manual test checklists for visual and gameplay behavior.

Run Godot headless validation when available.

For example:

```bash
godot --headless --editor --path . --quit
```

Use the installed Godot executable name and supported options.

Fix parser errors, missing resources, invalid scene references, and runtime errors before declaring a milestone complete.

---

# 20. CONTINUOUS INTEGRATION

Create a GitHub Actions workflow for Godot project validation.

The workflow should:

1. Check out the repository.
2. Install or obtain a compatible stable Godot 4.x executable.
3. Import project resources.
4. Run headless project validation.
5. Run automated tests when available.
6. Report failures clearly.

Do not make the workflow depend on unavailable proprietary tools.

Keep CI configuration documented.

---

# 21. README AND DOCUMENTATION

Create a useful `README.md` containing:

- Game overview.
- Screenshots section.
- Features.
- Godot version.
- Installation instructions.
- How to run the project.
- Controls.
- Project structure.
- Development status.
- Testing instructions.
- Git workflow.

Create:

### `docs/ARCHITECTURE.md`

Explain the project architecture, autoloads, signals, scenes, and resources.

### `docs/GAMEPLAY_SYSTEMS.md`

Explain movement, echo recording, replay, puzzle interactions, and speedrun systems.

### `docs/LEVEL_DESIGN.md`

Explain room structure, checkpoints, puzzle readability, and route optimization.

### `docs/ART_GUIDELINES.md`

Explain the visual identity, palette, asset naming, animation, and readability.

### `docs/TESTING.md`

Explain how to run automated and manual tests.

### `docs/ROADMAP.md`

Track milestones, implemented features, remaining work, and known issues.

Keep documentation synchronized with actual implementation.

---

# 22. PRODUCTION DEVELOPMENT PHASES

Do not attempt to build every chapter simultaneously.

Use the following milestones.

## MILESTONE 0 — Project Foundation

Tasks:

- Inspect both source documents.
- Confirm Godot 4.x stable version.
- Create project.godot.
- Create project folders.
- Configure rendering.
- Configure input actions.
- Create .gitignore.
- Create .gitattributes.
- Create .editorconfig.
- Initialize Git.
- Create README.
- Create architecture documentation.

Deliverable: A clean Godot project that opens without errors.

## MILESTONE 1 — Player Controller

Tasks:

- Implement Mira.
- Implement movement.
- Implement jumping.
- Implement variable jump height.
- Implement coyote time.
- Implement jump buffering.
- Implement camera.
- Implement death and checkpoints.

Deliverable: A playable movement test room.

## MILESTONE 2 — Echo System

Tasks:

- Implement recording.
- Implement action data.
- Implement playback.
- Implement interaction replay.
- Implement visual echo states.
- Implement reset.
- Test repeatability.

Deliverable: A functional recording and replay system.

## MILESTONE 3 — First Puzzle Framework

Tasks:

- Implement pressure switches.
- Implement timed gates.
- Implement temporary platforms.
- Implement moving platforms.
- Implement puzzle reset.
- Implement multiple solutions.

Deliverable: A complete puzzle chamber.

## MILESTONE 4 — Speedrun Framework

Tasks:

- Room timer.
- Total run timer.
- Personal best.
- Split times.
- Medal system.
- Ghost system.
- Practice mode.

Deliverable: A functional speedrun room.

## MILESTONE 5 — First Playable Vertical Slice

Create a complete playable prototype containing:

- Mira.
- One environment.
- One puzzle chamber.
- One pressure switch.
- One timed gate.
- Echo recording.
- Echo replay.
- Two possible solutions.
- Room timer.
- Checkpoint.
- Room completion.
- Results screen.

The player must be able to complete the room using two different routes with different completion times.

Deliverable: A playable, testable vertical slice.

## MILESTONE 6 — Chapter I

Develop:

- The Forgotten Observatory.
- The Silent Bridge.
- The Observatory Guardian.
- The First Memory.
- Sentinel of Time boss encounter.
- Chapter I side missions.
- Dialogue and cinematics.

Deliverable: Complete Chapter I gameplay.

## MILESTONE 7 — Chapter II

Develop:

- Gravity Gardens.
- Mirror Cathedral.
- Suspended Archives.
- Gravity Engine.
- Hidden Truth.
- Architect of Gravity boss.
- Side missions.
- Dialogue and cinematics.

Deliverable: Complete Chapter II gameplay.

## MILESTONE 8 — Chapter III

Develop:

- Edge of the Void.
- City That Remembers.
- Last Experiment.
- Warden encounter.
- Final Choice.
- Both endings.
- Side missions.
- Final cinematics.

Deliverable: Complete main-story experience.

## MILESTONE 9 — Production Polish

Tasks:

- Final artwork.
- Animation.
- Sound effects.
- Music.
- UI polish.
- Accessibility.
- Performance profiling.
- Save system validation.
- Speedrun validation.
- Bug fixing.
- Export configuration.
- Release documentation.

Deliverable: Release candidate.

---

# 23. STRICT DEVELOPMENT RULES

Follow these rules throughout the project.

1. Do not generate the entire game in one giant script.
2. Do not leave important gameplay features as TODO comments.
3. Do not create fake systems that only look functional.
4. Do not use placeholder logic for core movement or echo replay.
5. Do not create duplicate systems for the same responsibility.
6. Do not silently remove existing functionality.
7. Do not overwrite project files without understanding their purpose.
8. Do not introduce external dependencies without a reason.
9. Do not ignore parser warnings or runtime errors.
10. Do not report tests as passed unless they were actually executed.
11. Do not claim a feature is complete if it is only partially implemented.
12. Do not create assets with inconsistent scale or art direction.
13. Do not make puzzle rules dependent on hidden or arbitrary conditions.
14. Do not break previously completed milestones when adding new features.
15. Keep the project runnable after each milestone.

When something is ambiguous, choose a conservative, maintainable implementation and document the decision. Ask me when the decision would materially affect gameplay, architecture, or story.

---

# 24. FIRST EXECUTION INSTRUCTIONS

Start working now.

Follow this exact order:

**STEP 1:** Inspect the workspace and both game design documents.

**STEP 2:** Verify the installed Godot version and available tools.

**STEP 3:** Create the complete project folder structure.

**STEP 4:** Configure project.godot, input actions, rendering, and window settings.

**STEP 5:** Create the production Git files, including .gitignore, .gitattributes, and .editorconfig.

**STEP 6:** Initialize Git and create the initial commit.

**STEP 7:** Implement the first player controller.

**STEP 8:** Implement and test the echo recording and replay system.

**STEP 9:** Implement the first puzzle chamber.

**STEP 10:** Implement the timer and speedrun functionality.

**STEP 11:** Build the first playable vertical slice.

**STEP 12:** Run the project and validate every implemented feature.

**STEP 13:** Update documentation and roadmap.

Do not stop after creating the directory structure. Build working features.

However, do not jump ahead to Chapters II and III before the vertical slice has been tested.

---

# 25. FINAL REPORT AFTER EACH MILESTONE

After completing each milestone, provide a report containing:

1. What was implemented.
2. Files and scenes created.
3. Architecture decisions.
4. Features that work.
5. Tests executed.
6. Test results.
7. Known bugs.
8. Remaining tasks.
9. How to launch and test the project.
10. Recommended next milestone.

Maintain a checklist in `docs/ROADMAP.md`.

Clearly distinguish:

- Completed.
- In progress.
- Not implemented.
- Blocked.
- Needs testing.

---

# FINAL OBJECTIVE

Build a professional, maintainable, scalable Godot 4.x game project for **Echoes of the Void**.

The project must prioritize:

- Excellent precision movement.
- Reliable echo recording and replay.
- Deterministic puzzle behavior.
- Multiple puzzle solutions.
- Advanced speedrunning systems.
- Clean architecture.
- Reusable scenes and components.
- Strong visual readability.
- Maintainable production code.
- Reliable testing and Git version control.

The first priority is a genuinely playable vertical slice, not a collection of empty folders or impressive-looking placeholder screens.

Start by inspecting the workspace and the two source documents. Then begin Milestone 0 and continue through the first playable vertical slice.

**Work like a professional game development team preparing a real commercial game, not like a code generator producing a quick demo.**