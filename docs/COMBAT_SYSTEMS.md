# Combat Systems

Deterministic, pattern-based combat from Chapter IV onward. Combat must never undermine the precision-platformer feel or the speedrun goals. All values are proposals stored in Resources.

## 1. The echo rule (contract)

> The echo is a puzzle-only shadow. It cannot attack or damage enemies. Enemies cannot see, target or hurt it. Only designated puzzle hazards (scan beams, the void edge) affect it.

Consequences for combat:

- The echo has no hitbox.
- Enemy hitboxes never mask layer 3. Enemy AI never targets layer 3.
- Bosses, including the Warden, ignore the echo completely.
- The echo may repeat a recorded weapon action **only on puzzle objects** (ropes, shielded crystals), controlled by `echo_repeats_weapon_on_objects`.
- Design intent: **the shadow solves, Mira fights.** In every combat puzzle the echo does a puzzle job while Mira handles the enemies at the same time.

## 2. Core rules

1. No randomness, no critical hits, no random drops. Every attack has fixed frame data and fixed damage.
2. Frame data is written **startup / active / recovery** in ticks at 60 Hz.
3. Input buffer: fixed 8 frames. Hitstop: fixed 3 frames. Knockback: fixed per attack.
4. Mira has 100 health in combat chapters (3 hits from hazards in Chapters I to III).
5. Every fight has a documented **no-hit route**.
6. Enemy health is low. Fights test pattern and timing, not damage sponges.
7. Combat never counts as a reason to slow down the room timer: hitstop is part of fixed ticks and deterministic.

## 3. Controls

| Action | Behaviour |
| --- | --- |
| Light (L) | Fast attack; starts combos |
| Heavy (H) | Slow, strong attack; finishes combos |
| Dodge | 12 invulnerable frames, travels 2.0 tiles |
| Parry | 8-frame window; success gives a counter reward |
| Swap | Switches between two equipped weapons; the Meridian Sword replaces the second slot in Chapter VII |
| Record echo and Replay echo | Unchanged from the puzzle chapters |

Input bindings are in `INPUT_MAP.md`.

## 4. Weapons

Weapons are `WeaponData` Resources. Unlocked weapons and combos are saved flags.

| Weapon | Chapter | Given by | Light dmg (startup/active/recovery) | Heavy dmg (s/a/r) | Reach | Role |
| --- | --- | --- | --- | --- | --- | --- |
| Lantern Knife | IV | Lyra | 8 (4/2/6) | 14 (9/3/12) | 1.0 tiles | Fast starter; teaches parry |
| Plumb Spear | V | Brannoch | 10 (7/3/10) | 18 (12/4/16) | 2.5 | Long reach; interacts with gravity |
| Prism Chakram | V | Kesh | 7 (6/2/8) | 12 (10/3/14) | range 6 | Ranged; reflects beams |
| Hourglass Gauntlets | VI | Neru | 9 plus delayed 9 (8/2/10) | 20 (14/4/18) | 0.8 | Delayed hits; time interaction |
| Meridian Sword | VII | Earned after 3 trials | 12 (6/3/9) | 22 (11/4/15) | 1.6 | Main weapon; every swing has a 6-damage afterstrike half a beat later |

### Combos

Combos are `ComboData` Resources parsed by `ComboController`. They are never hardcoded per weapon.

| Weapon | Combo | Input |
| --- | --- | --- |
| Lantern Knife | Three-Count | L, L, L |
| | Wick Flick | L, L, H |
| | Snuff Counter | Parry, L |
| | Cinder Dash | Dodge, L |
| Plumb Spear | Plumb Line | L, L |
| | Tether Pull | H |
| | Plumb Drop | Air H |
| | Gravity Skewer | L, H in a gravity well |
| Prism Chakram | Glint | L |
| | Triple Refraction | L, L, L |
| | Mirror Catch | Parry |
| | Halo Guard | Hold H |
| Hourglass Gauntlets | Pause Strike | L |
| | Sandfall | L, L, H |
| | Time-Stop Palm | Hold H |
| | Rewind Parry | Parry (10-frame window) |
| Meridian Sword | Meridian Cut | L, L, L, H |
| | Long Arc | H |
| | Horizon Break | Air H |
| | Resonant Stance | Parry, L |

The training room ("trainer") lists every combo with its frame data so Master medals can be earned.

## 5. Enemies

