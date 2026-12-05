# Input Map

Input actions and default bindings. Keyboard and controller are both first-class. Players can remap everything except menu confirm and cancel at the system level.

## 1. Actions

| Action | Purpose | Chapters |
| --- | --- | --- |
| `move_left`, `move_right` | Horizontal movement | All |
| `move_up`, `move_down` | Aiming, menu navigation, climbing where designed | All |
| `jump` | Jump (variable height) | All |
| `echo_record` | Start or stop recording the echo | All |
| `echo_play` | Play the recorded echo | All |
| `interact` | Interact (levers, beacons, doors, collectibles) | All |
| `restart_room` | Instant room reset | All |
| `pause` | Open the pause menu | All |
| `practice_step` | Echo-step inspection (practice mode) | All |
| `skip` | Skip dialogue or cinematic | All |
| `attack_light` | Light attack (L) | IV and later |
| `attack_heavy` | Heavy attack (H) | IV and later |
| `dodge` | Dodge | IV and later |
| `parry` | Parry | IV and later |
| `weapon_swap` | Swap between two equipped weapons | V and later (two slots) |
| `ui_accept`, `ui_cancel`, `ui_left`, `ui_right`, `ui_up`, `ui_down` | Menus | All |
| `map_open` | Level map | Hub and menus |

Combat actions are inactive while `combat_enabled` is false.

## 2. Default bindings (proposal)

| Action | Keyboard | Controller (standard layout) |
| --- | --- | --- |
| Move | A / D or arrows | Left stick or D-pad |
| Jump | Space | A (south button) |
| Echo record | Q | X (west button) |
| Echo play | E | Y (north button) |
| Interact | F | B (east button) |
| Restart room | R | Select or Back |
| Pause | Esc | Start |
| Light attack | J | RB |
| Heavy attack | K | RT |
| Dodge | L or Left Shift | LB |
| Parry | I | LT |
| Weapon swap | Tab | Right stick click |
| Skip | Enter (hold) | A (hold) |
| Practice step | . (period) | D-pad right in practice |

Bindings are a proposal. Verify comfort on playtests, especially the combination of echo actions and combat on one hand.

## 3. Rules

1. All gameplay input is read once per physics tick and stored as a tick-indexed input frame. This frame is what the echo records.
2. **Input buffer:** 8 frames for attacks, dodge and parry; jump buffering follows `MovementConfig`.
3. Never read raw device state inside gameplay scripts; always use input actions.
4. Opposing directions cancel (left plus right = neutral).
5. Analog stick dead zone is configurable (default 0.2).
6. The echo does not use input actions during playback; it reads the recording.
7. Menus use `ui_*` actions only.

## 4. Remapping

- Every gameplay action can be remapped, for keyboard and controller.
- The settings screen shows conflicts and refuses duplicate bindings within the same device unless the player confirms.
- A "Reset to defaults" button restores this table.
- Bindings are saved in `settings.json`.

## 5. Accessibility

| Option | Behaviour |
| --- | --- |
| Hold versus toggle | Applies to `echo_record` (hold to record or press to start and stop) and `parry` hold variants |
| Reduced input complexity | Optional single-button combos disabled by default |
| Skip speed | Skip hold time adjustable |
| Controller vibration | Toggle |

## 6. Test plan

- Every action fires on keyboard and controller.
- Input buffer holds exactly 8 frames.
- Remap persists after restart.
- Opposing directions resolve correctly.
- No gameplay action fires while a menu is open.
