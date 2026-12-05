# Audio Guidelines

Direction for music, sound effects and ambience. Audio is part of puzzle communication: players should be able to hear state changes.

## 1. Audio principles

1. **Sound confirms state.** Every puzzle state change has a distinct sound.
2. **The echo has its own voice.** Recording, playing, blocked, failed each sound different from every other system.
3. **Silence is a tool.** Quiet rooms make a mechanism click feel important.
4. **Combat is readable by ear.** Telegraphs, parries and hits are distinct.
5. **No audio is colour-blind or hearing-impaired exclusive.** Every critical sound has a visual cue and the reverse.

## 2. Mix and buses

| Bus | Contents | Default volume |
| --- | --- | --- |
| Master | All | 100% |
| Music | Music layers | 70% |
| SFX | Gameplay effects | 90% |
| Echo | Echo sounds (so they stay audible during combat) | 85% |
| UI | Menus, map | 80% |
| Ambience | Looped world sound | 60% |
| Voice | Short vocal barks (optional) | 90% |

`AudioManager` owns bus control. Player volumes are saved in settings.

Ducking: music dips 6 dB for dialogue and cinematics; ambience dips 3 dB during boss phases.

## 3. Music direction

| Property | Direction |
| --- | --- |
| Genre | Ambient orchestral with glassy synths and soft pulse |
| Mood | Wonder, loss, quiet urgency |
| Motif | A short **echo motif** (a phrase that returns later as a delayed repeat) |
| Instruments | Strings, piano, glass harmonica, soft choir, analogue synth pad |
| Tempo | 60 to 90 BPM in puzzle rooms; 100 to 130 BPM in combat |

### Adaptive layers

| Layer | Plays when |
| --- | --- |
| Base | Always in a room |
| Pulse | The echo is recording |
| Shimmer | The echo is playing |
| Tension | A scan beam or hazard is within range |
| Combat | Enemies are alerted (IV+) |
| Boss | Boss encounters, one layer per phase |

Transitions happen on musical bars, not mid-note.

### Music per chapter (proposals)

| Ch | Theme |
| --- | --- |
| I | Warm and hopeful; cartographer's workshop sounds |
| II | Mechanical and floaty; gears and soft pads |
| III | Cold and tense; scanning pulses |
| IV | Dark and sparse; low strings, dripping |
| V | Adventurous; adds brass and plucked strings |
| VI | Strange and suspended; reversed sounds, delayed notes |
| VII | Full theme; every motif returns; two endings have different final bars |

## 4. Sound effects

### Movement

| Sound | Notes |
| --- | --- |
| Footsteps | Surface variants: stone, metal, grass, wood, glass |
| Jump, land | Soft; land has a scale by fall height |
| Dash and slide | Short airy swish |
| Wall or momentum surface | Distinct tone for each |

### Echo

| Sound | Character |
| --- | --- |
| Recording start | Rising soft chime |
| Recording tick | Quiet heartbeat in the last 2 seconds |
| Recording end | Falling chime |
| Playback start | Reverse shimmer |
| Playing | Faint delayed copy of footsteps (with reverb) |
| Blocked | Stuttering glitch |
| Failed or deleted | Static crackle that fades |
| Complete | Gentle fade |

### Puzzle mechanisms

| Mechanism | Sound |
| --- | --- |
| M01 Plate | Soft stone press; release is lower |
| M02 Lever | Wooden clunk |
| M03 and M04 Gates | Slide; timed gate adds ticking that speeds up |
| M05 Platform | Hum |
| M06 Echo platform | Glass chime while it forms |
| M07 Launch | Spring and air whoosh |
| M08 Gravity well | Low swell; a pitch shift when direction changes |
| M09 Mirror | Click per 22.5-degree step |
| M10 and M11 Light | Humming beam; gate opens with a bright tone |
| M12 Time-stop | Frozen drone; ticking slows |
| M13 Beacon | Warm bell on activation |
| M14 Exit door | Rising chord |
| M15 Crystal and rope | Crack; snap |
| M16 Scan beam | Rising sweep; a sharp stab if it deletes an echo |

All five states of a mechanism sound different (inactive silent, active steady, blocked glitch, timed ticking, echo-operated shimmer).

### Combat (IV+)

| Sound | Notes |
| --- | --- |
| Weapon swings | One family per weapon: knife (fast), spear (long), chakram (whirr), gauntlets (heavy), sword (clean ring) |
| Hit | Layered impact plus hitstop pause |
| Parry | Bright ringing clash; unmistakable |
| Dodge | Soft whoosh |
| Enemy telegraph | Rising violet tone matching the telegraph frames |
| Enemy attack | Distinct from Mira's attacks |
| Stagger | Cracking glass |
| Defeat | Dissolving shimmer |

### UI

Menu move, select, back, error, map node unlock, medal reveal, results tally, final-choice hover.

## 5. Ambience

| Place | Ambience |
| --- | --- |
| Lantern Reach | Wind, distant bells, hanging lanterns |
| Drift Dock | Creaking rope, water against hulls |
| Observatory | Quiet, brass instruments ticking |
| Gravity Gardens | Soft wind, floating leaves, hum |
| Mirrored Halls | Echoing glass chime |
| Suspended Archives | Paper rustle, distant whispers |
| Understory | Dripping, low drone |
| Engine Core | Heavy pulses, sparks |
| Void | Near silence with a deep hum |

## 6. Dialogue and voice

- Text dialogue is the default. Short vocal barks are optional and non-verbal (hums, sighs, small acknowledgements).
- Dialogue typing uses soft ticks per character (toggleable).
- Oren's speaking-glass voice has a filter (slight reverb and band-limit).
- Nox pings use a distinct two-note chirp.
- Subtitles on by default; size adjustable.

## 7. Cinematic audio

- Each cinematic has a music cue and optional stems.
- Cinematics are skippable; skipping fades audio in 0.3 s.
- Mira's death uses a descending motif followed by silence, then the first heartbeat in Chapter IV.
- Both endings have unique final scores built from the echo motif.

## 8. Technical specs

| Item | Spec |
| --- | --- |
| Music | OGG Vorbis, loopable, stereo |
| SFX | WAV or OGG, mono for positional, 44.1 kHz or 48 kHz |
| Loudness target | Music about -16 LUFS, SFX peaks at -3 dBFS |
| Loop points | Marked in file or set in the import |
| Naming | `<type>_<area>_<name>_<variant>.ogg`, e.g. `sfx_puzzle_plate_press_01.ogg` |
| Folders | `assets/audio/music`, `assets/audio/sfx`, `assets/audio/ambience` |

## 9. Audio asset policy

- Use only original, properly licensed or generated audio whose terms allow commercial use.
- Record each asset in `assets/ASSET_LOG.md` with source and licence.
- Never use audio ripped from commercial games.
- Keep project and source files in version control (Git LFS for large audio).

## 10. Accessibility

| Feature | Detail |
| --- | --- |
| Separate volume sliders | Master, Music, SFX |
| Visual cues | Every important sound has a visual pair |
| Subtitles | Size options; speaker names |
| Reduced flashing | Also reduces strobe-like audio pulses |
| Mono option | Optional downmix |

## 11. Audio test checklist

- [ ] Every mechanism state has a distinct sound.
- [ ] Echo states are distinguishable by ear.
- [ ] Parry and hit cues are distinct.
- [ ] No sound clips at peak volume.
- [ ] Music transitions on bars without pops.
- [ ] Volume sliders persist after restart.
- [ ] Skipping a cinematic leaves no stuck audio.
