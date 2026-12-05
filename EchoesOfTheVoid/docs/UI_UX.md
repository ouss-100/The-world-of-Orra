# UI and UX

Interface design rules. UI is built from reusable components, supports keyboard and controller navigation, scales properly and never contains gameplay logic.

## 1. Principles

1. Readable first: at 1920 x 1080 and at smaller resolutions, nothing overlaps.
2. Minimal in play: the HUD never covers puzzle information.
3. Consistent: one panel style, one button style, one focus style.
4. Fast for speedrunners: instant restart, quick skip, no forced waits.
5. Accessible: not colour-only, adjustable text, reduced flashing.
6. Same visual language as the world: cartographer's chart, glowing glass, warm cream text.

## 2. Screen flow

```text
Boot -> Main menu -> (New Game | Continue | Level Select | Practice | Settings | Credits | Quit)
Level Select (world map) -> Room card -> Room
Room -> Pause -> (Resume | Restart Room | Settings | Main menu)
Room completed -> Results -> (Restart | Continue)
Chapter VII end (M7.9) -> Final choice -> Ending cinematic -> Credits
```

## 3. Main menu

New Game, Continue, Level Select (the interactive world map), Practice Mode, Settings, Credits, Quit. The background is a slow parallax of Lantern Reach with Mira's cyan echo passing as a quiet motif. Continue is disabled when no save exists.

## 4. In-game HUD

| Element | Shown | Notes |
| --- | --- | --- |
| Room timer | Always (toggle) | Large, tabular numbers |
| Chapter and room | Always | Small, corner |
| Echo recording state | Always | Icon plus ring showing remaining ticks of 360 |
| Echo playback state | When echoes exist | Icon plus progress |
| Checkpoint info | On change | Brief toast |
| Collectible progress | On pickup | Brief toast |
| Split info | At beacons and doors | Delta against personal best |
| **Combat chapters** | | |
| Health | IV and later | 100 health bar |
| Weapon slots | IV and later | Two slots, active highlighted |
| Combo indicator | During combos | Small input trail |
| Boss stagger bars | During hybrid bosses | Bars equal to `stagger_bars` |

HUD opacity and scale are adjustable. HUD pieces never sit over the centre of the screen.

## 5. Level map (interactive world map)

A cartographer's chart of Orra. Routes draw themselves as Mira restores them; Nox pings new rooms.

### Node states

| State | Visual | Plus shape or glyph |
| --- | --- | --- |
| Locked | Dim, ink outline | Closed lock |
| Unlocked | Soft cyan outline | Open circle |
| In progress | Pulsing gold | Half-filled |
| Completed | Solid cyan | Check mark |
| Expert | Violet ring | Star |
| Boss | Larger crest | Crown or sigil |

### Room card

Thumbnail, room name, mission link, medal slots (Time, Actions, Memory, Clean), personal best time, best ghost tab, "Play" and "Practice" buttons.

### Controls

Move between nodes with directional input; confirm to open a card; cancel to go back; zoom and pan with the right stick or mouse wheel and drag.

## 6. Pause menu

Resume, Restart Room, Settings, Return to Main Menu. Pausing freezes the physics tick. The echo and enemies freeze with it. A confirmation appears before returning to the main menu if progress would be lost.

## 7. Results screen

| Item | Notes |
| --- | --- |
| Completion time | Large |
| Personal best | Delta shown with up or down arrow plus colour |
| Medal earned | Animated reveal; includes Clean in combat rooms |
| Action count | Jumps, records, replays |
| Collectibles | Found and missing |
| Buttons | Restart, Continue |

Quick-restart shortcut is available instantly.

## 8. Final choice screen (Chapter VII, M7.9)

Two panels:

| Panel | Content |
| --- | --- |
| **The Settling** | Release every echo; islands settle into one archipelago. No slots |
| **The Keeping** | Stabilise the engines, keep a limited set of echoes. Shows slot count and the collected echoes as selectable portraits |

Rules: no ending is locked behind collecting everything; the screen explains clearly what each ending means; the choice needs a confirmation step; the choice is saved as `ending`.

## 9. Dialogue UI

| Feature | Detail |
| --- | --- |
| Name plate | Character name |
| Portrait | Expression variants |
| Text box | Multi-line, typing effect optional |
| Advance | `interact` or `ui_accept` |
| Skip | Hold `skip` |
| Speaker types | Characters, Oren's speaking-glass, Nox pings |
| Localization | Text by key |
| Subtitle options | Size small, medium, large |

Dialogue never counts toward the room timer.

## 10. Settings

| Group | Options |
| --- | --- |
| Audio | Master, Music, SFX volumes |
| Display | Fullscreen, resolution, VSync |
| Gameplay | Screen shake toggle, ghost visibility, skip non-boss cinematics (speedrun) |
| Controls | Remapping (keyboard and controller), hold or toggle |
| Accessibility | Colour-blind-safe state glyphs, reduced flashing, subtitle size, HUD scale |

## 11. Component library

| Component | Notes |
| --- | --- |
| Panel | Cream edge on midnight blue |
| Button | Normal, hover, pressed, disabled, focused |
| Toggle and slider | Keyboard and controller friendly |
| Tab bar | For settings and cards |
| Toast | Short notifications |
| Medal slot | Empty and filled variants |
| Progress ring | Echo ticks, timers |
| Tooltip | Controller-friendly |

Built once, reused everywhere. Visual specs are in the map-element prompt book (L01 to L04).

## 12. Accessibility checklist

- [ ] Every state has a glyph or shape as well as colour.
- [ ] Text contrast at least 4.5:1.
- [ ] Minimum text size readable on a handheld-scale screen.
- [ ] Full controller navigation with visible focus.
- [ ] No flashing above safe thresholds; reduced flashing mode exists.
- [ ] Subtitles on by default.
- [ ] Remappable controls.

## 13. UX test checklist

- [ ] Every screen reachable and exitable with keyboard and controller.
- [ ] No overlap at 1280 x 720, 1920 x 1080 and 2560 x 1440.
- [ ] Pause works in every state, including cinematics (skippable).
- [ ] Results screen shows the correct medal.
- [ ] Final choice shows the correct slot count and is not locked behind collectibles.
