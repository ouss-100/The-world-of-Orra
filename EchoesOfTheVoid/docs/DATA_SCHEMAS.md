# Data Schemas

Fields of every Resource type. Resources hold all tunable data; scripts hold no gameplay numbers. Types are Godot types. All values are proposals unless marked.

## 1. `MovementConfig`

| Field | Type | Meaning |
| --- | --- | --- |
| `max_speed` | float | Top ground speed (proposal 384 px/s) |
| `acceleration` | float | Ground speed-up |
| `deceleration` | float | Ground slow-down |
| `jump_velocity` | float | Initial jump speed (peak about 3.2 tiles) |
| `gravity` | float | Gravity strength |
| `air_control` | float | Fraction of control in air |
| `coyote_time` | float | Ledge grace |
| `jump_buffer_time` | float | Early jump window |
| `input_buffer_frames` | int | General buffer, 8 |

## 2. `WeaponData`

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | StringName | `lantern_knife`, `plumb_spear`, ... |
| `display_name` | String | UI name |
| `unlock_chapter` | int | 4 to 7 |
| `light_damage`, `heavy_damage` | int | Fixed damage |
| `light_frames`, `heavy_frames` | Vector3i | startup, active, recovery |
| `reach` | float | Tiles (range for the Chakram) |
| `hitboxes` | Array[HitboxFrameData] | Shape and offset per active frame |
| `combos` | Array[ComboData] | Combos available |
| `animations` | Dictionary | Animation names per action |
| `afterstrike_damage` | int | Sword only (6) |
| `afterstrike_delay_frames` | int | Sword only |
| `knockback` | Vector2 | Fixed per attack |
| `can_affect_puzzle_objects` | bool | True when it can hit M15 |

## 3. `ComboData`

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | StringName | `three_count` |
| `weapon_id` | StringName | Owner weapon |
| `inputs` | Array[StringName] | `L`, `H`, `PARRY`, `DODGE`, `AIR_H`, `HOLD_H` |
| `window_frames` | int | Max gap between inputs |
| `required_context` | StringName | `none`, `gravity_well`, `airborne`, `after_parry`, `after_dodge` |
| `effects` | Array[ComboEffect] | Damage, knockback, stagger, movement |
| `unlock_flag` | StringName | Story flag that unlocks it |

## 4. `EnemyData`

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | StringName | `hollow_echo`, ... |
| `health` | int | Fixed |
| `attack_damage` | int | Fixed |
| `speed_tiles_per_second` | float | Movement |
| `telegraph_frames` | int | Warning length |
| `loop_period_frames` | int | Pattern period |
| `states` | Array[EnemyStateData] | State list and timings |
| `targets_layers` | int | **Layer 2 only. Layer 3 is forbidden** (validated by tests) |
| `hitbox_layer` | int | 6 |
| `hitbox_mask` | int | Layer 2 only |
| `palette` | Gradient | Violet-amber |

## 5. `BossData`

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | StringName | `vigil`, `warden`, ... |
| `chapter` | int | 1 to 7 |
| `type` | enum | `PUZZLE`, `HYBRID` |
| `phases` | Array[BossPhaseData] | Ordered phases |
| `stagger_bars` | int | 0 for puzzle bosses |
| `stagger_amount` | int | Fixed per bar |
| `arena_scene` | PackedScene | Arena layout |
| `dialogue_events` | Array[DialogueTrigger] | Lines at phase changes |
| `reward_flags` | Array[StringName] | Flags set on defeat |

### `BossPhaseData`

| Field | Type | Meaning |
| --- | --- | --- |
| `name` | String | e.g. "Wide Orbit" |
| `puzzle_objective` | String | What the echo must do |
| `combat_objective` | String | What Mira must do (hybrid only) |
| `patterns` | Array[PatternData] | Fixed attack loops |
| `checkpoint_scene_position` | Vector2 | Beacon before the phase |
| `no_hit_route` | String | Written solution, kept for testing |

