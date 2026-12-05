# Echoes of the Void — AI Character, Weapon, Monster & Boss Prompt Book

> **Purpose:** Step 1 of the UI/art pipeline. Every group below contains the character details (name, design, skills and combos, stats, weapons, animation description) followed by copy-paste prompts for a different AI image tool.
> **Next step (not in this file):** interactive map levels, rooms and every map element.
> **Status of numbers and names:** names come from the story document; all stats, frame counts and combo names are **proposals** to tune in prototyping.

---

## 0. How to use this file

### 0.1 Recommended pipeline (works with any image AI)

1. **Style lock.** Generate the *Style Test* (0.4) first. Do not continue until the look is premium and matches the palette.
2. **Character sheet.** For each character use the *Character sheet* prompt. Pick one image and save it as the **approved reference** (name it `ID_ref.png`).
3. **Turnaround and expressions.** Re-run with the approved reference attached as an image/character reference (Midjourney `--cref`, Flux/SD IP-Adapter or reference image, Gemini/ChatGPT image attach).
4. **Animation keyframes.** Use the *Animation* prompts. AI tools are weak at consistent frame-by-frame animation, so generate **keyframes** (anticipation, contact, recovery) and clean and in-between them in Aseprite, Spine or Blender 2D.
5. **Cleanup.** Remove backgrounds, fix hands and weapons, unify line weight and colour, export PNG at 2x the final size.
6. **Naming.** `groupID_characterID_state_frame.png`, e.g. `G1_MIRA_run_03.png`.

### 0.2 Global Style Block (GSB), paste at the start of every prompt

```text
premium hand-painted 2D game concept art, atmospheric fantasy science-fiction with luminous ruins, painterly cel-shading with clean confident ink linework of consistent weight, deep indigo (#1B1646), midnight blue (#0F1F4D), pale cyan (#8FE9FF) and violet (#7A5CFF) palette with cream (#F2E8D5), muted blue (#3B5C8F), warm leather brown (#6B4A32) and muted gold (#D9B35B) accents, soft cyan rim light, glowing crystals and geometric mechanism motifs, clear readable silhouette, restrained particle effects, polished indie-game key-art quality, high detail, crisp edges, flat plain white background, no text, no watermark
```

### 0.3 Global Negative Prompt (GN), use wherever the tool supports negatives

```text
blurry, low resolution, 3D render, photorealistic, extra limbs, extra fingers, distorted hands, inconsistent costume, asymmetrical face errors, text, logo, watermark, cropped, busy background, background scenery, gradient banding, muddy colours, oversaturated neon, chibi proportions, bad anatomy, duplicated weapons, copyrighted characters
```

### 0.4 Style Test prompt (run first)

```text
[GSB] A single adventurer standing in a calm pose, short dark hair, hooded blue cloak, cream tunic, brown leather satchel, faintly glowing cyan wrist device, three-quarter view, full body, soft cyan rim light, centered, plenty of margin, concept art style test
```

### 0.5 Colour language (never break these)

