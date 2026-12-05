# Echoes of the Void: Documentation Index

This folder is the working documentation for the project. It describes **how the game is built**. The story, the characters and the art prompts live in `source/`.

## How to read these documents

1. Start with `source/README_SOURCE_DOCS.md` to see which source file wins when two disagree.
2. Read `ARCHITECTURE.md`, then the system documents that match the milestone you are working on.
3. Check `DESIGN_CONFLICTS.md` before building any feature that touches an open decision.
4. Update the matching document in the same commit as the change. Documentation that disagrees with the code is a bug.

## Document map

| File | What it answers | Main audience |
| --- | --- | --- |
| `ARCHITECTURE.md` | Folder layout, autoloads, signals, components, collision layers, naming | Programmers |
| `GAMEPLAY_SYSTEMS.md` | Movement, echo, puzzles, speedrun systems | Programmers, designers |
| `COMBAT_SYSTEMS.md` | Weapons, combos, enemies, bosses, frame data, the echo rule | Programmers, designers |
| `LEVEL_DESIGN.md` | Room template, checkpoints, readability, routes, chapter progression | Level designers |
| `ART_GUIDELINES.md` | Palette, colour language, asset naming, AI art workflow, asset log | Artists, technical artists |
| `AUDIO_GUIDELINES.md` | Music, sound effects, ambience, buses, mixing, accessibility | Audio, programmers |
| `TESTING.md` | Test strategy, required automated tests, manual checklists, headless commands | Everyone |
| `ROADMAP.md` | The 15 milestones, status checklist, exit criteria | Everyone |
| `DESIGN_CONFLICTS.md` | Open decisions, resolved conflicts, superseded material | Everyone |
| `DATA_SCHEMAS.md` | Fields of every Resource type (weapons, combos, enemies, bosses, missions, medals, levels, dialogue) | Programmers, designers |
| `SAVE_SYSTEM.md` | Save file contents, versioning, validation, migration | Programmers |
| `INPUT_MAP.md` | Input actions, default bindings, remapping rules | Programmers, UX |
| `UI_UX.md` | Menus, HUD, level map, results, final choice, accessibility | UI developers |
| `STORY_AND_MISSIONS.md` | How the story and missions are implemented as data | Programmers, writers |

## Conventions used in every document

- **Proposal** means a number or rule that is a starting value and must be tuned in playtests. All stats, frame data, times and room counts are proposals unless a document says otherwise.
- **Contract** means a rule that must not change without updating every document and test that depends on it. The collision layers and the echo rule are contracts.
- Time is written in seconds or in physics ticks (60 per second). Distances are written in tiles (64 px) unless marked px.
- Identifiers are written in `code style`. Mechanism IDs (M01 to M16) match the map-element prompt book. Mission IDs use `M<chapter>.<n>` for main missions and `S<chapter>.<n>` for side missions.

## Keeping documents in sync

| When you change... | Update... |
| --- | --- |
| A collision layer, an autoload or a component | `ARCHITECTURE.md`, `TESTING.md` |
| Movement, echo, puzzle or speedrun behaviour | `GAMEPLAY_SYSTEMS.md`, `TESTING.md` |
| A weapon, combo, enemy or boss | `COMBAT_SYSTEMS.md`, `DATA_SCHEMAS.md` |
| A room rule or chapter progression | `LEVEL_DESIGN.md` |
| A colour, a style rule or an asset | `ART_GUIDELINES.md`, `assets/ASSET_LOG.md` |
| A milestone status | `ROADMAP.md`, `CHANGELOG.md` |
| Anything that contradicts a source document | `DESIGN_CONFLICTS.md` |
