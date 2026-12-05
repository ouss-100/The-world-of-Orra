# Design Conflicts and Open Decisions

The single place to record decisions, conflicts and superseded material. **Do not change story, names or mission lists silently.** Add a row here first.

## 1. Open decisions (ask the project owner before building the affected feature)

| # | Question | Default until answered | Affects | Status |
| --- | --- | --- | --- | --- |
| 1 | May the echo repeat recorded weapon actions on puzzle objects (ropes, crystals)? | Yes, via `echo_repeats_weapon_on_objects` = true. Never on enemies in any case | Echo system, M15, Chapter IV to VII puzzles | Open |
| 2 | Should The Keeping start with 2 base slots or 1? | 2 base | Final choice screen, M7.9, ending balance | Open |
| 3 | Maximum number of simultaneous echoes | Resource value, start at 2 for Chapter III and raise by room | Echo system, Chorus rooms, Core rooms | Open |
| 4 | Final tuning of stats, frame data, par times and medal thresholds | Proposal tables in `COMBAT_SYSTEMS.md` and `LEVEL_DESIGN.md` | All combat, medals | Open until playtests |

### Notes on decision 2

Keeping slots: base (2 or 1) plus 1 per Memory Fragment found in Chapters I and II (up to 3) plus 1 if Aven's name was restored in Chapter VI. Maximum 6 with base 2 after rounding (2 + 3 + 1). If the base becomes 1, the maximum becomes 5 and the story text that mentions the maximum must be updated.

## 2. Resolved conflicts

| # | Conflict | Resolution | Source |
| --- | --- | --- | --- |
| R1 | Old drafts included "echo combos" | Removed. The echo never fights | Echo rule from the project owner |
| R2 | Chapter III originally ended with a final choice and two endings | Superseded: Mira dies at the end of Chapter III; endings are chosen in Chapter VII (M7.9) | Canonical story document |
| R3 | Legacy drafts used Elias and the Prism Arbiter | Removed from the canonical story | Canonical story document |
| R4 | `export_presets.cfg` was ignored in v1 `.gitignore` but the rules said to keep presets | Now kept in version control; no credentials in it | `projectbuild_v2.md` |
| R5 | Mechanism IDs collided between mechanisms and hazards in the map-element book | M14 is Exit Door, M15 is Breakable Crystal and Rope; M16 is Scan Beam | Map-element prompt book |
| R6 | "15 main missions" in one place | Corrected to 16 | Canonical story document |

## 3. Known issues in the source documents

| Issue | What to do |
| --- | --- |
| The canonical document has section 9 twice (older "Part II" and newer idea analysis) | Keep the newer one, delete the older when exporting |
| Old Scene 3.6 and the old endings in section 4 | Treat as superseded by the note in the document |
| Stats, frame data, times, room counts | Proposals; put in Resources and tune |
| Legacy draft files (`echoes_of_the_void_narrative_missions.md`, `echoes_of_the_void_full_narrative_mission_design.md`) | Mine for ideas only; never copy plot or names |

## 4. How to log a new conflict

Add a row to section 5 with:

| Field | Content |
| --- | --- |
| ID | Next number, prefix `C` |
| Date | Today |
| Found in | File and section |
| Description | What disagrees with what |
| Options | At least two |
| Chosen | Conservative option used meanwhile |
| Owner decision needed | Yes or no |
| Impact | Systems, missions or assets affected |

## 5. Active conflict log

| ID | Date | Found in | Description | Options | Chosen | Owner decision needed | Impact |
| --- | --- | --- | --- | --- | --- | --- | --- |
| (none yet) | | | | | | | |

## 6. Rules that are not open for debate

These are contracts from the project owner. Changing them needs explicit instruction.

1. The echo never attacks, is never attacked and is never targeted by enemy AI.
2. No randomness in combat or puzzles.
3. Chapters I to III have no combat; combat starts in Chapter IV.
4. Mira dies at the end of Chapter III and revives with no weapons.
5. The main weapon is the Meridian Sword, earned in Chapter VII.
6. Endings are chosen at the end of Chapter VII.
7. Mechanisms never rely on colour alone.