## 6. `MissionData`

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | StringName | `M1.4`, `S2.2` |
| `title` | String | From the canonical document |
| `chapter` | int | 1 to 7 |
| `kind` | enum | `MAIN`, `SIDE` |
| `description` | String | Short text |
| `objectives` | Array[ObjectiveData] | Each with completion condition |
| `unlock_conditions` | Array[ConditionData] | Previous missions, flags |
| `collectibles` | Array[StringName] | IDs |
| `dialogue_refs` | Array[StringName] | `DialogueData` IDs |
| `cinematic_refs` | Array[StringName] | Cinematic IDs |
| `reward` | RewardData | Items, flags, weapons, combos |
| `level_scene` | PackedScene | Associated room scene |
| `implemented` | bool | **True only when objectives really work** |

## 7. `LevelData`

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | StringName | `c1_r04` |
| `display_name` | String | Mission-linked name |
| `chapter` | int | |
| `scene` | PackedScene | The room |
| `mechanisms_used` | Array[StringName] | M01 to M16 |
| `par_times` | Dictionary | `bronze`, `silver`, `gold`, `author` |
| `medal_thresholds` | MedalData | |
| `routes` | Array[String] | Safe route, fast route notes |
| `combat_room` | bool | Enables the Clean medal |
| `max_echoes` | int | Allowed simultaneous echoes |
| `echo_max_ticks` | int | 360 unless overridden |

## 8. `MedalData`

| Field | Type | Meaning |
| --- | --- | --- |
| `time_bronze`, `time_silver`, `time_gold` | float | Seconds |
| `actions_target` | int | Max actions for the Actions medal |
| `memory_collectible_id` | StringName | Optional |
| `clean_enabled` | bool | Combat rooms |
| `purist_enabled` | bool | Rooms where it can be earned |

## 9. `DialogueData`

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | StringName | Unique |
| `lines` | Array[DialogueLine] | Ordered |
| `events` | Array[DialogueEvent] | Triggers on specific lines |
| `skippable` | bool | Default true |

### `DialogueLine`

| Field | Type | Meaning |
| --- | --- | --- |
| `speaker_id` | StringName | `mira`, `oren`, `nox`, ... |
| `portrait` | StringName | Expression key |
| `text_key` | StringName | Localization key (text kept in a separate table) |
| `voice_cue` | StringName | Optional bark |
| `typing_speed` | float | Optional override |

## 10. `CollectibleData`

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | StringName | |
| `kind` | enum | `MEMORY_FRAGMENT`, `STAR_CHART`, `HOLLOW_MARK`, `WIND_RECORDING`, `CHALK_MARK`, `NAME_CARD`, `MAKER_LETTER` |
| `chapter` | int | |
| `room_id` | StringName | |
| `affects_ending` | bool | True for Memory Fragments (Ch I to II) |
| `description_key` | StringName | |

## 11. `CinematicData`

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | StringName | |
| `steps` | Array[CinematicStep] | Camera, positions, animation, dialogue, audio |
| `skippable` | bool | |
| `skip_in_speedrun_mode` | bool | True for non-boss cinematics |
| `counts_in_timer` | bool | Always false |

## 12. `EchoSettings` (project-wide)

| Field | Type | Default |
| --- | --- | --- |
| `max_ticks` | int | 360 |
| `drift_checkpoint_interval` | int | 30 |
| `echo_repeats_weapon_on_objects` | bool | true (open decision 1) |
| `max_simultaneous_echoes` | int | open decision 3 |
| `echo_opacity` | float | 0.55 |

## 13. Validation rules

1. Every Resource has a unique `id`.
2. `EnemyData.targets_layers` must not include layer 3. A test fails if it does.
3. No `WeaponData` may reference a hitbox that masks layer 3.
4. `MissionData.implemented` is false until a playable room and tests exist.
5. All numeric tuning lives in Resources.
6. Text is referenced by key for localization.
