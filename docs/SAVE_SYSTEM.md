# Save System

Local, reliable, versioned saves. Owned by the `SaveManager` autoload.

## 1. What is saved

| Group | Contents |
| --- | --- |
| Progress | Current chapter, unlocked and completed missions, side mission progress, current room, last checkpoint |
| Collectibles | Memory Fragments (0 to 3 from Ch I to II), Hollow Marks, Star-Charts, Wind Recordings, Chalk Marks, Name Cards, Maker Letters |
| Combat | Weapons unlocked, combos unlocked |
| Story flags | Aven's name restored (yes or no), story decisions, ending reached, which echoes were kept in The Keeping |
| Speedrun | Personal best per room, best path per room, medals, run statistics |
| Settings | Volumes, display, controls, accessibility |
| Meta | Save version, game version, timestamp, play time |

## 2. What is never saved

Runtime objects, node references, scene trees, `PackedScene` instances, signals, textures. Save plain data (numbers, strings, arrays, dictionaries) and resource IDs only.

## 3. File layout

| File | Purpose |
| --- | --- |
| `save_slot_1.json` (and 2, 3 if slots exist) | Progress and story |
| `settings.json` | Settings, independent of slots |
| `records.json` | Personal bests and best paths |
| `*.bak` | Backup written before each overwrite |

Location: Godot's user data directory (`user://`). Never write into the project folder.

## 4. Data layout (outline)

```text
{
  "meta":      { "save_version", "game_version", "saved_at", "play_time_s" },
  "progress":  { "chapter", "room_id", "checkpoint", "missions": { "<id>": "locked|unlocked|in_progress|completed" } },
  "items":     { "weapons": [], "combos": [], "collectibles": { "<id>": true } },
  "story":     { "memory_fragments": 0, "hollow_marks": 0, "aven_name_restored": false, "ending": null, "kept_echoes": [] },
  "records":   { "<room_id>": { "best_time_s", "best_actions", "medals": [], "ghost_path_ref" } },
  "settings":  { ... }
}
```

(This outline shows structure only; it is not code.)

## 5. Versioning and migration

1. Every file stores `save_version`.
2. When the game loads an older version, it runs migrations in order (v1 to v2, v2 to v3, ...). Each migration is one documented step.
3. A save from a **newer** version than the game understands is refused with a clear message and is never overwritten.
4. A migration test exists for every older version.

## 6. Writing safely

1. Serialize to a temporary file.
2. Validate the temporary file by reading it back.
3. Move the previous file to `.bak`.
4. Rename the temporary file into place.
5. On any failure, keep the old file untouched and show a calm message.

## 7. Loading safely

| Situation | Behaviour |
| --- | --- |
| File missing | Start a new game; no error |
| File empty or unreadable | Try `.bak`; if that fails, offer a new game |
| File invalid or corrupt | Keep a copy (`.corrupt`), try `.bak`, then offer a new game |
| Unknown fields | Ignore |
| Missing fields | Fill with defaults |
| Out-of-range values | Clamp and log |
| Newer version | Refuse; do not overwrite |

## 8. When it saves

- At every Loom beacon (checkpoint).
- On room completion (records, medals).
- On mission completion.
- On settings change.
- On exit from the game.
- Never mid-cinematic and never mid-boss-phase except at that phase's beacon.

## 9. Keeping slots (derived value)

Do not save the slot count. Compute at the final choice:

| Part | Value |
| --- | --- |
| Base | 2 (open decision 2) |
| Memory Fragments found in Ch I to II | +1 each, up to +3 |
| Aven's name restored in Ch VI | +1 |
| Maximum | 6 |

## 10. Privacy and security

- No personal data is stored.
- No network upload in this version. Leaderboard preparation stores only deterministic run data (build version, room ID, per-tick input).
- Saves are not encrypted but are validated; the game never trusts a save without checking ranges.

## 11. Tests

See `TESTING.md`: new, load, missing, invalid, corrupt, migration, story flags, and absence of runtime objects.
