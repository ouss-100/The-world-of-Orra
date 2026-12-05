# Echoes of the Void
## High-Skill 2D Precision Puzzle-Speedrunner

> **Genre:** Precision puzzle-platformer / physics platformer  
> **Audience:** Route optimizers, precision platforming fans, puzzle speedrunners  
> **Core promise:** Solve each room, then discover how to solve it faster, cleaner, and with fewer actions.

![Echoes of the Void concept art](images/03_echoes_of_the_void.png)

## 1. Game Overview
In floating ruins suspended inside a cosmic void, **Mira** discovers a device that records and repeats a short echo of her actions. Echoes can activate mechanisms, create temporary platforms, and coordinate complex routes. The challenge is not only solving a puzzle once, but optimizing movement, echo timing, and route order.

**Design pillars**
- Puzzles with clear rules and multiple solutions.
- Precision movement and timing.
- Replayable rooms built around route optimization.
- Advanced techniques emerging from interacting systems.
- Fair challenges where failure teaches the player something.

## 2. Game Category
- Primary: 2D precision puzzle-platformer.
- Secondary: Physics platformer, time-trial puzzle game.
- Camera: Side-scrolling 2D.
- Mode: Single-player.
- Structure: Compact puzzle chambers grouped into themed worlds, plus expert rooms.

## 3. Time to Complete
Design estimates, to be validated through playtesting.

| Goal | Target |
|---|---:|
| First main-story clear | 6–9 hours |
| All standard rooms and secrets | 10–14 hours |
| Expert solutions and perfect-time medals | 20–35+ hours |
| Competitive mastery | Open-ended |

## 4. Target Platforms
**First target:** PC (Steam), keyboard and controller.

**Potential later targets:** Nintendo Switch / successor platform, PlayStation 5, Xbox Series X|S.

Use deterministic physics so recorded routes behave consistently. Puzzle objects need strong contrast and clear visual states on desktop and handheld displays.

## 5. Game Story
### Summary
The floating world of Orra is held together by ancient gravity engines. As the engines fail, islands drift into the void and inhabitants lose the paths between them. **Mira**, an apprentice cartographer, uses her echo device to restore routes and discovers why the builders erased their own history.

### Detailed Story
**Chapter I — The First Echo:** Mira finds the device in a ruined observatory. Early rooms teach movement, switches, moving platforms, and recording/replaying a short sequence. The echo repeats exactly; it cannot improvise.

**Chapter II — The Broken Engines:** Mira crosses gravity gardens, mirrored halls, and suspended archives. New rules include gravity direction, light reflection, moving platforms, timed gates, and momentum transfer. Echoes activate switches while Mira moves elsewhere.

**Chapter III — The Makers' Last Experiment:** The archives reveal that the builders created echoes to preserve the movements of people lost in a disaster. The engines now replay too many incomplete echoes. Mira must shut down the system and let the islands settle, or stabilize it by preserving only a limited set of memories.

## 6. Art Style
Atmospheric 2D fantasy science-fiction with luminous ruins.
- Deep indigo, midnight blue, pale cyan, and violet.
- Glowing crystals and geometric mechanisms.
- Floating architecture with clear silhouettes.
- Soft backgrounds and restrained particle effects.
- Interactive objects use consistent shapes and light states.
- Echoes appear as translucent afterimages with a distinct outline.

**Readability rule:** Every puzzle element clearly shows inactive, active, blocked, timed, or echo-operated states.

## 7. Core Mechanics
1. **Precision movement:** Run, jump, variable jump height, air control, and controlled landing.
2. **Echo recording:** Record a short sequence of movement and interaction.
3. **Echo replay:** Repeat the sequence exactly to activate mechanisms remotely.
4. **Gravity wells:** Change gravity direction in marked zones.
5. **Momentum transfer:** Use moving platforms and launch surfaces to preserve or redirect speed.
6. **Light reflection:** Rotate mirrors to activate gates and reveal routes.
7. **Timed mechanisms:** Coordinate Mira's movement with echo actions and temporary platforms.
8. **Room optimization:** Find shorter solutions, reduce actions, and beat target times.

### Speedrun systems
- Room timer and cumulative run timer.
- Personal-best ghost showing Mira's previous movement.
- Split times by room and world.
- Medals for time, actions, and optional collectibles.
- Expert rooms with alternate solutions and advanced movement lines.
- Practice mode with room reset and echo-step inspection.
- Planned leaderboards with deterministic simulation and replay validation.

## 8. Character Design
### Mira
- Role: Apprentice cartographer and explorer.
- Silhouette: Agile figure with short cloak and map satchel.
- Key feature: Luminous wrist device used to record echoes.
- Clothing: Practical layered travel outfit in muted blue and cream.
- Animation: Observant while solving puzzles; decisive during jumps and interactions.

### Echo visual design
- Translucent duplicate of Mira with pale cyan outline.
- Subtle trailing particles.
- Playback indicator showing the next recorded action.
- Distinct states for paused, blocked, and successful interaction.

## 9. Prototype Goals & Risks
**First playable:** One chamber, basic movement, one pressure switch, one timed gate, deterministic echo recording/replay, a timer, and two solutions with different completion times.

**Risks:** Echo logic may be confusing; physics exploits may break puzzles; too many mechanics may dilute the design; ghosts may obscure gameplay.

**Mitigations:** Teach recording and replay separately, define movement rules, introduce one new puzzle rule per area, and keep ghosts translucent with clear outlines.

**Success criteria:** Players understand why a solution works; faster routes reward insight and execution; echo playback is deterministic; expert rooms challenge players without hidden rules.
