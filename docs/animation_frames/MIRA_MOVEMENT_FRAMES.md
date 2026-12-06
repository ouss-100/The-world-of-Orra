# Mira: Movement Frame List

The complete list of movement animation frames for Mira Solenne, frame by frame. Part of the frame set in `docs/animation_frames/`. Mira's puzzle, echo and reaction actions are in `MIRA_ACTIONS.md`; weapon attack lists are not written yet. All values are proposals to tune in prototyping.

Timing follows `ART_GUIDELINES.md` section 11: every frame holds a **whole number of physics ticks** (60 ticks per second). A hold is stored per frame as data.

## 1. Global rules

| Rule | Detail |
| --- | --- |
| Canvas | 256 x 256 px per frame, transparent PNG, feet on a fixed ground line at y = 224 px, body centred on x = 128 px |
| Facing | Draw **facing right only**; the game mirrors it for left. Mira's wrist Loom is on her left arm, so mirroring puts it on the right side when she faces left. Accepted trade-off: it halves the drawing work. If you want the Loom always on the same visible side, tell me and the list doubles for the affected frames |
| Costume states | A Traveler, B Revived, C Sword-bearer. B is a full redraw of every frame. C is State B plus a sword-hilt overlay layer (no redraw) |
| Naming | `G1_MIRA_<animation>_<frame>.png`, two-digit frames, state suffix `_A`, `_B`, `_C`, for example `G1_MIRA_run_03_B.png` |
| Gravity | Gravity wells rotate the sprite 90 or 180 degrees; **no extra frames are drawn** for ceiling or wall movement |
| Echo | The echo plays the same frames with the echo shader (pale cyan, 55% opacity) |
| Control | **Animation never locks control.** Every animation is cosmetic and cancelled the moment the physics state changes. Jump velocity is applied on the tick of the input, not after the crouch frames |
| Loops | Loops end on the frame before frame 1, so the cycle is seamless |
| Events | Footsteps and dust are fired by the **contact frames** marked below |

## 2. Summary

| # | Animation | Frames | Hold per frame (ticks) | Total ticks | Seconds | Loop |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Idle | 8 | 8 | 64 | 1.07 | Yes |
| 2 | Idle, observing puzzle | 12 | 8 | 96 | 1.60 | Yes |
| 3 | Walk | 8 | 5 | 40 | 0.67 | Yes |
| 4 | Run | 8 | 4 | 32 | 0.53 | Yes |
| 5 | Run start | 3 | 2 | 6 | 0.10 | No |
| 6 | Run stop (skid) | 4 | 2, 2, 3, 3 | 10 | 0.17 | No |
| 7 | Turn (reverse on ground) | 3 | 2 | 6 | 0.10 | No |
| 8 | Jump start | 3 | 2 | 6 | 0.10 | No |
| 9 | Jump rise | 2 | 4 | 8 | 0.13 | Hold last frame |
| 10 | Jump apex | 2 | 4 | 8 | 0.13 | No |
| 11 | Fall | 3 | 4 | 12 | 0.20 | Yes |
| 12 | Land, soft | 4 | 2 | 8 | 0.13 | No |
| 13 | Land, hard | 6 | 2, 2, 3, 3, 4, 4 | 18 | 0.30 | No |
| 14 | Edge teeter (proposal) | 6 | 8 | 48 | 0.80 | Yes |
| 15 | Gravity flip | 6 | 3 | 18 | 0.30 | No |
| 16 | Launch surface | 4 | 3 | 12 | 0.20 | No |
| 17 | Respawn at beacon (proposal) | 8 | 3 | 24 | 0.40 | No |
| | **Total** | **90 frames** | | | | |

**Art budget:** 90 frames per costume. State A 90 + State B 90 = **180 drawn frames**, plus a sword-hilt overlay for State C (about 90 small overlay frames or a single rigged layer). Everything is drawn facing right.

## 3. Frame lists

### 3.1 Idle (8 frames, 8 ticks each, loop)

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 8 | Neutral stand, weight on both feet, cloak still |
| 02 | 8 | Chest rises slightly, cloak hem lifts |
| 03 | 8 | Breath peak, head tilts a little |
| 04 | 8 | Thumb touches satchel strap |
| 05 | 8 | Thumb adjusts strap, cloak sways back |
| 06 | 8 | Chest falls, shoulders relax |
| 07 | 8 | Wrist crystal glints once |
| 08 | 8 | Returns to neutral (leads into frame 01) |

### 3.2 Idle, observing puzzle (12 frames, 8 ticks each, loop)

Played after 5 seconds without input when a puzzle mechanism is on screen. Interrupted instantly by any input.

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 8 | Neutral stand |
| 02 | 8 | Head turns toward the mechanism |
| 03 | 8 | Head tilts, eyebrows up |
| 04 | 8 | Right hand lifts to chest height |
| 05 | 8 | One finger traces an arc in the air |
| 06 | 8 | Finger continues the arc, eyes follow |
| 07 | 8 | Finger stops, chin lowers |
| 08 | 8 | Wrist crystal pulses slowly (soft glow) |
| 09 | 8 | Wrist crystal at brightest, cloak sways |
| 10 | 8 | Glow fades, hand lowers |
| 11 | 8 | Head returns to centre |
| 12 | 8 | Neutral stand (leads into frame 01) |

