# Roadmap

Fifteen milestones. Complete each one and keep the project runnable. Do not start Milestone 9 before Milestone 5 is tested, and do not start Chapter IV before Milestone 9 passes its tests.

## Status legend

| Status | Meaning |
| --- | --- |
| Not implemented | Nothing built |
| In progress | Work started |
| Needs testing | Built, tests not yet run or not yet passing |
| Completed | Built **and** tests executed and passed |
| Blocked | Waiting on a decision or dependency |

## Milestone table

| # | Milestone | Deliverable | Status |
| --- | --- | --- | --- |
| 0 | Project foundation | Clean Godot project, docs, Git, input actions | Not implemented |
| 1 | Player controller | Movement test room, camera, death, checkpoints | Not implemented |
| 2 | Echo system | Recording, playback, states, reset, repeatability tests | Not implemented |
| 3 | Puzzle framework | Plates, timed gates, echo and moving platforms, reset, two solutions | Not implemented |
| 4 | Speedrun framework | Timers, bests, splits, medals, ghost, practice mode | Not implemented |
| 5 | **First playable vertical slice** | One room, two routes, results screen | Not implemented |
| 6 | Chapter I | 16 rooms, Vigil, side missions, dialogue, cinematics | Not implemented |
| 7 | Chapter II | 36 rooms, Thornwheel, Lumen, side missions | Not implemented |
| 8 | Chapter III | 18 rooms, Redactor, Chorus, Mira's death cinematic | Not implemented |
| 9 | **Combat framework** | Combat test room: Lantern Knife, Hollow Echo, parry, dodge, combo and echo-vs-enemy tests | Not implemented |
| 10 | Chapter IV | Understory, revival, Lantern Knife, Understudy | Not implemented |
| 11 | Chapter V | Plumb Spear, Prism Chakram, hybrid bosses, weapon swap | Not implemented |
| 12 | Chapter VI | Hourglass Gauntlets, time-stop zones, Aven, the Name choice | Not implemented |
| 13 | Chapter VII | Three trials, Meridian Sword, Warden, both endings | Not implemented |
| 14 | Production polish | Final art, animation, audio, accessibility, profiling, export, release docs | Not implemented |

## Milestone details

### Milestone 0: Project foundation
- Godot project opens with no errors; window 1920 x 1080; 2D renderer.
- Folder structure for Milestones 0 to 5 created.
- Input actions defined (see `INPUT_MAP.md`).
- `.gitignore`, `.gitattributes`, `.editorconfig`, Git initialised, first commit.
- Six autoload scripts created and registered.
- **Exit criteria:** headless validation clean; commit `chore: initialize Godot project structure`.

### Milestone 1: Player controller
- `MovementConfig` Resource; Mira scene with all movement abilities.
- Test room with ledges, gaps and a checkpoint.
- Camera with dead zone and limits.
- **Exit criteria:** movement tests pass; manual feel checklist done.

### Milestone 2: Echo system
- `EchoRecorder`, `EchoPlayback`, states, visuals (placeholder), reset.
- 360-tick recording, drift checkpoints every 30 ticks.
- **Exit criteria:** 100-run repeatability test passes.

### Milestone 3: Puzzle framework
- `PuzzleStateComponent` with the five states.
- M01 to M05, M13, M14.
- A room with two valid solutions.
- **Exit criteria:** puzzle tests pass in all states.

### Milestone 4: Speedrun framework
- Room timer, run timer, splits, personal best, medals, ghost, practice mode.
- **Exit criteria:** timer and medal tests pass.

### Milestone 5: First playable vertical slice
- One polished room with two routes and a results screen.
- **Exit criteria:** playtested by at least three people; feel, readability and speedrun value confirmed. Report and stop for review.

### Milestones 6 to 8: Chapters I to III
- All rooms, bosses, side missions, dialogue and cinematics per `STORY_AND_MISSIONS.md`.
- Chapter III ends with the scripted death cinematic.
- Scan beams, echo platforms and multiple echoes arrive in Chapter III.

### Milestone 9: Combat framework
- Components: `HealthComponent`, `HitboxComponent`, `HurtboxComponent`, `WeaponController`, `ComboController`, `ParryController`, `EnemyStateMachine`.
- Combat test room: Lantern Knife and Hollow Echo.
- **Exit criteria:** frame data, combo, input buffer, hitstop and the echo-rule tests all pass.

### Milestones 10 to 13: Chapters IV to VII
- One chapter per milestone as in the table. Each chapter introduces one rule at a time.
- Chapter VII ends with the final choice and both endings.

### Milestone 14: Production polish
- Replace placeholders with approved art; audio pass; accessibility pass; profiling; export presets; release docs.

## Checklist (maintain after each milestone)

### Completed
- (none yet)

### In progress
- (none yet)

### Needs testing
- (none yet)

### Not implemented
- Milestones 0 to 14

### Blocked
- Features that depend on open decisions (see `DESIGN_CONFLICTS.md`): final Keeping slot count, maximum simultaneous echoes, weapon-action repeat on objects, final tuning numbers.

## Dependencies between milestones

```
0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> 11 -> 12 -> 13 -> 14
```

Art generation can run in parallel from Milestone 1 using the prompt books, with placeholders in the game until each asset is approved.

## Risk list

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Echo determinism breaks across hardware | Puzzles fail for some players | Fixed tick, no randomness, drift checks; document limits |
| Combat feels slow for speedrunners | Pillar 8 broken | No-hit routes, Clean medal, short fights |
| AI art style drift | Inconsistent look | Approved references, one cleaning pass, ASSET_LOG |
| Scope too big | Delays | Vertical slice first; chapters one at a time |
| Story and data diverge | Wrong missions | Missions as data from the canonical document; conflicts logged |
| AI tool licence changes | Cannot ship art | Verify and log terms for each asset |

## Release checklist (Milestone 14)

- [ ] All 15 milestones Completed.
- [ ] Both endings tested.
- [ ] Final art replaces all placeholders.
- [ ] Audio mixed and approved.
- [ ] Accessibility options working.
- [ ] 60 FPS on target hardware.
- [ ] Export presets tested; no credentials in the repository.
- [ ] Asset licences verified and logged.
- [ ] Release notes and README updated.