| Element | Colour |
| --- | --- |
| Mira's echo (her shadow, puzzle-only ability) | Pale cyan #8FE9FF, 55% opacity, bright cyan outline, subtle trailing particles |
| Enemy echoes (Hollow Echoes, Shades, the Understudy) | Violet-amber outline (#B45CFF to #FFB454), never cyan |
| Interactive puzzle objects | Consistent geometric shapes with clear inactive, active, blocked, timed and echo-operated light states |
| Friendly characters | Warm cream, muted gold and leather tones against the cool world |

### 0.6 Standard output specs

| Asset | Canvas | Notes |
| --- | --- | --- |
| Character sheet | 3:2 or 16:9, 4096 px wide | Front, side, back, details on plain white |
| Weapon sheet | 3:2 | Three views plus detail callouts |
| Animation keyframe strip | 16:9 | 6 to 8 poses left to right, same scale and ground line |
| Final in-game sprite frame | 256 x 256 px per frame (Mira), larger for bosses | 12 fps animation, 60 fps game |

---

# GROUP 1: Main Character (Mira Solenne and her Echo)

## 1.1 Character details: Mira Solenne

| Field | Detail |
| --- | --- |
| **Name** | Mira Solenne |
| **Role** | Playable hero, apprentice cartographer, 19 years old |
| **Personality in motion** | Curious and observant while solving puzzles; decisive and sharp in jumps, dodges and strikes |
| **Silhouette** | Agile, athletic build, short hooded cloak that flows behind her, cross-body map satchel |
| **Key feature** | Luminous cyan wrist device (the Loom), worn on her left wrist |

### Design (from the approved concept image)
- Short dark hair, slightly messy, tucked behind the ears; warm brown skin; focused, curious expression.
- Muted blue hooded cloak with a small gold clasp at the collar; cloak edge is slightly frayed.
- Cream long-sleeved undershirt, sleeves pushed to the forearms, over it a muted blue layered tunic with a leather belt.
- Dark blue trousers, brown knee-high leather boots with buckles, brown fingerless gloves.
- Brown leather cross-body satchel with a flap and rolled map scroll tips peeking out.
- Left wrist: brass-and-crystal Loom band with a pale cyan crystal that glows brighter when recording.

### Costume states (three variants)

| State | When | Visual change |
| --- | --- | --- |
| **A: Traveler** | Chapters I to III | Clean cloak, intact wrist device, no weapon |
| **B: Revived** | Chapters IV to VII | Cloak edge singed, wrist device repaired with thin brass seams and a faint cyan hairline crack-glow, a small satchel patch from Lyra, subtle violet-cyan dust on boots |
| **C: Sword-bearer** | Chapter VII | Same as B plus the Meridian Sword's wick-cord hilt visible on her back sheath |

### Skills and abilities

| Skill | Description |
| --- | --- |
| Precision movement | Run, jump, variable jump height, air control, controlled landing |
| **Echo (core, always available)** | Record up to 6 seconds of movement and interactions, then a pale-cyan shadow replays it exactly. **It cannot attack enemies and enemies cannot attack it; it solves puzzles only** |
| Gravity wells | Flip gravity inside marked zones |
| Momentum transfer | Keep or redirect speed from launch surfaces and moving platforms |
| Light reflection | Rotate mirrors to open gates and reveal routes |
| Combat toolkit (from Chapter IV) | Light attack, Heavy attack, Dodge (short invulnerable step), Parry (tight window, counter), Weapon swap |

### Stats (proposal)

| Stat | Chapters I to III | Chapters IV to VII |
| --- | --- | --- |
| Health | 3 hits (hazards) | 100 (fixed damage values) |
| Move speed | 6.0 tiles/s | 6.0 tiles/s |
| Jump height | 3.2 tiles | 3.2 tiles |
| Dodge distance | n/a | 2.0 tiles, 12 frames invulnerable |
| Parry window | n/a | 8 frames |
| Echo record time | 6 s | 6 s |
| Input buffer | 8 frames | 8 frames |
| Attack | none | set by weapon |

### Weapons
- Chapters I to III: **none** (this is the tragic point at the end of Chapter III).
- Chapter IV: Lantern Knife. Chapter V: Plumb Spear, Prism Chakram. Chapter VI: Hourglass Gauntlets. Chapter VII: **Meridian Sword** (main weapon). Full details in Group 2.

### Animation description (12 fps)

| Animation | Frames | Description |
| --- | --- | --- |
| Idle | 8 | Gentle breathing, cloak sways, thumb checks satchel strap |
| Idle, observing puzzle | 12 | Head tilts, one finger traces the air, wrist crystal pulses slowly |
| Walk | 8 | Light, confident step, cloak trailing |
| Run | 8 | Forward lean, arms pumping, cloak streaming, dust trail |
| Jump start / rise / apex / fall | 3 / 2 / 2 / 3 | Crouch, spring, brief tucked pose at apex, arms out when falling |
| Land | 4 | Knees absorb, cloak drops, small dust ring |
| Gravity flip | 6 | Body rotates through a violet shimmer, cloak lifts toward the new "down" |
| Launch surface | 4 | Pad glows, Mira stretched along the launch direction |
| Record (echo) | 10 | Raises left wrist, crystal flares, cyan ring spreads, she stands still while recording starts |
| Replay (echo summon) | 6 | Wrist flick, cyan afterimage steps out of her shadow |
| Interact (switch/lever) | 6 | Reach, press with palm, glance at the mechanism |
| Rotate mirror | 8 | Both hands on the frame, pull, light flash |
| Hurt | 4 | Flinch back, cloak whip |
| Death (Chapter III) | 14 | Slow collapse, wrist crystal dims, a cyan wisp rises from her chest |
| Revive (Chapter IV) | 16 | Violet-cyan dust gathers, wrist crystal relights, she rises on one knee, empty hands visible |
| Dodge | 6 | Low step, cloak snap, faint cyan streak |
| Parry | 6 | Brace, spark ring on contact, counter-ready pose |
| Weapon swap | 6 | Hand sweeps over the satchel strap, new weapon flashes into place |

## 1.2 Prompts: Mira

### P1.1: Character sheet, State A (Traveler)

```text
[GSB] Full character design sheet of Mira Solenne, a 19-year-old apprentice cartographer. Front view, side view and back view in the same pose, T-pose adjacent neutral stance, consistent proportions, agile athletic build. Short dark slightly messy hair behind the ears, warm brown skin, focused curious expression. Muted blue hooded cloak with a small gold clasp and slightly frayed edge, cream long-sleeved undershirt with sleeves pushed up, muted blue layered tunic with a leather belt, dark blue trousers, brown knee-high leather boots with buckles, brown fingerless gloves, brown leather cross-body map satchel with rolled scroll tips. On her left wrist a brass-and-crystal Loom band with a glowing pale cyan crystal. No weapon. Add three small callout detail panels: the wrist device, the satchel, the boot buckle. Colour swatch strip of the palette below the figure. Plain white background.
Negative: [GN]
```

### P1.2: Turnaround and expression sheet (use approved reference)

```text
[GSB] Using the attached approved reference of Mira Solenne, create a 360-degree turnaround strip (front, three-quarter, side, back) at identical scale, plus a second row with six facial expressions in close-up: calm, curious, determined, surprised, worried, quiet relief. Keep the exact costume, hair, wrist device and colours of the reference. Plain white background, even spacing.
Negative: [GN]
```

### P1.3: State B (Revived) and State C (Sword-bearer)

```text
[GSB] Using the attached approved reference of Mira Solenne, redesign her as a revived survivor. Same face and hair. Her cloak edge is singed and torn at the hem, the wrist device is cracked and repaired with thin brass seams leaving a faint cyan hairline crack-glow, a small hand-stitched patch on the satchel, violet-cyan dust on her boots. Tired but resolute expression, empty hands. Front, side and back views on white, then a second figure on the right wearing the same outfit with a wick-cord sword hilt visible over her shoulder.
Negative: [GN]
```

### P1.4: Animation keyframes, locomotion

```text
[GSB] Using the attached approved reference of Mira Solenne, a keyframe strip of 8 poses of a RUN CYCLE in side view facing right on one ground line, equal spacing, same scale: contact, down, passing, up, contact, down, passing, up. Forward lean, arms pumping, cloak streaming behind, small dust puffs at the feet, pale cyan glow at the left wrist. Plain white background.
Negative: [GN]
```

```text
[GSB] Using the attached approved reference of Mira Solenne, a keyframe strip of 8 poses of a JUMP in side view facing right, equal spacing, same scale: crouch, spring, rise, apex tuck, fall with arms out, pre-landing, landing absorb, recover. Cloak reacts to each pose, small dust ring on landing. Plain white background.
Negative: [GN]
```

### P1.5: Animation keyframes, echo recording and puzzle actions

```text
[GSB] Using the attached approved reference of Mira Solenne, a keyframe strip of 8 poses of RECORDING AN ECHO in side view facing right: neutral, raises left wrist, crystal flares with a cyan ring, ring spreads, arm holds, flick forward, a translucent cyan afterimage of Mira steps out of her shadow, afterimage stabilises. Pale cyan glow, subtle trailing particles. Plain white background.
Negative: [GN]
```

```text
[GSB] Using the attached approved reference of Mira Solenne, a keyframe strip of 6 poses of INTERACTING with puzzle mechanisms: pressing a pressure switch, pulling a lever, rotating a mirror frame with both hands, and a victory glance. Side view facing right, same scale, clear readable hands. Plain white background.
Negative: [GN]
```

### P1.6: Animation keyframes, combat basics (Chapter IV onward)

```text
[GSB] Using the attached approved reference of Mira Solenne (State B, revived), a keyframe strip of 8 poses of a DODGE and a PARRY in side view facing right: low dodge step with cyan speed streak, cloak snap, recover; then parry brace, spark ring on contact, counter-ready crouch. Empty hands, same scale and ground line. Plain white background.
Negative: [GN]
```

### P1.7: Death and revival cinematic keyframes

```text
[GSB] Using the attached approved reference of Mira Solenne, a sequence of 6 painted keyframes of her DEATH: reaching for a lever, struck by white-cyan light, cloak lifts, collapse, the wrist crystal dims, a cyan wisp rises from her chest. Then 6 keyframes of her REVIVAL in a dark violet underworld: dust gathers, crystal relights, she opens her eyes, rises on one knee, looks at her empty hands, stands. Emotional, restrained, cinematic framing, no background clutter.
Negative: [GN]
```

---

## 1.3 Mira's Echo (shadow of the character)

### Details

| Field | Detail |
| --- | --- |
| **Name** | The Echo (Mira's shadow) |
| **Role** | Core puzzle ability used from the first room to the last |
| **Rule** | **Cannot attack or damage enemies; enemies cannot see, target or hurt it.** It only repeats movement and interactions to solve puzzles |
| **Look** | Exact translucent copy of Mira's current outfit, pale cyan outline, 55% opacity, soft inner glow, subtle trailing particles |
| **Playback indicator** | A small cyan marker above its head shows the next recorded action |
| **States** | Recording ghost, replaying, paused, blocked (red-violet flicker), success (bright pulse), fading out |

### Animation description

| Animation | Frames | Description |
| --- | --- | --- |
| Spawn | 8 | Peels out of Mira's shadow with a ring ripple |
| Replay (any Mira animation) | same as Mira | Always mirrors Mira's exact animation set at 55% opacity |
| Paused | 6 | Holds still, outline pulses slowly |
| Blocked | 6 | Outline stutters, tiny red-violet cracks |
| Success interaction | 6 | Brief bright flash, ring expands |
| Despawn | 8 | Breaks into cyan particles drifting upward |

### Prompts

```text
[GSB] The Echo of Mira Solenne: a translucent pale-cyan (#8FE9FF) afterimage duplicate of Mira, 55% opacity, bright cyan outline, soft inner glow, subtle trailing particles behind her cloak, small cyan marker floating above her head showing the next recorded action. Shown in a mid-run pose, side view, on a plain white background (render the transparency against white with a faint blue glow). Keep her exact outfit and silhouette from the approved reference, only as a luminous ghost.
Negative: [GN]
```

```text
[GSB] A 2 x 3 sheet of the Echo of Mira in six states, labelled by position only (no text): recording, replaying, paused, blocked (red-violet flicker and tiny cracks), success (bright pulse ring), fading into cyan particles. Same pose in each cell, same scale, plain white background.
Negative: [GN]
```
---

# GROUP 2: Mira's Weapons and Combo Animations

**Rules for all weapons**
- Mira has **no weapon in Chapters I to III**. The Lantern Knife (Chapter IV) is her first.
- Two weapons are equipped at once; the Meridian Sword replaces the second slot in Chapter VII.
- Combat uses fixed frames and fixed damage, no randomness. Timing format: **startup / active / recovery** in game frames at 60 fps.
- **The Echo never fights.** Weapons are used only by Mira. Her shadow can repeat weapon actions on puzzle objects (a rope, a crystal), never on enemies.

## 2.1 Lantern Knife

| Field | Detail |
| --- | --- |
| **Obtained** | Chapter IV, from Lyra at the Wick camp |
| **Design** | Short curved blade (about 40 cm) of pale steel lit by a thin cyan edge-glow, brass lantern-style guard, wrapped cord grip, a small glowing wick-crystal pommel |
| **Role** | Fast, precise, tool for cutting ropes and breaking shielded crystals |
| **Stats** | Light 8 dmg (4/2/6), Heavy 14 dmg (9/3/12), reach 1.0 tile, speed fastest |

**Combos**

| Combo | Input | Effect |
| --- | --- | --- |
| Three-Count | L, L, L | Three quick slashes, last one pushes the enemy back |
| Wick Flick | L, L, H | Two cuts then an upward flick that launches light enemies |
| Snuff Counter | Parry, then L | Instant counter that extinguishes a Hollow Echo's telegraph |
| Cinder Dash | Dodge, then L | Dashing slash through a gap |

**Animation description:** Idle holds the knife low, wick-crystal flickers; Three-Count is rhythmic left-right-left with cyan arcs; Wick Flick ends with a crescent-moon upward arc and sparks; Snuff Counter is a sharp short stab with a ring of embers; Cinder Dash leaves a violet-cyan streak.

### Prompts

```text
[GSB] Weapon design sheet of the Lantern Knife: a short curved blade about 40 cm long, pale steel with a thin cyan edge-glow, brass lantern-style crossguard with small glass panels, wrapped dark cord grip, a small glowing cyan wick-crystal pommel. Three views (side, top, three-quarter) plus three detail callouts (guard glass, cord wrap, pommel crystal). Premium hand-painted prop design, plain white background.
Negative: [GN]
```

```text
[GSB] Using the approved reference of Mira Solenne, a keyframe strip of 8 poses of the THREE-COUNT combo with the Lantern Knife in side view facing right: ready stance, slash 1 anticipation, slash 1 contact with cyan arc, slash 2 contact, slash 3 anticipation, slash 3 contact with knockback burst, follow-through, recovery. Each pose on the same ground line and scale, motion arcs in pale cyan, small spark bursts at contact. Plain white background.
Negative: [GN]
```

## 2.2 Plumb Spear

| Field | Detail |
| --- | --- |
| **Obtained** | Chapter V, from Brannoch in the Gravity Gardens |
| **Design** | About 1.8 m heartwood shaft with fig-wood inlays, leaf-shaped brass head, a small plumb weight hanging on a short cyan cord just below the head, leather grip wraps |
| **Role** | Long reach, pulling enemies and objects, aerial slam that interacts with gravity wells |
| **Stats** | Light 10 dmg (7/3/10), Heavy 18 dmg (12/4/16), reach 2.5 tiles, speed medium |

| Combo | Input | Effect |
| --- | --- | --- |
| Plumb Line | L, L | Two straight thrusts at full reach |
| Tether Pull | H | Hooks a lighter enemy or object and pulls it to Mira |
| Plumb Drop | Aerial H | Falling slam with a small shockwave |
| Gravity Skewer | L, H (inside a gravity well) | Thrust that follows the flipped gravity direction |

**Animation description:** Thrusts are long and linear with the plumb weight swinging; Tether Pull throws a thin cyan thread that snaps taut; Plumb Drop is a downward dive with a ring shockwave; in gravity wells the whole pose rotates with the flip.

```text
[GSB] Weapon design sheet of the Plumb Spear: about 1.8 m heartwood shaft with carved fig-wood inlays, leaf-shaped brass spearhead, a small plumb-bob weight hanging on a short glowing cyan cord just below the head, leather grip wraps, small brass end cap. Three views plus three detail callouts (spearhead, plumb weight and cord, inlay carving). Premium hand-painted prop design, plain white background.
Negative: [GN]
```

```text
[GSB] Using the approved reference of Mira Solenne, a keyframe strip of 8 poses of the PLUMB DROP and TETHER PULL with the Plumb Spear in side view facing right: ready stance, leap, spear raised overhead, dive with plumb weight trailing, impact with ring shockwave, recover; then throw of a thin cyan thread, thread snaps taut pulling a target. Same scale and ground line, clear motion lines. Plain white background.
Negative: [GN]
```

## 2.3 Prism Chakram

| Field | Detail |
| --- | --- |
| **Obtained** | Chapter V, forged by Kesh from Lumen's core shard |
| **Design** | A flat ring blade about 30 cm across with a crystalline prism segment on one arc, brass outer rim, a thin pale cyan inner glow, a hand grip cutout |
| **Role** | Ranged weapon, reflects beams, solves light puzzles |
| **Stats** | Light 7 dmg (6/2/8), Heavy 12 dmg (10/3/14), range 6 tiles, speed fast |

| Combo | Input | Effect |
| --- | --- | --- |
| Glint | L | Throw and return |
| Triple Refraction | L, L, L | Throw that ricochets off up to three surfaces |
| Mirror Catch | Parry | Reflects an enemy beam back at its source |
| Halo Guard | Hold H | Chakram orbits Mira and blocks projectiles |

**Animation description:** Throws spin with cyan light trails; Triple Refraction leaves a zigzag light ribbon; Mirror Catch catches a beam and splits it into a prism glint; Halo Guard is a bright ring spinning around Mira.

```text
[GSB] Weapon design sheet of the Prism Chakram: a flat ring blade about 30 cm across, brass outer rim, one arc replaced by a clear faceted prism crystal that splits light into pale cyan and violet, thin cyan inner glow, a small hand-grip cutout on the inner edge. Three views (front, side, three-quarter) plus detail callouts (prism segment, rim engraving). Premium hand-painted prop design, plain white background.
Negative: [GN]
```

```text
[GSB] Using the approved reference of Mira Solenne, a keyframe strip of 8 poses of the TRIPLE REFRACTION throw with the Prism Chakram in side view facing right: wind-up, release, chakram mid-air with spiral trail, first ricochet off a crystal wall, second ricochet, third ricochet, chakram returns, catch. Zigzag pale cyan light ribbon connecting the frames, same scale and ground line. Plain white background.
Negative: [GN]
```

## 2.4 Hourglass Gauntlets

| Field | Detail |
| --- | --- |
| **Obtained** | Chapter VI, from Neru in the reading room |
| **Design** | Pair of brass-and-leather gauntlets, a small sealed hourglass crystal on each forearm with glowing cyan sand, engraved Maker numerals on the knuckles |
| **Role** | Close-range delayed hits, time-stop on heavy objects, timed switch puzzles |
| **Stats** | Light 9 dmg + delayed 9 dmg (8/2/10), Heavy 20 dmg (14/4/18), reach 0.8 tile, speed medium |

| Combo | Input | Effect |
| --- | --- | --- |
| Pause Strike | L | Hit that lands twice: now and 0.5 s later |
| Sandfall | L, L, H | Rapid punches, then an overhead slam that releases a sand burst |
| Time-Stop Palm | Hold H | Freezes a Weight or a platform for 2 seconds |
| Rewind Parry | Parry | Wider parry window (10 frames) that sends a short rewind pulse |

**Animation description:** The second hit appears as a faint copy of the first punch landing after a pause; Time-Stop Palm is an open palm with a frozen ring of sand particles; hourglasses glow brighter as a hit is queued.

```text
[GSB] Weapon design sheet of the Hourglass Gauntlets: a pair of brass-and-dark-leather gauntlets, each with a small sealed glass hourglass embedded on the forearm filled with glowing pale cyan sand, engraved Maker numerals across the knuckle plates, layered finger plates, a muted gold trim. Three views of one gauntlet (side, top, inner palm) plus a pair shown together, and detail callouts (hourglass, knuckle engraving). Premium hand-painted prop design, plain white background.
Negative: [GN]
```

```text
[GSB] Using the approved reference of Mira Solenne, a keyframe strip of 8 poses of the PAUSE STRIKE and TIME-STOP PALM with the Hourglass Gauntlets in side view facing right: punch contact, a faint copy of the punch hovering, the delayed second hit landing; then an open palm raised with a frozen ring of cyan sand particles in the air. Same scale and ground line, clear readable hands. Plain white background.
Negative: [GN]
```

## 2.5 The Meridian Sword (main weapon)

| Field | Detail |
| --- | --- |
| **Obtained** | Chapter VII, after the three trials (Lyra, Brannoch, Oren); joined at the Core forge |
| **Design** | Pale single-edged blade with a thin cyan line through its center, a lens set into the crossguard, a wick-cord wrapped hilt (from Lyra), a heartwood guard (from Brannoch), small brass fittings; the cyan line brightens during combos |
| **Role** | Final weapon, balanced, every swing is followed half a beat later by a faint afterstrike |
| **Stats** | Light 12 dmg (6/3/9), Heavy 22 dmg (11/4/15), afterstrike 6 dmg, reach 1.6 tiles |

| Combo | Input | Effect |
| --- | --- | --- |
| Meridian Cut | L, L, L, H | Four-hit chain with an afterstrike on the last hit |
| Long Arc | H | Long cut that marks the target for an afterstrike |
| Horizon Break | Aerial H | Plunging slash with a horizontal shockwave |
| Resonant Stance | Parry, then L | Counter with afterstrike |

**Animation description:** Idle shows the blade resting on her shoulder with the cyan line pulsing; each swing leaves a pale blue arc, and half a beat later a fainter second arc follows along the same path; the final hit of Meridian Cut flares the cyan line white.

```text
[GSB] Weapon design sheet of the Meridian Sword: a pale single-edged blade of about 90 cm with a thin glowing cyan line running through its center, a clear lens set into the crossguard, a wick-cord wrapped hilt, a carved heartwood crossguard, small brass fittings, an elegant simple silhouette. Three views (full length side, three-quarter, top) plus detail callouts (lens guard, hilt wrap, the glowing center line), and a smaller image of the sword with its cyan line blazing. Premium hand-painted legendary-weapon design, plain white background.
Negative: [GN]
```

```text
[GSB] Using the approved reference of Mira Solenne (State C, Sword-bearer), a keyframe strip of 8 poses of the MERIDIAN CUT four-hit combo with the Meridian Sword in side view facing right: ready stance, slash 1 contact, slash 2 contact, slash 3 contact, heavy wind-up, heavy contact with a white-blazing cyan line, a faint second afterstrike arc half a beat later, recovery. Pale blue main arcs and fainter second arcs, same scale and ground line. Plain white background.
Negative: [GN]
```

```text
[GSB] Cinematic key art of Mira Solenne drawing the Meridian Sword for the first time at the Core forge, three-quarter view, the cyan line along the blade blazing, three small glowing fragments (a wick-cord, a heartwood piece and a lens) fusing into the sword behind her, dramatic soft cyan light, deep indigo and violet backdrop with only soft abstract shapes.
Negative: [GN]
```

## 2.6 Weapon swap card (UI reference)

```text
[GSB] A clean 2D UI-ready icon sheet of five weapon icons on a plain white background in one row: Lantern Knife, Plumb Spear, Prism Chakram, Hourglass Gauntlets, Meridian Sword. Each icon is a front-facing glossy hand-painted emblem inside a circular frame with a thin cyan outer ring, consistent size and lighting, no text.
Negative: [GN]
```
---

# GROUP 3: Side Characters

**Common rules:** all are non-combatants except where noted; stats listed are for dialogue-scene behaviour and for any helper moments. Use the Style Test look and the colour language in 0.5. Friendly characters use warm cream, gold and leather tones against the cool world.

## 3.1 Master Oren Vael (mentor)

| Field | Detail |
| --- | --- |
| **Role** | Senior Lantern Guild cartographer, Mira's mentor who raised her; guides her through the speaking-glass; gives Trial C in Chapter VII |
| **Age and build** | About 65, tall, slightly stooped, thin |
| **Design** | Long white-grey hair tied back, trimmed beard, round brass spectacles, deep indigo long coat with brass cartographer pins, ink-stained gloves, a worn walking staff, a cracked lens "speaking-glass" on a chain |
| **Personality** | Gruff, kind, hides the truth out of love |
| **Skills** | Chart reading, ink and compass work, reading the star-fix lens |
| **Stats** | Non-combatant; health n/a; walk speed 3.0 tiles/s |
| **Weapon/props** | Walking staff, speaking-glass, brass compass |

**Animation description (12 fps):** Idle leans on the staff, adjusts spectacles (10 f); Walk with a careful limp (8 f); Talk gesture, tapping a chart (8 f); Write/draw a route with a pen (10 f); Worried, holds the speaking-glass to his ear (8 f); Collapse of relief when Mira returns (10 f).

```text
[GSB] Character design sheet of Master Oren Vael, a 65-year-old tall slightly stooped cartographer mentor. Long white-grey hair tied back, neatly trimmed beard, round brass spectacles, deep indigo long coat with brass cartographer pins and a high collar, ink-stained leather gloves, worn walking staff, a cracked glass lens on a chain at his chest. Kind, tired, wise face. Front, side and back views plus three detail callouts (the lens, the pins, the glove). Warm gold and cream accents against cool indigo. Plain white background.
Negative: [GN]
```

```text
[GSB] Using the approved reference of Oren Vael, a keyframe strip of 8 poses in side view: leaning on his staff, adjusting spectacles, walking with a limp, pointing at a chart, writing a route line, holding the glowing speaking-glass to his ear, a worried frown, a relieved smile. Same scale and ground line. Plain white background.
Negative: [GN]
```

## 3.2 Kesh Odrin (skiff pilot)

| Field | Detail |
| --- | --- |
| **Role** | Salvager and ferry pilot, comic relief and loyal ally, forges the Prism Chakram in Chapter V |
| **Age and build** | About 32, lean, wiry |
| **Design** | Weathered tan skin, sharp grin, messy brown hair, aviator goggles on his forehead, a faded red scarf, a patched brown leather jacket with a scorch mark on one sleeve, rope coil on the belt, fingerless gloves, sturdy boots |
| **Skills** | Piloting the skiff *Last Resort*, rope work, metal salvage and forging |
| **Stats** | Non-combatant; walk 4.0 tiles/s; skiff top speed 12 tiles/s |
| **Weapon/props** | Grappling rope, hammer, the skiff *Last Resort* |

**Animation description (12 fps):** Idle leans on the skiff rail (8 f); Steering the wheel (8 f); Painting the hull (10 f); Sarcastic shrug (6 f); Forge hammering (10 f); Skiff dive in the cinematic (6 f).

```text
[GSB] Character design sheet of Kesh Odrin, a 32-year-old lean wiry skiff pilot and salvager. Weathered tan skin, sharp confident grin, messy brown hair, aviator goggles on his forehead, faded red scarf, patched brown leather jacket with a scorch mark on one sleeve, rope coil on his belt, fingerless gloves, sturdy boots. Front, side and back views plus detail callouts (goggles, scorch mark, rope coil). Warm cream, red and leather tones. Plain white background.
Negative: [GN]
```

```text
[GSB] A design sheet of Kesh's skiff "Last Resort": a small battered wooden sky-skiff with patched cream sails, a ship's wheel, glowing cyan gravity-thread cables, rope rigging, a faded red stripe along the hull, side view and three-quarter view and a top view, with detail callouts (wheel, hull patches, cyan gravity cable). Plain white background.
Negative: [GN]
```

## 3.3 Neru (Archivist)

| Field | Detail |
| --- | --- |
| **Role** | Keeper of the Suspended Archives; the last complete Maker echo; gives the Hourglass Gauntlets in Chapter VI |
| **Age and build** | Looks about 70, small, upright |
| **Design** | Silver hair in a neat bun, kind lined face, long soft grey robe with subtle geometric embroidery, a kettle always warm, faintly translucent edges that pass through light gates, a gentle pale cyan outline when she stands in light |
| **Skills** | Memory-reading, archive knowledge, passing through matter |
| **Stats** | Non-combatant; cannot be hit; walk 2.0 tiles/s |
| **Weapon/props** | Kettle and teacup, brass key, archive ledger |

**Animation description (12 fps):** Pours tea with steam that always curls the same way (12 f); Walks through a light gate (8 f); Offers the gauntlets with both hands (8 f); Quiet nod (6 f); Final drinking of tea in the ending (10 f).

```text
[GSB] Character design sheet of Neru, an elderly archivist who looks about 70. Silver hair in a neat bun, kind lined face, long soft grey robe with subtle geometric embroidery, small and upright, faintly translucent at the edges with a gentle pale cyan outline, holding a small brass kettle. Front, side and back views plus detail callouts (embroidery, kettle, cyan outline). Plain white background.
Negative: [GN]
```

```text
[GSB] A keyframe strip of 8 poses of Neru pouring tea in side view: lifting the kettle, tilting, steam curling up in a looping spiral, the same steam shape repeating, setting the cup down, a quiet smile, standing, walking through a beam of light with the beam passing through her body. Pale cyan outline, same scale. Plain white background.
Negative: [GN]
```

## 3.4 Tavi (child)

| Field | Detail |
| --- | --- |
| **Role** | Ten-year-old from Lantern Reach who chases "ghosts" and stows away; finds her sister Wren |
| **Design** | Short messy hair with a chalk smudge, oversized scarf and patched coat, huge satchel of chalk, bright curious eyes, chalk-dusted fingers |
| **Skills** | Chalk drawing, spotting hidden marks, running through narrow gaps |
| **Stats** | Non-combatant; walk 4.5 tiles/s |
| **Weapon/props** | Chalk sticks, toy Chakram (side mission) |

**Animation description (12 fps):** Idle bounces on her toes (8 f); Drawing a chalk mark (8 f); Run (8 f); Surprised pop out of a crate (6 f); Hugging Wren (8 f).

```text
[GSB] Character design sheet of Tavi, a ten-year-old energetic girl. Short messy hair with a smudge of white chalk, bright curious eyes, oversized dusty scarf, patched warm coat, huge canvas satchel full of chalk sticks, chalk-dusted fingers. Front, side and back views plus detail callouts (satchel, chalk, scarf). Warm cream and orange accents. Plain white background.
Negative: [GN]
```

```text
[GSB] A keyframe strip of 8 poses of Tavi in side view: bouncing idle, drawing a chalk mark on a wall, running with the scarf streaming, popping out of a crate with surprise, pointing excitedly, hugging her older sister, waving, holding a toy chakram. Same scale. Plain white background.
Negative: [GN]
```

## 3.5 Wren (Tavi's sister)

| Field | Detail |
| --- | --- |
| **Role** | Fifteen-year-old gardener who gets trapped in the Gravity Gardens |
| **Design** | Brown braid, moss-stained green work apron over a cream blouse, gardening gloves, herb basket on her back, calm sturdy look |
| **Skills** | Plant care, moss gathering, quiet stubbornness |
| **Stats** | Non-combatant; walk 3.5 tiles/s |

**Animation description (12 fps):** Idle with basket (8 f); Picking moss (8 f); Trapped, waving for help (8 f); Scolds Tavi then hugs (8 f).

```text
[GSB] Character design sheet of Wren, a fifteen-year-old gardener. Brown braided hair, moss-stained green apron over a cream blouse, brown gardening gloves, woven herb basket on her back, calm sturdy expression. Front, side and back views plus detail callouts (basket, apron stains, gloves). Muted green, cream and brown tones. Plain white background.
Negative: [GN]
```

## 3.6 Brannoch (Gardens warden)

| Field | Detail |
| --- | --- |
| **Role** | Hostile, then loyal warden of the Gravity Gardens; gives the Plumb Spear and Trial B in Chapter VII |
| **Age and build** | About 55, tall, broad |
| **Design** | Thick moss-green cloak, bark-textured shoulder armor, long grey beard with small leaves, weathered face, a long pruning hook, glowing seed pouch |
| **Skills** | Gravity gardening, root control, polearm combat |
| **Stats** | Non-combatant in the story; if he appears in a scene fight, health 140, attack 12, speed 3.5 tiles/s |
| **Weapon/props** | Pruning hook, seed pouch, fig sapling |

**Animation description (12 fps):** Idle with hook planted (8 f); Pruning swing (8 f); Walks heavily (8 f); Kneels by the fig sapling (10 f); Lowers the hook in trust (6 f).

```text
[GSB] Character design sheet of Brannoch, a tall broad 55-year-old gardener-warden. Thick moss-green hooded cloak, bark-textured shoulder armor, long grey beard with tiny leaves, weathered stern face, carrying a long pruning hook with a curved brass blade and a glowing seed pouch on the belt. Front, side and back views plus detail callouts (shoulder bark, pruning hook, seed pouch). Green, brown and cream tones with faint cyan seed glow. Plain white background.
Negative: [GN]
```

```text
[GSB] A keyframe strip of 8 poses of Brannoch in side view: standing with the hook planted, a wide pruning swing, a slow heavy walk, kneeling to touch a fig sapling, planting a seed, lowering the hook in trust, a rare small smile, lifting a glowing seed. Same scale and ground line. Plain white background.
Negative: [GN]
```

## 3.7 Lyra (Memory Keeper)

| Field | Detail |
| --- | --- |
| **Role** | Keeper of the Understory lantern camp (the Wick); calm, protective; gives the Lantern Knife in Chapter IV and Trial A in Chapter VII |
| **Age and build** | Looks about 40, slender, graceful |
| **Design** | Long silver braid, soft grey-blue long robe with lantern-wick stitching, a hanging lantern staff, faint cyan glow in her eyes, small pendant lamps on the belt |
| **Skills** | Memory keeping, lantern light that calms Hollow Echoes, light weapon instruction |
| **Stats** | Non-combatant; walk 2.5 tiles/s |
| **Weapon/props** | Lantern staff, wicks |

**Animation description (12 fps):** Idle holds the lantern (8 f); Hands over the knife (8 f); Lantern raised to calm an echo (10 f); Walks with soft steps (8 f); Teaches a combo stance (8 f).

```text
[GSB] Character design sheet of Lyra, the Memory Keeper who looks about 40. Slender graceful build, long silver braid, soft grey-blue long robe with lantern-wick stitching, a tall lantern staff with a glass lantern and a gently glowing flame, faint pale cyan glow in her eyes, small pendant lamps on her belt. Calm protective expression. Front, side and back views plus detail callouts (lantern, stitching, pendant lamps). Plain white background.
Negative: [GN]
```

## 3.8 Nox (mechanical companion)

| Field | Detail |
| --- | --- |
| **Role** | Small ancient exploration machine that scans mechanisms, translates symbols and reveals hidden rooms; light comic relief |
| **Design** | Hovering rounded brass shell about 30 cm across, one cyan lens eye, two small stabiliser fins, tiny antenna, scratched and polished patches |
| **Skills** | Scanning, hint pings, symbol translation, hidden room detection |
| **Stats** | Non-combatant; hover speed 6.0 tiles/s; cannot be hit |

**Animation description (12 fps):** Idle bob (8 f); Scan with a cyan fan beam (8 f); Excited spin (6 f); Dim when sad (6 f); Fly beside Mira (8 f).

```text
[GSB] Design sheet of Nox, a small hovering ancient exploration robot. Rounded polished brass shell about 30 cm across with scratches and patched plates, a single round cyan lens eye with an expressive iris, two small stabiliser fins, a tiny antenna with a glowing tip, a faint cyan glow under the body. Front, side, back and top views plus expression close-ups (curious, excited, sad, scanning). Plain white background.
Negative: [GN]
```

## 3.9 Ysolde Quen (Maker architect, appears only as an echo)

| Field | Detail |
| --- | --- |
| **Role** | Founder of the Makers and inventor of the Loom; appears only as a translucent echo; her unfinished last gesture drives the ending |
| **Design** | Tall woman in a long high-collared coat, hair pinned back, a measuring compass tool in one hand, a calm resolute face; fully translucent pale cyan with a gold outline |
| **Skills** | Architecture, echo engineering; cannot interact except to repeat one gesture |
| **Stats** | Not a combatant; cannot be hit; walk 2.0 tiles/s |

**Animation description (12 fps):** Reaches for the lever (10 f); Steadies herself (8 f); Looks at Mira (8 f); Fades with her last word unfinished (12 f).

```text
[GSB] Character design sheet of Ysolde Quen, a tall woman in a long high-collared coat with a faint gold trim, hair pinned back, a measuring compass tool in one hand, a calm resolute face. Rendered as a translucent pale cyan echo with a gold-tinted outline, soft inner glow, subtle trailing particles. Front, side and back views plus a close-up of her face. Plain white background.
Negative: [GN]
```
---

# GROUP 4: Monsters (regular enemies)

**Rules:** enemy echoes use a **violet-amber outline** (#B45CFF to #FFB454), never cyan. Every enemy has a clear telegraph and a looped readable pattern. **Mira's shadow echo is ignored by all enemies and cannot be hurt by them.** Attack damage is fixed.

## 4.1 Hollow Echo

| Field | Detail |
| --- | --- |
| **Appears** | Chapter IV onward, the most common enemy |
| **Design** | Faceless humanoid silhouette of violet-amber translucent light, glowing core cracks along the chest, tattered cloak fragments breaking into particles, dim empty eyes |
| **Behaviour** | Walks a fixed loop; strikes when Mira touches its path |
| **Stats** | Health 30, attack 10 per hit, speed 2.5 tiles/s, telegraph 20 frames |
| **Attacks / combos** | Lunge (16 frame windup), two-hit swipe |
| **Counter** | Any weapon; dodge the telegraph |

**Animation description (12 fps):** Idle loop walk (8 f); Telegraph raises one arm and glows (6 f); Lunge (6 f); Hurt flicker (4 f); Death dissolves into particles (8 f).

```text
[GSB] Enemy design sheet of a Hollow Echo: a faceless humanoid silhouette made of translucent violet-amber light, glowing core cracks along the chest, tattered cloak fragments breaking into floating particles, dim empty eyes, hunched walking posture. Violet-amber outline (#B45CFF to #FFB454), NOT cyan. Front, side and back views plus detail callouts (chest cracks, particle edge). Plain white background.
Negative: [GN]
```

```text
[GSB] Using the approved reference of the Hollow Echo, a keyframe strip of 8 poses in side view facing left: loop walk, telegraph with raised glowing arm, lunge, swipe, hurt flicker, stagger, dissolve start, dissolve end into particles. Violet-amber outline, same scale and ground line. Plain white background.
Negative: [GN]
```

## 4.2 Static Bearer

| Field | Detail |
| --- | --- |
| **Appears** | Chapter IV onward |
| **Design** | Stocky armored echo with a large tower shield made of crackling static crystals, violet-amber core glow in the visor slit, heavy plated shoulders |
| **Behaviour** | Shielded, advances in set steps |
| **Stats** | Health 60, attack 14, speed 1.8 tiles/s, telegraph 24 frames |
| **Attacks / combos** | Shield bash, overhead chop |
| **Counter** | Parry, then counter |

**Animation description (12 fps):** Slow march (8 f); Shield up (4 f); Bash (6 f); Stagger after parry (6 f); Death collapses into static (8 f).

```text
[GSB] Enemy design sheet of a Static Bearer: a stocky armored echo with a large tower shield made of crackling violet-amber static crystals, a glowing visor slit, heavy plated shoulders, tattered cloth strips. Violet-amber outline, NOT cyan. Front, side and back views plus detail callouts (shield crystals, visor). Plain white background.
Negative: [GN]
```

## 4.3 Lenser

| Field | Detail |
| --- | --- |
| **Appears** | Mirrored Halls and Chapter V rooms |
| **Design** | Floating lens-head construct: a large faceted glass lens in a brass ring body, three small orbiting fins, a violet-amber core |
| **Behaviour** | Fires a beam on a timer |
| **Stats** | Health 25, beam damage 12, rotation speed 90 degrees/s |
| **Counter** | Reflect with the Chakram or block with Halo Guard |

**Animation description (12 fps):** Idle hover (8 f); Charge (6 f); Beam fire (4 f); Stunned (6 f); Shatter (8 f).

```text
[GSB] Enemy design sheet of a Lenser: a floating lens-head construct with a large faceted glass lens set in a brass ring body, three small orbiting fins, a violet-amber core glow, a thin beam emitter. Violet-amber outline, NOT cyan. Front, side and three-quarter views plus the beam charging and firing. Plain white background.
Negative: [GN]
```

## 4.4 Shade

| Field | Detail |
| --- | --- |
| **Appears** | Chapter V onward |
| **Design** | A dark violet silhouette in Mira's exact shape, no face, amber outline, trailing smoky edges |
| **Behaviour** | Copies Mira's last 3 seconds |
| **Stats** | Health 40, attack 10, speed 6.0 tiles/s |
| **Counter** | Break the pattern with a different route |

**Animation description (12 fps):** Mirrors Mira's run, jump and attack at a 3-second delay (8 f each); Dissolves when its pattern fails (8 f).

```text
[GSB] Enemy design sheet of a Shade: a dark violet silhouette in the exact outline of a young traveler with a hooded cloak, no face, glowing amber outline, smoky trailing edges, faint amber cracks. Violet-amber outline, NOT cyan. Front, side and back views plus a motion trail. Plain white background.
Negative: [GN]
```

## 4.5 Weight

| Field | Detail |
| --- | --- |
| **Appears** | Chapter VI onward |
| **Design** | Heavy, slow stone-and-brass golem, hanging chains, cracked glowing amber core in the chest, huge fists |
| **Behaviour** | Slow, area slam |
| **Stats** | Health 120, attack 24, speed 1.2 tiles/s, telegraph 40 frames |
| **Counter** | Hourglass Gauntlets or a timed switch trap |

**Animation description (12 fps):** Heavy step (8 f); Slam telegraph (8 f); Slam impact with ring shockwave (6 f); Frozen by Time-Stop Palm (4 f); Collapse (10 f).

```text
[GSB] Enemy design sheet of a Weight: a heavy slow stone-and-brass golem with hanging chains, a cracked glowing amber core in the chest, huge fists, small head, engraved Maker numerals on the shoulders. Violet-amber glow, NOT cyan. Front, side and back views plus detail callouts (core, chains). Plain white background.
Negative: [GN]
```

---

# GROUP 5: Bosses

**Boss rule:** bosses are puzzle encounters first. Difficulty comes from patterns, route planning and Mira's shadow solving the room's mechanism; the player never uses the shadow to fight. Boss health is in **stagger bars** (low), and every phase has a documented no-hit route.

## 5.1 Vigil (Chapter I)

| Field | Detail |
| --- | --- |
| **Role** | Observatory guardian that tests whether Mira has earned the Loom |
| **Design** | A large orrery: concentric brass rings that unfold into a guardian shape with a single glass eye, glowing cyan inscriptions, small crystal planets orbiting |
| **Phases** | 1: Two Locks. 2: Wide Orbit. 3: Collapse |
| **Stats** | Puzzle boss; fight length target 3 to 4 min; 3 switch cycles per phase |
| **Attacks** | Ring sweep, falling tiles, beam sweep |
| **Voice** | Calm, mechanical |

**Animation description (12 fps):** Awakening unfold (16 f); Eye scan (8 f); Ring sweep (10 f); Collapse (10 f); Dim shutdown (14 f).

```text
[GSB] Boss design sheet of Vigil, a large orrery guardian: concentric brass rings unfolding into a towering guardian shape with a single glowing glass eye at the centre, engraved cyan inscriptions on every ring, small crystal planets orbiting, geometric Maker architecture, imposing but elegant. Front view, side view, a second image with the rings fully unfolded, and detail callouts (eye, ring engraving). Plain white background.
Negative: [GN]
```

```text
[GSB] A keyframe strip of 6 poses of Vigil's three phases in front view: rings still, rings unfolding, ring sweep with a cyan beam, floor tiles falling, rings colliding, final dim shutdown. Same scale and ground line. Plain white background.
Negative: [GN]
```

## 5.2 Thornwheel (Chapter II, returns in Chapter V)

| Field | Detail |
| --- | --- |
| **Role** | Gravity-corrupted root titan, once a fig tree Brannoch's mother planted |
| **Design** | A huge rotating wheel of twisted roots wrapped around an old fig trunk, glowing violet gravity-corruption veins, small fig leaves, a hollow in the trunk that looks like a mournful face |
| **Phases** | 1: Roots slam into their own base. 2: Timed sweeps. 3: Double gravity flip |
| **Stats** | Chapter V version: 3 stagger bars, attack 18 per hit |
| **Attacks** | Root sweep, root slam, vine grab |

**Animation description (12 fps):** Idle slow rotation (12 f); Root sweep (10 f); Slam (8 f); Stagger (8 f); Fall and a fig sapling shows (12 f).

```text
[GSB] Boss design sheet of Thornwheel, a gravity-corrupted root titan: a huge rotating wheel of twisted roots wrapped around an old fig trunk, glowing violet veins of gravity corruption, small fig leaves and fruit, a hollow in the trunk that looks like a mournful face, moss and floating soil fragments. Front view and three-quarter view, plus a close-up of the trunk hollow. Plain white background.
Negative: [GN]
```

## 5.3 Lumen, the Prism Regent (Chapter II) and Lumen's Shade (Chapter V mini-boss)

| Field | Detail |
| --- | --- |
| **Role** | Mirrored Halls guardian that mistakes every visitor for an intruder from the Hollowing |
| **Design** | A tall crystal figure with a faceted prism head, mirror-panel robes, a core crystal in the chest that refracts light, quiet regal posture |
| **Phases** | 1: Mirror beams. 2: Shards. 3: Split reflection |
| **Stats** | Puzzle boss; Lumen's Shade: health 70, attack 12, a 20-second symmetry duel |
| **Attacks** | Beam, shard rain, reflection split |
| **Voice** | Loud, formal |

**Animation description (12 fps):** Stands (8 f); Beam charge (8 f); Shard rain (10 f); Split reflection (8 f); Core dims (12 f).

```text
[GSB] Boss design sheet of Lumen, the Prism Regent: a tall crystal figure with a faceted prism head, robes made of mirror panels, a glowing refracting crystal core in the chest, regal calm posture, cyan and violet light splits. Front, side and back views, plus a second figure darker and cracked representing Lumen's Shade. Plain white background.
Negative: [GN]
```

## 5.4 The Understudy (Chapter IV)

| Field | Detail |
| --- | --- |
| **Role** | Mira's own death echo, an enemy boss in the Understory that copies her moves |
| **Design** | A violet-amber version of Mira in her Traveler outfit but singed and torn, no face, the wrist device cracked and empty, using the Lantern Knife |
| **Phases** | 1: Mirrors her movements. 2: Adds the Three-Count. 3: Splits into two Shades |
| **Stats** | Health 3 stagger bars, attack 12 |
| **Rule** | Violet-amber outline so it is never confused with Mira's cyan shadow |

**Animation description (12 fps):** Mirror run (8 f); Three-Count (8 f); Split into two (8 f); Collapse (10 f).

```text
[GSB] Boss design sheet of the Understudy, a dark violet-amber echo version of Mira Solenne in her Traveler outfit (hooded cloak, tunic, satchel) but singed and torn, no face, the wrist device cracked and empty, holding a short curved Lantern Knife. Violet-amber outline (#B45CFF to #FFB454), NOT cyan. Front, side and back views plus a motion trail. Plain white background.
Negative: [GN]
```

## 5.5 The Redactor / Aven (Chapter III and Chapter VI)

| Field | Detail |
| --- | --- |
| **Role** | Archive eraser that deleted the records of the Hollowing; reborn in Chapter VI as **Aven**, its lost name |
| **Design** | A wall of white panels that unfolds into a vast machine with a central scanning eye; in Chapter VI the white is cracked and a small human face mask appears behind the eye |
| **Phases** | 1: Scan beams. 2: Deleting platforms. 3: Reversed erase pulse |
| **Stats** | Chapter VI version: 4 stagger bars, attack 16 |
| **Attacks** | Scan sweep, platform deletion, erase pulse |

**Animation description (12 fps):** Panel unfold (16 f); Scan beam sweep (10 f); Platform delete (8 f); Crack and glitch (10 f); Shutdown (14 f).

```text
[GSB] Boss design sheet of the Redactor, a vast archive-eraser machine: a wall of smooth white rectangular panels that unfolds into a towering structure with a central scanning eye, thin white scanning beams, small violet fault lines. Front view and the unfolded view, plus a second version cracked and glitching with a small calm human face mask revealed behind the eye (this is Aven). Plain white background.
Negative: [GN]
```

## 5.6 The Chorus (Chapter III)

| Field | Detail |
| --- | --- |
| **Role** | The engine's accumulated incomplete echoes, speaking as one |
| **Design** | Hundreds of translucent figures merged into one huge shape, a mass of cyan silhouettes with reaching hands and one central glowing core, thousands of tiny arms, drifting fragments of old rooms |
| **Phases** | 1: Memory Storm. 2: Burning Light. 3: The Unfinished Gesture |
| **Stats** | Puzzle boss; 3 phases, each with a documented no-hit route |
| **Voice** | Overlapping voices |

**Animation description (12 fps):** Rise and merge (16 f); Fragment throw (10 f); Burning beam (10 f); Soften and fade (14 f).

```text
[GSB] Boss design sheet of the Chorus, a mass of hundreds of translucent pale cyan human silhouettes merged into one huge looming shape with reaching hands and a central glowing white core, thousands of tiny arms, drifting fragments of old rooms and stairs, soft luminous cyan with violet depth. Front view and a close-up of the central core. Plain white background.
Negative: [GN]
```

## 5.7 The Warden (Chapter VII, final boss)

| Field | Detail |
| --- | --- |
| **Role** | The ancient intelligence that maintains the echo network; believes repetition is continuity and change is loss |
| **Design** | A cathedral-like machine with a tall vertical-slit eye in a ring of mirror-panel arms, clock gears, antique brass and indigo stone, violet-amber core |
| **Phases** | 1: The Repeating World (copies Mira's moves). 2: The Broken Laws (gravity, mirrors, platforms). 3: The Memory Storm (multiple shades). 4: The Final Synchronization (unstable, glitching) |
| **Stats** | 6 stagger bars, attack 20; copies Mira's last combo |
| **Rule** | Mira's cyan shadow still solves the arena puzzles; only her weapons hurt the Warden |
| **Voice** | Cold, logical |

**Animation description (12 fps):** Eye opening (16 f); Mirror arm sweep (10 f); Gravity warp (12 f); Copy-combo (10 f); Unstable glitching (12 f); Collapse (16 f).

```text
[GSB] Boss design sheet of the Warden, the final guardian of the echo network: a cathedral-like machine with a tall vertical-slit glowing eye in a ring of mirror-panel arms, large clock gears, antique brass and indigo stone, a violet-amber core, geometric Maker architecture, imposing and elegant. Front view, a second view with arms extended, a third view unstable and glitching, plus detail callouts (eye, mirror arm, gears). Plain white background.
Negative: [GN]
```

---

# GROUP 6: Final Quality Checklist

- [ ] The Style Test looks premium and matches the palette before anything else is generated.
- [ ] Every character has an approved reference image and a named file.
- [ ] Mira's echo is always pale cyan and never attacks; enemy echoes are always violet-amber.
- [ ] Weapons are shown in hand only after their sheet is approved.
- [ ] Animation keyframes keep the same scale, ground line and lighting.
- [ ] Hands, weapons and cloaks are checked frame by frame for AI errors.
- [ ] All assets are exported on transparent backgrounds and named by group, character and state.

**Next step (separate file):** the interactive map: levels, rooms, puzzle elements (switches, gates, mirrors, gravity wells, launch surfaces, moving platforms), backgrounds, hazards and collectibles, each with premium prompts and state variants.