### 3.3 Walk (8 frames, 5 ticks each, loop)

Used below 60% of maximum speed (controller half-tilt or practice mode). Footsteps on frames 01 and 05.

| Frame | Hold | Pose | Event |
| --- | --- | --- | --- |
| 01 | 5 | Contact: right foot forward, left back | Footstep, dust puff |
| 02 | 5 | Down: weight lands on right leg | |
| 03 | 5 | Passing: left leg swings under the body | |
| 04 | 5 | Up: body at highest, right push-off | |
| 05 | 5 | Contact: left foot forward, right back | Footstep, dust puff |
| 06 | 5 | Down: weight lands on left leg | |
| 07 | 5 | Passing: right leg swings under the body | |
| 08 | 5 | Up: body at highest, left push-off | |

### 3.4 Run (8 frames, 4 ticks each, loop)

Used above 60% of maximum speed. Cycle length of 32 ticks at 6.0 tiles per second gives about 3.2 tiles per cycle, so each step covers about 1.6 tiles and the feet do not slide. Cloak streams backward.

| Frame | Hold | Pose | Event |
| --- | --- | --- | --- |
| 01 | 4 | Contact: right foot strikes, forward lean, arms opposite | Footstep, dust trail |
| 02 | 4 | Down: knee bends, cloak drops | |
| 03 | 4 | Passing: left knee drives forward | |
| 04 | 4 | Flight: both feet off the ground, cloak peak | |
| 05 | 4 | Contact: left foot strikes | Footstep, dust trail |
| 06 | 4 | Down: knee bends, cloak drops | |
| 07 | 4 | Passing: right knee drives forward | |
| 08 | 4 | Flight: both feet off the ground, cloak peak | |

### 3.5 Run start (3 frames, 2 ticks each)

Plays when speed goes from zero to above the walk threshold.

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 2 | Lean forward, back foot pushes, arms swing |
| 02 | 2 | First stride, cloak pulls forward |
| 03 | 2 | Second stride, leads into run frame 01 |

### 3.6 Run stop, skid (4 frames, holds 2, 2, 3, 3)

Plays when the player releases the direction at run speed and speed falls through the walk threshold. Dust skid, no movement lock.

| Frame | Hold | Pose | Event |
| --- | --- | --- | --- |
| 01 | 2 | Lean back, front foot plants | Skid sound |
| 02 | 2 | Slide, arms out, cloak surges forward | Dust trail |
| 03 | 3 | Slows, knees bent | |
| 04 | 3 | Straightens, cloak settles (leads into idle frame 01) | |

### 3.7 Turn, reverse on ground (3 frames, 2 ticks each)

Plays when the facing flips while the player is on the ground and speed is above zero.

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 2 | Body twists, head leads the turn, foot plants |
| 02 | 2 | Mid-turn, cloak swings around, small dust |
| 03 | 2 | New facing, push-off (leads into run start frame 02 or idle) |

### 3.8 Jump start (3 frames, 2 ticks each)

Jump velocity is applied on **tick 0** (the tick of the input, with buffering and coyote time applying as usual). The crouch is purely visual and shows the spring.

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 2 | Squash: knees bend, arms back (tick 0 of the jump) |
| 02 | 2 | Spring: legs extend, arms swing up, dust ring |
| 03 | 2 | Feet leave the ground, body stretched (leads into rise) |

### 3.9 Jump rise (2 frames, 4 ticks each, last frame held)

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 4 | Rising: legs tucked slightly, cloak trails below |
| 02 | 4 | Rising: arms spread for balance, held until the apex threshold |

### 3.10 Jump apex (2 frames, 4 ticks each)

Plays when vertical speed is within the apex threshold (`apex_velocity_threshold` in `MovementConfig`).

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 4 | Brief tucked pose, cloak floats upward |
| 02 | 4 | Tuck opens, arms drift down, cloak starts to fall |

### 3.11 Fall (3 frames, 4 ticks each, loop)

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 4 | Arms out, legs slightly bent, cloak streams up |
| 02 | 4 | Arms out wider, head looks down at the ground |
| 03 | 4 | Legs reach down, cloak streams up (leads into frame 01) |

Used also after walking off a ledge, after a launch surface arc and while a gravity well is active.

### 3.12 Land, soft (4 frames, 2 ticks each)

Plays for falls shorter than the hard-landing height (proposal: 6 tiles). **Never locks control**: any input cancels it on the same tick.

| Frame | Hold | Pose | Event |
| --- | --- | --- | --- |
| 01 | 2 | Contact: feet touch, knees absorb | Landing sound, small dust ring |
| 02 | 2 | Maximum squash, cloak drops | |
| 03 | 2 | Rising back up | |
| 04 | 2 | Neutral (leads into idle or run) | |

### 3.13 Land, hard (6 frames, holds 2, 2, 3, 3, 4, 4)

For falls of 6 tiles or more (proposal). A brief visual only; Mira can still move on the first tick after landing.

