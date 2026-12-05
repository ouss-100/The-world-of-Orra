# Level Design

Rules for building rooms, chapters and boss arenas.

## 1. Principles

1. Every room has one clear objective the player can read in seconds.
2. A room teaches **one new idea at a time**.
3. Every room has at least two routes: a safe route and a fast route.
4. Failure teaches. The player should always understand why they failed.
5. Never build large levels that hide puzzle information.
6. Scenery stays low contrast so mechanisms stand out.

## 2. Standard room template (reusable scene)

| Item | Rule |
| --- | --- |
| Size | Up to 30 x 17 tiles (one screen at 1920 x 1080) |
| Boss arena | Up to 40 x 20 tiles |
| Entrance | A Loom beacon (M13) |
| Exit | An exit door (M14) that opens when the goal is met |
| Objective | Readable from the entrance |
| Obstacles | An ordered sequence of obstacles |
| Routes | One or more routes plus optional advanced routes |
| Reset | A reset or checkpoint strategy documented in `LevelData` |
| Metadata | `LevelData` Resource: ID, name, chapter, par times, medal thresholds, solution notes |

## 3. Room lifecycle

1. **Enter:** Mira appears at the beacon; room timer is armed.
2. **Start:** the timer starts on the room-start event (first input or first step past the beacon; decided per room).
3. **Play:** puzzles run on fixed loops.
4. **Complete:** exit door opened and passed; timer stops.
5. **Results:** time, personal best, medal, actions, collectibles.
6. **Reset:** any time, instant, restores every puzzle to its initial state.

## 4. Chapter progression (one new rule at a time)

| Ch | Title | Rooms (proposal) | New rule |
| --- | --- | --- | --- |
| I | The First Echo | 16 | Echo recording and replay |
| II | The Broken Engines | 36 | Gravity wells, mirrors, momentum |
| III | The Makers' Last Experiment | 18 | Multiple echoes, echo platforms, scan beams |
| IV | The Underside | 14 plus boss | Combat basics: parry, dodge, first combos |
| V | The Drowned Fleet and the Slanted Reach | 20 | Weapon swapping, reflecting beams, gravity in combat |
| VI | The Hollow Court | 20 | Time-stop zones, delayed hits, combat plus puzzles |
| VII | The Last Resonance | 24 | Everything combined |

Total target: about 148 standard rooms. Counts are proposals.

## 5. Room types

| Type | Purpose |
| --- | --- |
| Teaching room | Introduces a rule with no punishment |
| Test room | Uses the rule with one twist |
| Combination room | Mixes rules from earlier rooms |
| Gauntlet room | Short, hard, speedrun-friendly |
| Combat room (IV+) | Enemies plus one echo puzzle job |
| Boss arena | Phases, camera framing, reset beacons |
| Hub or rest room | Dialogue, shops of information, no hazards |
| Secret room | Found with Nox's scan pings |

## 6. Readability rules

- Mechanisms use the standard state key; colour is never the only cue.
- Scenery is darker and less saturated than mechanisms.
- Effects never hide hazards or platforms.
- Hazards are always visible at least 0.5 s before they can hurt.
- Moving parts show their path (rail, arc, ring) so loops can be read.
- The echo's cyan, enemies' violet-amber and the ghost's white-blue never mix.

## 7. Checkpoint strategy

- Beacon at every room entrance.
- Mid-room beacon in rooms longer than 20 seconds of expected play.
- Boss arenas: a beacon before each phase.
- Respawn takes under one second and resets puzzles to their initial state.

## 8. Camera

- Smooth follow with a configurable dead zone and optional look-ahead.
- Hard limits at room boundaries; controlled transitions between rooms.
- No jitter. Boss arenas keep the boss and the main puzzle mechanism visible.
- Camera shake obeys the screen-shake accessibility toggle.

## 9. Tile and scale grid

- Tile size 64 x 64 px. A 1920 x 1080 screen shows about 30 x 17 tiles.
- Mira is about 2 tiles tall in a 256 x 256 frame; reach and jump distances in tiles are in `GAMEPLAY_SYSTEMS.md` and `COMBAT_SYSTEMS.md`.
- Jump gaps are designed from the movement numbers with a safety margin for the safe route and no margin for the fast route.

## 10. Par times and medals

For each room:

1. Record the designer's safe-route time and fast-route time.
2. Gold is slightly slower than the fast route; Silver and Bronze scale from the safe route.
3. Store thresholds in `LevelData`. Never in UI.
4. Playtesters refine them after Milestone 5.

## 11. Level documentation template

Copy this block into each room's notes in `resources/levels/` or a design sheet:

| Field | Content |
| --- | --- |
| Room ID | `c<chapter>_r<room>` |
| Name | Mission-linked name |
| Mission | Mission ID this room belongs to |
| New idea | The one thing it teaches |
| Mechanisms | IDs used |
| Safe route | Short description and time |
| Fast route | Short description and time |
| Echo plan | What the echo does and when |
| Enemies (IV+) | Types and positions |
| No-hit route (IV+) | Description |
| Collectibles | What and where |
| Par and medal times | Bronze, Silver, Gold |
| Test status | Playtested, verified solvable |

## 12. Validation checklist for every new room

- [ ] Starts at a beacon and ends at an exit door.
- [ ] Objective is readable.
- [ ] At least two routes tested.
- [ ] Every mechanism shows all five states.
- [ ] No hidden or arbitrary rules.
- [ ] Reset restores the initial state.
- [ ] Echo repeatability test passes where an echo is used.
- [ ] Enemy rooms: no-hit route proven.
- [ ] Medal times recorded.
- [ ] Runs at 60 FPS.
- [ ] Mission data matches the canonical document.

## 13. Chapter pacing notes

| Ch | Pacing |
| --- | --- |
| I | Gentle. Long teaching, no failure pressure. The first echo moment must feel magical |
| II | Rising precision. Gravity and mirrors are introduced separately, then combined |
| III | Tense. Scan beams create time pressure; end builds towards Mira's death |
| IV | Quiet and dangerous. Underside rooms are dim; combat is introduced slowly with Lyra |
| V | Variety. Two new weapons, so rooms test swapping |
| VI | Strange. Time-stop zones change the rhythm of rooms |
| VII | Summary and test. Three trials, then the Warden |
