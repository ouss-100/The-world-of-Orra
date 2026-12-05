# Testing

Strategy, required tests and checklists. **Never report a test as passed unless it was executed.**

## 1. Layers of testing

| Layer | Folder | Purpose |
| --- | --- | --- |
| Unit | `tests/unit/` | One component in isolation (config, parsers, state machines) |
| Integration | `tests/integration/` | Several systems together (echo plus puzzle, enemy plus hitbox) |
| Gameplay | `tests/gameplay/` | Scripted playthroughs of rooms with recorded input |
| Manual | checklists below | Feel, visuals, audio, accessibility |

## 2. Headless validation

Run before every commit and in CI (use the installed executable name):

```bash
godot --headless --editor --path . --quit
```

It must finish with no parser errors, missing resources or invalid scene references. Fix every warning or document why it stays.

## 3. Required automated tests

### Player

- Horizontal acceleration and deceleration reach the configured values.
- Variable jump height: short press gives a lower jump than a held press.
- Coyote time: jump works within the grace window and not after it.
- Jump buffering: early press jumps on landing.
- Landing detection is consistent.
- Death and checkpoint respawn restore state.
- Dodge invulnerability lasts 12 frames; parry window lasts 8 frames; weapon swap is deterministic.

### Echo

- Recording stops at 360 ticks.
- Recorded input plus events produce the expected positions at the drift checkpoints (every 30 ticks).
- Playback uses the same movement code (gravity wells, momentum surfaces, platforms produce identical effects for Mira and the echo).
- Blocked playback enters Blocked and follows the puzzle's rule.
- Reset returns to the known state.
- **Repeatability:** the same recording gives the same result in at least 100 consecutive runs.

### Echo rule (critical, never skip)

- Enemy AI never targets layer 3.
- Enemy hitboxes never mask layer 3; the echo takes no damage from any enemy or boss attack.
- The echo has no hitbox; it deals no damage to any enemy.
- Scan beams delete the echo (state Failed); the void edge removes it.
- The echo repeats a recorded weapon action on puzzle objects only (when the setting is on) and never on enemies.
- With `echo_repeats_weapon_on_objects` off, the echo performs no weapon action at all.

### Combat

- Frame data (startup, active, recovery) of every weapon matches its Resource.
- Combo parsing: every combo triggers with its input and no other.
- Input buffer is exactly 8 frames; hitstop is exactly 3 frames.
- No randomness anywhere: the same inputs always give the same damage and the same enemy behaviour.
- Enemy telegraph lengths match `EnemyData`.
- Enemy loops repeat at their period.
- **Shade** replays Mira's last 180 ticks of input exactly.
- Stagger bars drop by the fixed amounts and boss phases advance only on conditions.
- A no-hit route exists for every boss phase (scripted playthrough).

### Puzzle

- Every mechanism M01 to M16 shows and behaves correctly in all five states.
- Timed mechanisms use the fixed loop; countdown ring matches the real timer.
- Plates hold while Mira or an echo stands on them and release when both leave.
- Mirrors rotate in 22.5-degree steps and light paths are correct.
- Time-stop zone freezes the right objects for 2 seconds.
- Puzzle reset restores the initial state.
- Two routes exist per room (scripted playthrough of each).

### Speedrun

- Room timer starts, stops and resets correctly; cinematics are not counted.
- Run timer and splits sum correctly.
- Personal best is saved only when a run is better.
- Medals use thresholds from `MedalData`, including Clean.
- Ghost has no collisions and activates nothing.

### Save

- New game, load, missing file, invalid file, corrupt file (backup kept).
- Version migration from every older version.
- Story flags: Memory Fragments, Hollow Marks, Aven's name, weapons, combos, ending.
- No runtime objects or scene trees in the file.

### Scene and UI

- Menus open and close; pause and restart work in every state.
- Transitions never leave a stuck screen.
- Settings persist.
- Results screen shows correct data.
- Level map nodes show the correct state (locked, unlocked, in progress, completed, expert, boss).
- Final choice screen shows the correct Keeping slot count.

### Story

- Mira's death and revival sequence changes the weapon list, costume and `combat_enabled` as defined.
- Both endings are reachable; neither is locked behind collecting everything.
- Keeping slot count: 2 (base, open decision) plus 1 per Memory Fragment (up to 3) plus 1 if Aven's name was restored, maximum 6.
- No mission is marked completed unless its real objectives are implemented.

## 4. Manual checklists

### Movement feel

- [ ] Responsive on keyboard and controller.
- [ ] No jitter at the camera edges.
- [ ] Jumps are predictable and repeatable.
- [ ] Landing never feels sticky.

### Echo feel

- [ ] Recording state is always obvious.
- [ ] The echo is clearly different from the ghost and from enemy echoes.
- [ ] Blocked and Failed are understandable at a glance.

### Puzzle fairness

- [ ] The player can tell why a solution failed.
- [ ] No hidden rules.
- [ ] Two routes work.

### Combat feel

- [ ] Hits feel weighty (hitstop).
- [ ] Telegraphs are readable at speed.
- [ ] Parry window feels fair.
- [ ] No-hit route is possible.

### Visuals and accessibility

- [ ] Palette and colour language obeyed.
- [ ] Colour-blind glyph mode works.
- [ ] Reduced flashing mode works.
- [ ] Subtitle size works.

### Audio

- [ ] See `AUDIO_GUIDELINES.md`, section 11.

## 5. Bug report template

| Field | Content |
| --- | --- |
| Title | Short summary |
| Build | Commit or version |
| Platform | OS, hardware |
| Room or boss | ID |
| Steps | Numbered list |
| Expected | |
| Actual | |
| Frequency | Always, sometimes, once |
| Evidence | Screenshot, recording, input log |
| Severity | Blocker, Major, Minor, Cosmetic |

## 6. Definition of done (per milestone)

A milestone is done only when:

1. Headless validation is clean.
2. All automated tests for it pass, **and** were run.
3. The manual checklists for it are done.
4. The project still runs and earlier milestones are not broken.
5. Documentation is updated.
6. Status in `ROADMAP.md` is updated to what is actually true.

## 7. Performance checks

- Profile a busy echo room and a combat room with the most enemies.
- Target 60 FPS on typical PC hardware.
- Record frame time, physics time and memory in `CHANGELOG.md` per milestone.

## 8. Regression policy

Every fixed bug gets a test that would have caught it. Tests are not deleted to make a build pass.