| Frame | Hold | Pose | Event |
| --- | --- | --- | --- |
| 01 | 2 | Contact: deep knee bend, one hand touches the ground | Heavy landing, dust ring |
| 02 | 2 | Maximum squash, cloak flares outward | Dust burst |
| 03 | 3 | Holds low, breathes out | |
| 04 | 3 | Hand lifts off the ground | |
| 05 | 4 | Straightens | |
| 06 | 4 | Neutral (leads into idle) | |

### 3.14 Edge teeter, proposal (6 frames, 8 ticks each, loop)

Plays when Mira stands idle within 0.5 tiles of a void edge. Pure visual warning; she is not pushed.

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 8 | Leans back from the edge, arms out |
| 02 | 8 | Arms swing forward, toes at the lip |
| 03 | 8 | Leans out, glances down |
| 04 | 8 | Arms windmill back |
| 05 | 8 | Steadies, cloak sways |
| 06 | 8 | Leans back again (leads into frame 01) |

### 3.15 Gravity flip (6 frames, 3 ticks each)

Plays when Mira enters or leaves a gravity well (M08). The sprite rotation then follows the new "down". Violet shimmer is a separate effect layer.

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 3 | Body stiffens, cloak lifts, violet shimmer begins |
| 02 | 3 | Feet leave the ground, body at 30 degrees |
| 03 | 3 | Body at 60 degrees, cloak floats |
| 04 | 3 | Body at 120 degrees, arms out |
| 05 | 3 | Body near the new down, cloak sweeps toward the new down |
| 06 | 3 | Settled in the new orientation (leads into fall or idle) |

For 90-degree flips the game plays frames 01 to 04 and rotates to the final angle; for 180-degree flips it plays all six.

### 3.16 Launch surface (4 frames, 3 ticks each)

Plays when Mira touches a launch surface (M07). Followed by the fall frames while she travels.

| Frame | Hold | Pose | Event |
| --- | --- | --- | --- |
| 01 | 3 | Pad glows, Mira squashes onto it | Launch sound |
| 02 | 3 | Stretched along the launch direction | Pad flash |
| 03 | 3 | Fully stretched, cloak trailing | |
| 04 | 3 | Releases the stretch (leads into fall frame 01) | |

### 3.17 Respawn at beacon, proposal (8 frames, 3 ticks each)

Plays when Mira returns to a Loom beacon (M13) after a hazard or a manual restart. Never delays the room timer: the timer rules are in `GAMEPLAY_SYSTEMS.md`, and a practice or speedrun option skips this animation.

| Frame | Hold | Pose |
| --- | --- | --- |
| 01 | 3 | A thin cyan outline appears at the beacon |
| 02 | 3 | Outline fills with pale light |
| 03 | 3 | Mira's body forms, knees bent |
| 04 | 3 | Cloak settles around her |
| 05 | 3 | Mira stands, head down |
| 06 | 3 | Head lifts |
| 07 | 3 | Beacon flame flares |
| 08 | 3 | Neutral (leads into idle frame 01) |

## 4. Animation state selection

| Physics state | Animation |
| --- | --- |
| On ground, no input, speed 0 | Idle (Idle observing after 300 ticks without input in a puzzle room; Edge teeter near a void edge) |
| On ground, speed between 0 and 60% of maximum | Walk |
| On ground, speed above 60% | Run |
| Start from zero above the walk threshold | Run start |
| Release at run speed | Run stop |
| Facing flips on the ground | Turn |
| Jump pressed (or buffered) | Jump start, then Rise |
| Rising, vertical speed above the apex threshold | Jump rise |
| Vertical speed within the apex threshold | Jump apex |
| Falling | Fall |
| Landing | Land soft or Land hard, by fall height |
| Gravity well entered or left | Gravity flip |
| Launch surface touched | Launch surface |
| Respawn | Respawn at beacon |
| On a moving platform | Same as ground states; no extra frames |

Priority when states overlap: Gravity flip, Launch, Land, Jump, Fall, Run stop, Turn, Run start, Run or Walk, Idle.

## 5. Data format

Each animation is an `AnimationData` Resource (`DATA_SCHEMAS.md`): frames, holds in ticks, loop flag, and event markers (footstep, dust, sound). Thresholds (walk speed fraction, apex velocity, hard-landing height, idle-observe delay) live in `MovementConfig`, never in scripts.

## 6. Tests (see `TESTING.md`)

- Every animation's frame count and holds match this file.
- Jump velocity is applied on the tick of the input regardless of the squash frames.
- No animation blocks input or movement.
- Animation advances on the physics tick, not wall-clock time.
- Echo playback shows the same frame on the same tick as the recorded run.
- Footstep events fire only on contact frames.

## 7. AI generation plan

For each animation, generate 6 to 8 key poses with the prompts P1.4 in the character prompt book (see `docs/source/echoes_of_the_void_character_prompts.md`), clean and in-between them in Aseprite or Spine, then export at the holds above. Loops are checked by playing frame 01 after the last frame. Generate State A first and approve it before State B.

## 8. Next

Weapon attack frame lists (each weapon's light, heavy and combo animations built from the frame data) are the next set.
