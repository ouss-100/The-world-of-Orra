# Story and Missions: Implementation Guide

How the story is implemented as data. **The canonical story text is not copied here.** It lives in `source/echoes_of_the_void_story_cinematics_missions.md` (export of the design document). This guide explains how to turn it into game data without inventing or renaming anything.

## 1. Sources and priority

1. `source/echoes_of_the_void_story_cinematics_missions.md` (canonical)
2. `source/echoes_of_the_void.md` (mechanics)
3. The two prompt books (visual material)
4. Legacy drafts (ideas only)

If the canonical file is missing, do not invent story. Ask for it.

## 2. The world in brief

Orra is a world of floating islands held up by three ancient Gravity Engines. Mira Solenne, 19, apprentice cartographer of the Lantern Guild, finds the **Loom**, a wrist device that records and replays short sequences of her movements. The Makers once saved people lost in the Hollowing as **echoes**. The engines now burn those unfinished echoes as fuel, and the Makers' last experiment has failed.

## 3. Cast

| Character | Role |
| --- | --- |
| Mira Solenne | Player character |
| Oren Vael | Mentor via the speaking-glass; gives Trial C |
| Kesh Odrin | Skiff pilot; forges the Prism Chakram |
| Neru | Archivist, last complete Maker echo; gives the Hourglass Gauntlets |
| Tavi and Wren | Sisters from Lantern Reach |
| Brannoch | Gardens warden; gives the Plumb Spear and Trial B |
| Lyra | Memory Keeper at the Wick; gives the Lantern Knife and Trial A |
| Nox | Mechanical companion (scans, hints, hidden rooms) |
| Ysolde Quen | Maker architect; appears only as an echo |
| The Warden | Final antagonist |

Elias and the Prism Arbiter do **not** exist in the canonical story.

## 4. Chapters

| Ch | Title | Places | Notes |
| --- | --- | --- | --- |
| I | The First Echo | Lantern Reach, Drift Dock, Tern's Rest Observatory | Game opens here; no prologue |
| II | The Broken Engines | Gravity Gardens, Mirrored Halls, Suspended Archives | Memory Fragments can be found |
| III | The Makers' Last Experiment | Records Vault, Engine Core | **Mira dies at the end** |
| IV | The Underside | The Understory and the Wick | Revival with no weapons; Lantern Knife |
| V | The Drowned Fleet and the Slanted Reach | Lantern Reach, Gardens, Halls | Plumb Spear, Prism Chakram |
| VI | The Hollow Court | Suspended Archives | Hourglass Gauntlets; Aven; the Name choice |
| VII | The Last Resonance | Three trials, Engine Core | Meridian Sword; the Warden; final choice |

## 5. Mission data

Mission IDs:

| Format | Meaning | Example |
| --- | --- | --- |
| `M<chapter>.<n>` | Main mission | M1.4 "Say It Once", M7.9 "The Final Choice" |
| `S<chapter>.<n>` | Side mission | S2.2 "Brannoch's Fig Cuttings" |

Process to build mission data:

1. Open the canonical document's mission sections (Chapters I to VII).
2. Create one `MissionData` Resource per mission using the **exact** ID, title, rooms, objectives and rewards (fields in `DATA_SCHEMAS.md`).
3. Link dialogue, cinematic and level references by ID.
4. Leave `implemented = false` until a playable room and its tests exist.
5. **Never mark a mission completed when its real objectives are not implemented.**
6. Do not rename, merge or invent missions. Log any conflict in `DESIGN_CONFLICTS.md`.

## 6. Story flags (saved)

| Flag | Range | Set by |
| --- | --- | --- |
| `memory_fragments` | 0 to 3 | Collecting Memory Fragments in Chapters I and II |
| `hollow_marks` | count | Collecting Hollow Marks |
| `aven_name_restored` | bool | The Name choice in Chapter VI |
| `weapons_unlocked` | list | Receiving weapons |
| `combos_unlocked` | list | Learning combos |
| `ending` | none, settling, keeping | Final choice (M7.9) |
| `kept_echoes` | list | The Keeping selection |

## 7. Endings

Chosen at the end of Chapter VII (M7.9).

| Ending | Meaning |
| --- | --- |
| The Settling | Release every echo; the islands settle into one archipelago |
| The Keeping | Stabilise the engines and keep a limited set of echoes |

Keeping slots: 2 base (open decision 2), plus 1 per Memory Fragment found in Chapters I and II (up to 3), plus 1 if Aven's name was restored. Maximum 6. No ending is locked behind collecting everything.

## 8. The death and revival (Chapter III to IV)

| Moment | Implementation |
| --- | --- |
| End of Chapter III | Scripted cinematic: Mira dies. This is **not** a normal death or respawn |
| State change | Weapons list empty; costume A to B; `combat_enabled` false |
| Chapter IV opening | Revival cinematic in the Understory |
| Lyra at the Wick | Gives the Lantern Knife; sets `combat_enabled` true |

## 9. Dialogue implementation

- Use the **exact dialogue** from the canonical document wherever it is provided.
- One `DialogueData` Resource per conversation, lines keyed for localization.
- Dialogue sources: characters, Oren's speaking-glass voice, Nox hint pings.
- Speaker IDs match the cast table.
- Dialogue and cinematics are skippable and never counted in the room timer.

## 10. Cinematics implementation

- 17 cinematics from the canonical plan plus new ones for Chapters IV to VII: Mira's death, her revival, the forging of the Meridian Sword, and both endings.
- One `CinematicData` Resource per cinematic.
- Steps: camera movement, character positioning and animation, dialogue events, scene transitions, audio events.
- Skippable. A speedrun option skips all non-boss cinematics.
- Cinematics never interrupt a competitive attempt unnecessarily.

## 11. Bosses and story

| Boss | Chapter | Story link |
| --- | --- | --- |
| Vigil | I | Chapter I boss (pure puzzle) |
| Thornwheel | II | Chapter II boss; returns in V as a hybrid |
| Lumen the Prism Regent | II | Chapter II boss; returns as Lumen's Shade in V |
| The Redactor | III | Reborn as Aven in VI |
| The Chorus | III | Final puzzle: finish Ysolde's gesture |
| The Understudy | IV | Mirrors Mira; first combat boss |
| Aven | VI | The Name choice |
| The Warden | VII | Final antagonist |

Exact scenes and lines come from the canonical document.

## 12. Weapons in the story

| Weapon | Given by | Chapter |
| --- | --- | --- |
| Lantern Knife | Lyra | IV |
| Plumb Spear | Brannoch | V |
| Prism Chakram | Kesh | V |
| Hourglass Gauntlets | Neru | VI |
| Meridian Sword | Earned after three trials (A: Lyra, B: Brannoch, C: Oren) | VII |

## 13. Rules for writers

1. Do not change the story, names or mission lists silently.
2. Keep the echo's role: it never fights.
3. Keep story data separate from presentation.
4. Add new characters only after documenting the change in `DESIGN_CONFLICTS.md`.
5. Keep tone consistent: quiet wonder, loss and hope.

## 14. Implementation order

Implement the mission framework first, then the chapters in order (Milestones 6 to 13). Playable rooms are built incrementally; a mission appears as completable only when its objectives really work.