Enemies are `EnemyData` Resources driving `EnemyStateMachine`. All are **violet-amber, never cyan**. Loops and patterns are fixed and readable.

| Enemy | Health | Attack | Speed | Telegraph | Behaviour | Counter |
| --- | --- | --- | --- | --- | --- | --- |
| Hollow Echo | 30 | 10 | 2.5 tiles/s | 20 frames | Fixed loop; strikes if touched | Any attack after the telegraph |
| Static Bearer | 60 | 14 | 1.8 | 24 | Shielded; advances in set steps | Parry then counter |
| Lenser | 25 | 12 (beam) | n/a | timer | Fires a beam on a timer | Reflect with the Chakram |
| Shade | 40 | 10 | 6.0 | n/a | Copies Mira's last 3 seconds from her input history | Break the pattern with dodge and parry |
| Weight | 120 | 24 | 1.2 | 40 | Slow area slam | Gauntlets or a trap |

### Enemy state machine (standard states)

Idle or patrol, Alert, Telegraph, Attack, Recover, Stagger, Defeated. Transition timings are in `EnemyData`. Targeting considers **layer 2 only**.

### Shade determinism

The Shade replays Mira's recorded input history, not random behaviour. The history buffer is 180 ticks (3 seconds). Because it is deterministic, a player can learn to bait it.

## 6. Hybrid bosses

Bosses use `BossPhaseController` and `BossData`.

- **Chapters I to III:** pure puzzle bosses, no health bar; completion is a puzzle condition.
- **Chapters IV to VII:** hybrid bosses with **stagger bars** (low, fixed values). Each phase also needs a puzzle objective solved with the echo while Mira fights.
- Every phase has a documented no-hit route.
- No boss uses random damage; no boss is a damage sponge.
- The Warden and every boss ignore Mira's echo.

| Boss | Ch | Phases | Core challenge | Stagger bars |
| --- | --- | --- | --- | --- |
| Vigil | I | Two Locks, Wide Orbit, Collapse | Echo holds switches while Mira climbs rotating rings | none |
| Thornwheel | II | Roots slam into themselves, timed sweeps, double gravity flip | Gravity wells and timed echoes | none |
| Lumen the Prism Regent | II | Mirror beams, shards, split reflection | Redirect beams into its own core | none |
| The Redactor | III | Scan beams, deleting platforms, reversed erase pulse | Keep echoes alive between scans | none |
| The Chorus | III | Memory Storm, Burning Light, The Unfinished Gesture | All mechanics, finish Ysolde's gesture | none |
| The Understudy | IV | Mirrors Mira, adds the Three-Count, splits into two Shades | Copies her moves | 3 |
| Thornwheel Returns and Lumen's Shade | V | Earlier phases plus combat | Weapon swapping; 20-second symmetry duel | proposal |
| Aven | VI | Scan beams plus combat, then the Name choice | Time-stop zones | 4 |
| The Warden | VII | Repeating World, Broken Laws, Memory Storm, Final Synchronization | Copies Mira's last combo | 6 |

### Phase rules

1. Each phase begins with a visible telegraph and a short safe window.
2. Each phase has one **puzzle objective** (echo job) and one **combat objective** (stagger the boss).
3. Failing a phase resets only that phase, to a beacon placed before it.
4. A boss never reacts to the echo, even as a decoy.

## 7. Death and revival (story event)

At the end of Chapter III Mira dies. This is a **scripted cinematic plus a state change**, not a normal death:

1. The weapon list becomes empty.
2. `combat_enabled` stays false until Lyra gives her the Lantern Knife in Chapter IV.
3. The costume switches to State B (revived).

## 8. Damage and feedback

- Hitstop of 3 frames on every confirmed hit, on both attacker and target.
- Fixed knockback vector per attack.
- Mira's hurt state grants a fixed invulnerability window (proposal: 30 ticks).
- Parry success flashes the weapon colour and plays a clear audio cue (see `AUDIO_GUIDELINES.md`).
- Enemy telegraphs use a violet-amber warning glow plus a shape cue.

## 9. Medals in combat rooms

Clean medal (no hit taken), Purist (no weapon), Master (every combo in the trainer). Thresholds in `MedalData`.

## 10. Balance process

1. Start from the proposal tables in this file.
2. Playtest each room; record time, hits taken and deaths.
3. Change numbers only in Resources; never in code.
4. Record every change in `CHANGELOG.md`.
5. Re-run the combat tests (see `TESTING.md`) after any change.
