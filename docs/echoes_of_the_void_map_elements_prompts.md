# Echoes of the Void — AI Map Element & Environment Prompt Book

> **Purpose:** Step 2 of the UI/art pipeline. Every element that can appear in a level or room, with details, states, animation descriptions and premium prompts for different image AIs.
> **Companion file:** `echoes_of_the_void_character_prompts.md` (characters, weapons, monsters, bosses). Use the same Global Style Block and Negative Prompt.
> **Status of numbers and names:** sizes, timings and counts are **proposals** to tune in prototyping.

---

## 0. How to use this file

### 0.1 Pipeline
1. **Style lock.** Run the Style Test from the character file first; keep the same palette and line weight.
2. **Element state sheets.** Generate each mechanism as a **state sheet** (all states side by side). Approve one per element.
3. **Tilesets and backgrounds.** Generate the world tileset and background after the mechanisms, so the mechanisms visibly stand out from the scenery.
4. **Cleanup.** Slice into 64 px tiles, make seamless edges, remove backgrounds, export PNG at 2x.
5. **Naming.** `MAP_<ID>_<state>_<frame>.png`, e.g. `MAP_M01_active_02.png`.

### 0.2 Global Style Block (GSB), same as the character file

```text
premium hand-painted 2D game concept art, atmospheric fantasy science-fiction with luminous ruins, painterly cel-shading with clean confident ink linework of consistent weight, deep indigo (#1B1646), midnight blue (#0F1F4D), pale cyan (#8FE9FF) and violet (#7A5CFF) palette with cream (#F2E8D5), muted blue (#3B5C8F), warm leather brown (#6B4A32) and muted gold (#D9B35B) accents, soft cyan rim light, glowing crystals and geometric mechanism motifs, clear readable silhouette, restrained particle effects, polished indie-game key-art quality, high detail, crisp edges, flat plain white background, no text, no watermark
```

### 0.3 Global Negative Prompt (GN)

```text
blurry, low resolution, 3D render, photorealistic, text, logo, watermark, cropped, busy background, muddy colours, oversaturated neon, inconsistent perspective, perspective distortion, characters, people, copyrighted designs, gradient banding
```

### 0.4 Map-element style rules
- **Perspective:** strict 2D side view for mechanisms and tiles (no vanishing-point perspective); backgrounds may use soft atmospheric depth.
- **Tile size:** 64 x 64 px; mechanisms are multiples of a tile. A 1920 x 1080 screen shows about 30 x 17 tiles.
- **Silhouette first:** puzzle elements must be readable against the scenery at thumbnail size. Mechanisms use cooler cyan/violet glows and crisp outlines; scenery stays softer and lower contrast.
- **Readability rule:** every mechanism shows its state clearly (see 0.5) and never relies on colour alone: also change shape, glyph or animation.

### 0.5 Standard state key (used by every mechanism)

| State | Look | Extra cue (not colour alone) |
| --- | --- | --- |
| **Inactive** | Dim blue-grey, no glow, dark crystal | Closed or lowered shape |
| **Active** | Steady pale cyan (#8FE9FF) glow | Open or raised shape, small particle rise |
| **Blocked** | Red-violet (#C2456E) flicker | Jagged cracks, short stutter animation |
| **Timed** | Gold (#D9B35B) pulse with a countdown ring | Ring shrinks until the state ends |
| **Echo-operated** | Cyan ring with a small echo glyph (a doubled arc) | Ring rotates slowly when the echo is holding it |

### 0.6 Room template (for every puzzle room)

| Item | Rule |
| --- | --- |
| Room size | Up to 30 x 17 tiles for single-screen rooms; boss arenas up to 40 x 20 tiles |
| Entry | Loom beacon checkpoint at the entrance |
| Exit | Exit door (M14) opens when the room's goal is met |
| Medals | Time, Actions, Memory (collectible); combat rooms add Clean |
| Camera | Fixed or soft-follow; never hides the exit or the main mechanism |
| Determinism | All moving parts run on fixed loops so routes are repeatable |

---

# GROUP 1: Core Puzzle Mechanisms

For each mechanism, generate a **state sheet** (all five states in one image, side by side, same scale). In-game animation at 12 fps.

## M01 Pressure Plate

| Field | Detail |
| --- | --- |
| **Function** | Held open by Mira or an echo standing on it; releases when stepped off |
| **Size** | 2 x 0.5 tiles |
| **Design** | Carved stone plate set in the floor with a bevelled brass frame and a central crystal |
| **Animation** | Inactive: plate raised. Active: plate sinks and the crystal lights (6 f). Echo-operated: cyan ring around the plate |

```text
[GSB] Game asset state sheet of a Pressure Plate, strict 2D side view: a carved indigo stone plate set into the floor with a bevelled brass frame and a central crystal. Five states side by side, same scale: inactive (raised, dark crystal), active (sunken, pale cyan glowing crystal), blocked (red-violet flicker, cracks), timed (gold pulse with a shrinking countdown ring), echo-operated (cyan ring with a small doubled-arc glyph). Plain white background.
Negative: [GN]
```

## M02 Lever

| Field | Detail |
| --- | --- |
| **Function** | Pulled once to toggle a mechanism; stays in position |
| **Size** | 1 x 1.5 tiles |
| **Design** | Brass lever with a crystal grip on a stone pedestal, engraved Maker symbols |
| **Animation** | Pull (6 f), lock click, small light pulse travelling along a conduit to the target |

```text
[GSB] Game asset state sheet of a Lever, strict 2D side view: a brass lever with a faceted crystal grip on a carved stone pedestal with engraved Maker symbols and a thin conduit line leaving the base. Five states side by side, same scale: inactive (lever up, dim), active (lever down, cyan glow and light travelling along the conduit), blocked (red-violet flicker), timed (gold pulse ring), echo-operated (cyan ring with echo glyph). Plain white background.
Negative: [GN]
```

## M03 Sliding Gate

| Field | Detail |
| --- | --- |
| **Function** | Blocks a passage until its linked switch is active |
| **Size** | 2 x 4 tiles |
| **Design** | Two carved stone panels that slide apart, glowing seam, brass rails |
| **Animation** | Open (8 f), close (8 f), seam glow follows the state |

```text
[GSB] Game asset state sheet of a Sliding Gate, strict 2D side view: two tall carved indigo stone panels with brass rails and a glowing seam between them. Five states side by side, same scale: inactive (closed, dark seam), active (open, cyan seam), blocked (closed, red-violet cracks), timed (half-open, gold pulse), echo-operated (open, cyan ring with echo glyph). Plain white background.
Negative: [GN]
```

## M04 Timed Gate

| Field | Detail |
| --- | --- |
| **Function** | Opens for a few seconds after activation, then closes |
| **Size** | 2 x 4 tiles |
| **Design** | Like the sliding gate but with a gold countdown ring over the seam and hourglass-shaped trim |
| **Animation** | Ring shrinks over the open time; the last second flashes (6 f) |

```text
[GSB] Game asset state sheet of a Timed Gate, strict 2D side view: tall carved stone panels with hourglass-shaped brass trim and a large gold countdown ring around the central seam. Five states side by side, same scale: closed idle, open with a full gold ring, open with a half-shrunk ring, open with a nearly empty flashing ring, closing. Plain white background.
Negative: [GN]
```

## M05 Moving Platform

| Field | Detail |
| --- | --- |
| **Function** | Carries Mira along a fixed rail loop; transfers momentum |
| **Size** | 3 x 0.75 tiles |
| **Design** | Floating brass-and-stone slab with underside crystal thrusters and a thin rail line |
| **Animation** | Hover bob (8 f), thruster flicker, direction arrows glow |

```text
[GSB] Game asset state sheet of a Moving Platform, strict 2D side view: a floating brass-and-stone slab about three tiles wide with glowing cyan underside crystal thrusters, carved top edge, a thin rail line shown beside it. Five states side by side: stationary inactive, moving right with a trailing glow, moving left, blocked (red-violet flicker), timed (gold pulse). Plain white background.
Negative: [GN]
```

## M06 Echo Platform (temporary platform)

| Field | Detail |
| --- | --- |
| **Function** | Appears only while Mira's echo stands on it or activates it; vanishes when the echo ends |
| **Size** | 2 x 0.5 tiles |
| **Design** | Maker stair or ledge made of translucent cyan light blocks, solid geometric outline |
| **Animation** | Fade in (6 f), solid hum, fade out (6 f) |

```text
[GSB] Game asset state sheet of an Echo Platform, strict 2D side view: a Maker stair step made of translucent pale cyan light blocks with a solid geometric outline and small rising particles. Five states side by side: invisible faint outline, fading in, solid with a doubled-arc glyph, blocked (red-violet flicker), fading out. Plain white background.
Negative: [GN]
```

## M07 Launch Surface

| Field | Detail |
| --- | --- |
| **Function** | Launches Mira in a fixed direction while preserving or redirecting momentum |
| **Size** | 2 x 0.5 tiles |
| **Design** | Angled brass pad with a coiled crystal spring and direction chevrons |
| **Animation** | Idle glow (6 f), launch compress and release (6 f) |

```text
[GSB] Game asset state sheet of a Launch Surface, strict 2D side view: an angled brass pad with a coiled cyan crystal spring and glowing direction chevrons. Five states side by side: inactive dim, charged (compressed), launching (burst of cyan light), blocked (red-violet flicker), timed (gold pulse). Plain white background.
Negative: [GN]
```

## M08 Gravity Well Zone

| Field | Detail |
| --- | --- |
| **Function** | A marked zone that flips gravity down, up, left or right while Mira is inside |
| **Size** | Zones from 4 x 4 to 12 x 8 tiles |
| **Design** | Violet translucent field bounded by thin brass corner posts, swirling arrows showing gravity direction |
| **Animation** | Flowing arrows (8 f), pulse on entry (6 f) |

```text
[GSB] Game asset state sheet of a Gravity Well Zone, strict 2D side view: a rectangular violet translucent field bounded by four small brass corner posts with glowing crystal tips, swirling directional arrows inside showing gravity direction. Four versions side by side labelled by arrow direction only: gravity down, up, left, right; plus a pulsing entry flash. Plain white background.
Negative: [GN]
```

## M09 Rotating Mirror

| Field | Detail |
| --- | --- |
| **Function** | Reflects a light beam; rotated in 22.5 degree steps by Mira or an echo |
| **Size** | 1 x 1 tile on a pedestal |
| **Design** | Square brass frame with a polished mirror plate on a stone pedestal with a turning handle |
| **Animation** | Rotate (8 f), beam sparkle |

```text
[GSB] Game asset state sheet of a Rotating Mirror, strict 2D side view: a square brass frame holding a polished mirror plate on a carved stone pedestal with a turning handle and fine angle tick marks. Show eight rotation angles in a row (0, 22.5, 45, 67.5, 90, 112.5, 135, 157.5 degrees) with a pale cyan reflection glint, plus a blocked state with red-violet cracks. Plain white background.
Negative: [GN]
```

## M10 Light Emitter and Receptor

| Field | Detail |
| --- | --- |
| **Function** | Emitter fires a beam; receptor opens a gate when hit |
| **Size** | 1 x 1 tile each |
| **Design** | Emitter: brass prism cannon. Receptor: crystal socket with a dark lens |
| **Animation** | Emitter charge (6 f); receptor lights when the beam arrives (6 f) |

```text
[GSB] Game asset state sheet of a Light Emitter and Light Receptor, strict 2D side view: left, a brass prism cannon with a glowing cyan lens firing a thin straight beam; right, a crystal socket receptor with a dark lens. Five states each: inactive, beam charging, beam active, receptor lit, blocked with red-violet flicker. Plain white background.
Negative: [GN]
```

## M11 Light Gate

| Field | Detail |
| --- | --- |
| **Function** | A gate that opens only while a receptor is lit |
| **Size** | 2 x 4 tiles |
| **Design** | Glass-and-brass gate with beam channels along the frame |
| **Animation** | Light flows along the channels when active (8 f) |

```text
[GSB] Game asset state sheet of a Light Gate, strict 2D side view: a tall glass-and-brass gate with thin beam channels running along its frame. Five states side by side: closed dark, light flowing along the channels, open with a cyan glow, blocked with red-violet flicker, timed gold pulse. Plain white background.
Negative: [GN]
```

## M12 Time-Stop Zone

| Field | Detail |
| --- | --- |
| **Function** | A marked area where moving objects freeze for 2 seconds when triggered by the Hourglass Gauntlets or a switch |
| **Size** | 4 x 4 to 8 x 6 tiles |
| **Design** | Translucent amber-gold field with floating frozen sand particles and a faint hourglass emblem on the ground |
| **Animation** | Sand drifts then locks in place (8 f); gold countdown ring |

```text
[GSB] Game asset state sheet of a Time-Stop Zone, strict 2D side view: a translucent amber-gold field with frozen floating sand particles, a faint hourglass emblem on the ground and a gold countdown ring. Four states: idle drifting sand, activated (particles lock in place), counting down (ring shrinking), ending with a soft flash. Plain white background.
Negative: [GN]
```

## M13 Loom Beacon (checkpoint)

| Field | Detail |
| --- | --- |
| **Function** | Saves progress; restores Mira on death |
| **Size** | 1 x 2 tiles |
| **Design** | A tall brass post with a floating cyan crystal and a small ring of orbiting light |
| **Animation** | Idle bob (8 f); activate flash (6 f) |

```text
[GSB] Game asset state sheet of a Loom Beacon checkpoint, strict 2D side view: a tall slender brass post with a floating faceted cyan crystal on top and a small ring of orbiting light. Four states side by side: inactive dim, activating with a bright flash, active glowing, used and dimmed. Plain white background.
Negative: [GN]
```

## M14 Exit Door (room portal)

| Field | Detail |
| --- | --- |
| **Function** | Ends the room when its goal is met; shows the medal criteria on approach |
| **Size** | 3 x 4 tiles |
| **Design** | A Maker archway with carved inscriptions and a luminous door of woven light |
| **Animation** | Idle shimmer (8 f); open (10 f) |

```text
[GSB] Game asset state sheet of an Exit Door, strict 2D side view: a tall Maker stone archway with carved inscriptions and a luminous door of woven pale cyan light. Four states side by side: closed dark, opening, open with bright light, blocked with red-violet flicker. Plain white background.
Negative: [GN]
```

## M15 Breakable Crystal and Cuttable Rope (weapon puzzle objects)

| Field | Detail |
| --- | --- |
| **Function** | Broken or cut by Mira's weapons (or by her echo repeating a recorded weapon action on puzzle objects, never on enemies) |
| **Size** | Crystal 1 x 1; rope 0.25 x 3 |
| **Design** | A shielded violet crystal block; a thick frayed rope with a small cyan knot |
| **Animation** | Crack (6 f), shatter (8 f); rope snap (6 f) |

```text
[GSB] Game asset state sheet of weapon puzzle objects, strict 2D side view: left, a shielded violet crystal block shown whole, cracked, shattered into fragments; right, a thick frayed rope with a small glowing cyan knot shown intact, half cut, snapped with the ends swinging. Plain white background.
Negative: [GN]
```
---

# GROUP 2: Hazards and Collectibles

## M16 Scan Beam (Redactor hazard)

| Field | Detail |
| --- | --- |
| **Function** | A sweeping white beam that deletes any echo it touches and damages Mira (Records Vault and the Redactor fights) |
| **Size** | 0.5 tiles wide, full room height |
| **Design** | Thin white beam with a faint violet fringe, emitter panel with a lens |
| **Animation** | Charge (8 f), sweep (loop), erase flash where it touches an echo (6 f) |

```text
[GSB] Game asset state sheet of a Scan Beam hazard, strict 2D side view: a white-hot thin vertical beam with a faint violet fringe from a smooth white panel emitter with a small lens. Four states side by side: emitter dim, charging, sweeping beam, erase flash with cyan particles where it touches a faint cyan echo outline. Plain white background.
Negative: [GN]
```

## M17 Falling Tiles

| Field | Detail |
| --- | --- |
| **Function** | Floor tiles that fall in a fixed order after Mira touches them |
| **Size** | 1 x 0.5 tile each |
| **Design** | Weathered stone tiles with glowing fracture lines |
| **Animation** | Tremble (6 f), crack (4 f), fall (6 f), respawn on reset |

```text
[GSB] Game asset state sheet of Falling Tiles, strict 2D side view: a weathered indigo stone tile with glowing cyan fracture lines shown stable, trembling, cracking, falling with dust, and fully gone. Plain white background.
Negative: [GN]
```

## M18 Void Edge and M19 Crystal Thorns

| Field | Detail |
| --- | --- |
| **Void Edge** | Island lip with a dark gradient below; falling resets to the last beacon |
| **Crystal Thorns** | Fixed violet-black crystal spikes that damage on touch; never move |
| **Animation** | Void edge: drifting dust (8 f); thorns: faint glint (6 f) |

```text
[GSB] Game asset sheet of two hazards, strict 2D side view: left, a floating island lip with a soft dark gradient dropping into void and faint drifting dust; right, a cluster of violet-black crystal thorns with a faint cyan glint at the tips. Plain white background.
Negative: [GN]
```

## M20 Collectibles

| Item | Chapter | Function | Design |
| --- | --- | --- | --- |
| **Memory Fragment** | I to II | Optional; adds a slot in The Keeping ending | A small glowing cyan shard with a tiny human silhouette inside |
| **Star-Chart** | I | Optional map collectible | A rolled parchment tied with blue thread |
| **Hollow Mark** | V | Dropped by strong enemies; unlocks combos | A dark violet coin with an amber crack |
| **Wind Recording** | IV | Hint for a secret room | A small brass tube with a glowing spiral |
| **Chalk Mark** | III, VII | Tavi's secret marks | A white chalk star with a small arrow |
| **Name Card** | VI | Spells AVEN | A torn index card with a single letter glow |
| **Maker Letter** | III | Lore | A folded cream letter with a gold seal |

```text
[GSB] Game icon sheet of seven collectible items on a plain white background, in one row, each with a soft glow and a tiny shadow, same scale, premium hand-painted: a glowing cyan shard with a tiny human silhouette inside, a rolled parchment tied with blue thread, a dark violet coin with an amber crack, a small brass tube with a glowing spiral, a white chalk star with a small arrow, a torn cream index card with one glowing letter, a folded cream letter with a gold seal.
Negative: [GN]
```

---

# GROUP 3: World Environment Kits

For every world generate **A) a modular tileset with props** and **B) a background key art**. The background has three readable depth bands (far, mid, near); keep the playable layer low contrast so mechanisms stand out.

| ID | World | Chapters | Room count | Mood |
| --- | --- | --- | --- | --- |
| W1 | Lantern Reach and Drift Dock (hub) | I to VII | hub | Warm lamplight on cool dusk |
| W2 | Tern's Rest Observatory | I | 16 | Quiet, dusty, star-lit |
| W3 | Gravity Gardens | II, V | 12 + 10 | Lush, surreal, upside-down |
| W4 | Mirrored Halls | II, V | 12 + 10 | Cold, refined, bright refractions |
| W5 | Suspended Archives | II, VI | 12 + 20 | Vertical, hushed, scholarly |
| W6 | The Understory (the Wick) | IV | 14 | Dark, underworld violet |
| W7 | Engine Core and Records Vault | III, VII | 18 + 6 | Monumental, sacred, tense |
| W8 | Void Sky (shared backdrop) | all | n/a | Vast indigo with nebulae |

## W1 Lantern Reach and Drift Dock

**Details:** a drifting village island of stone houses, rope bridges and hanging lanterns; the Drift Dock is a timber and rope pier tied to a cliff with the skiff *Last Resort*. Materials: warm stone, timber, rope, brass lanterns. Ambient: drifting embers, gently swinging lanterns, floating dust. Mechanisms emphasized: tutorial plates and switches.

```text
[GSB] Modular 2D platformer tileset and prop sheet for the Lantern Reach hub village, strict side view on a 64 px grid: warm weathered stone ground tiles (top, fill, corners, ledges), timber walkways and rope bridges, stone house wall segments with small arched windows, hanging brass lanterns glowing warm gold, wooden crates and barrels, a chalk-marked wall, a Guild house door, a pier segment with rope rails, a cistern, a map table with scattered charts. Low-contrast scenery, plain white background, items spaced and labelled by position only.
Negative: [GN]
```

```text
[GSB] Wide cinematic background key art for Lantern Reach at dusk, 16:9: a drifting village island of warm stone houses and hanging lanterns in the middle distance, a snapped bridge in the foreground, far layer of soft indigo clouds and distant floating islands, a huge violet nebula in the sky, warm gold lamp light against cool indigo, soft atmospheric depth, no characters, playable foreground kept low contrast.
Negative: [GN]
```

## W2 Tern's Rest Observatory

**Details:** a ruined Maker observatory with a broken dome, giant brass star-fix lens, dusty stone stairs and cyan inscriptions. Materials: pale stone, brass, glass. Ambient: floating dust motes, faint star glints. Mechanisms emphasized: plates, sliding gates, moving platforms, first echo rooms.

```text
[GSB] Modular 2D platformer tileset and prop sheet for a ruined Maker observatory, strict side view on a 64 px grid: pale carved stone floor tiles with cyan inscriptions, cracked stair steps, curved dome wall segments, brass ring frames, a large brass star-fix lens, broken pillars, hanging chains, observation windows with starlight, dust-covered telescopes, a central pedestal with a glowing cyan band. Low-contrast scenery, plain white background, spaced items.
Negative: [GN]
```

```text
[GSB] Wide cinematic background key art for a ruined Maker observatory interior, 16:9: a vast broken dome open to a starry indigo sky with a violet nebula, giant brass rings floating in the air, shafts of cyan starlight through dust, far layer of distant dome ribs, mid layer of broken pillars and floating chunks, near layer of dark silhouette edges, quiet and awe-inspiring, no characters.
Negative: [GN]
```

## W3 Gravity Gardens

**Details:** upside-down meadows, floating soil, glowing moss, trees growing from ceilings, gravity wells. Materials: soil, root wood, moss, brass planters. Ambient: floating water droplets, drifting pollen, falling leaves in all directions. Mechanisms emphasized: gravity wells, launch surfaces, echo platforms.

```text
[GSB] Modular 2D platformer tileset and prop sheet for the Gravity Gardens, strict side view on a 64 px grid: rich dark soil ground tiles with glowing moss on top and on the underside, gnarled root wood ledges, brass planter boxes, floating soil clumps, upside-down trees with hanging leaves, glowing mushrooms, fig branches, floating water droplets, vine ropes, a stone gate overgrown with moss. Low-contrast scenery with soft green-teal accents against indigo, plain white background, spaced items.
Negative: [GN]
```

```text
[GSB] Wide cinematic background key art for the Gravity Gardens, 16:9: a bowl of upside-down meadows with trees growing downward, floating soil islands, floating water droplets catching cyan light, glowing moss, distant violet gravity swirl, far layer of misty indigo, mid layer of root arches, near layer of leaf silhouettes, lush but surreal, no characters.
Negative: [GN]
```

## W4 Mirrored Halls

**Details:** a Maker palace of angled mirrors, crystal pillars and polished floors; hidden routes seen only through mirrors. Materials: polished stone, brass, mirror glass, prism crystal. Ambient: slow light beams, glints, drifting reflections. Mechanisms emphasized: mirrors, emitters, receptors, light gates.

```text
[GSB] Modular 2D platformer tileset and prop sheet for the Mirrored Halls, strict side view on a 64 px grid: polished pale-indigo floor tiles with mirror inlays, crystal pillars, angled mirror panels in brass frames, prism chandeliers, glass balustrades, tall arched mirror windows, a throne dais, crystal sconces. Cold refined palette with cyan and violet glints, low-contrast scenery, plain white background, spaced items.
Negative: [GN]
```

```text
[GSB] Wide cinematic background key art for the Mirrored Halls, 16:9: a long colonnaded hall of mirrors and crystal pillars receding into soft depth, thin cyan and violet light beams crossing the space, a vaulted ceiling of prism glass, polished reflective floor, far layer of misty indigo, mid layer of mirror arches, near layer of dark pillar silhouettes, elegant and cold, no characters.
Negative: [GN]
```

## W5 Suspended Archives

**Details:** a vertical library of shelves, chains and hanging platforms, with a quiet reading room and a kettle at the top. Materials: dark wood, brass, parchment, chains. Ambient: drifting paper scraps, soft lamplight, floating dust. Mechanisms emphasized: gravity wells, light gates, timed gates, time-stop zones, memory stations.

```text
[GSB] Modular 2D platformer tileset and prop sheet for the Suspended Archives, strict side view on a 64 px grid: dark wood shelf platforms, brass chains and hooks, book stacks, hanging ladders, parchment scrolls, brass reading lamps with warm gold light, stone landing tiles, round reading table, kettle, memory-station pedestal with a glowing cyan crystal, ledger podium. Warm gold lamplight against indigo, low-contrast scenery, plain white background, spaced items.
Negative: [GN]
```

```text
[GSB] Wide cinematic background key art for the Suspended Archives, 16:9: an immense vertical library shaft of shelves and hanging platforms rising into dark, countless books, brass chains, soft warm lamplight pools, drifting paper scraps, cyan memory crystals glowing in the distance, far layer of misty indigo, mid layer of shelves, near layer of chain silhouettes, hushed and scholarly, no characters.
Negative: [GN]
```

## W6 The Understory (the Wick)

**Details:** the dark underside of Orra where dead echoes drift; the Wick is a small lantern camp with warm light. Materials: black-violet rock, hanging roots, wick lanterns. Ambient: drifting violet-amber embers, faint echo silhouettes in the distance. Mechanisms emphasized: first weapon rooms, rope and crystal puzzles.

```text
[GSB] Modular 2D platformer tileset and prop sheet for the Understory, strict side view on a 64 px grid: dark violet-black rock ground tiles with glowing violet-amber cracks, hanging roots, floating rock chunks, a small lantern camp (a warm lantern on a post, a tent, a training yard with a wooden practice dummy), rope bridges, crystal clusters, drifting ember particles. Dark underworld palette with warm gold camp light, low-contrast scenery, plain white background, spaced items.
Negative: [GN]
```

```text
[GSB] Wide cinematic background key art for the Understory, 16:9: the dark underside of a floating world, huge inverted rock spires, faint violet-amber echo silhouettes drifting in the distance, a single warm lantern camp glowing in the middle distance, a thin line of cyan light far above, far layer of deep violet mist, mid layer of hanging roots, near layer of dark rock silhouettes, melancholic, no characters.
Negative: [GN]
```

## W7 Engine Core and Records Vault

**Details:** the sacred machine heart of Orra: gears, cradles, towering consoles and the sealed vault of records. Materials: dark stone, brass, white panels, glowing conduits. Ambient: rising cyan motes, faint echo figures walking loops, thrumming light. Mechanisms emphasized: every mechanic combined, scan beams, echo stairs.

```text
[GSB] Modular 2D platformer tileset and prop sheet for the Engine Core and Records Vault, strict side view on a 64 px grid: dark carved stone floor with glowing cyan conduit lines, brass gear platforms, towering console segments, white archive panel walls, vault door segments, the original Loom cradle with a pedestal, a lever marked with a Maker emblem, chain bridges, Maker staircases of translucent light. Monumental, sacred, low-contrast scenery, plain white background, spaced items.
Negative: [GN]
```

```text
[GSB] Wide cinematic background key art for the Engine Core, 16:9: a vast cathedral-like chamber of rotating brass gears and glowing conduits, a central luminous cradle, hundreds of faint cyan echo figures walking in loops along the walls, rising cyan motes, far layer of misty indigo, mid layer of towering gears, near layer of dark console silhouettes, awe and dread, no characters in the foreground.
Negative: [GN]
```

## W8 Void Sky (shared backdrop)

```text
[GSB] Wide cinematic background key art of the cosmic void, 16:9: a deep indigo sky with soft violet nebulae, scattered tiny stars, dozens of distant floating islands as small dark silhouettes with tiny warm lights, a faint cyan engine glow in the far distance, large calm composition with soft atmospheric depth, no characters, no foreground clutter.
Negative: [GN]
```

---

# GROUP 4: Level Map and Level Select UI

The interactive map is a hand-drawn chart of Orra that grows as Mira restores routes.

## L01 World Map Parchment

| Field | Detail |
| --- | --- |
| **Function** | The level-select screen: a cartographer's chart of Orra with islands as world nodes, routes as lines that draw themselves when restored |
| **Design** | Aged cream parchment with indigo ink, faint cyan star-lines, brass corner pins, compass rose |
| **Animation** | Routes draw in (12 f), nodes light up when unlocked, Nox pings new rooms |

```text
[GSB] Game UI background of a cartographer's world map of floating islands, 16:9: aged cream parchment with fine indigo ink drawing of nine small floating islands connected by dotted routes, faint cyan star-lines, brass corner pins, a compass rose, hand-drawn coastline hatching, soft vignette, large empty spaces for UI nodes, premium hand-painted, no text.
Negative: [GN]
```

## L02 Level Node Icons (states)

| State | Look |
| --- | --- |
| **Locked** | Dim grey-blue seal, no glow |
| **Unlocked** | Pale cyan ring with a small crystal |
| **In progress** | Half-filled ring |
| **Completed** | Solid ring with a small gold stamp |
| **Expert** | Violet ring with a double-arc glyph |
| **Boss** | Larger node with an eye emblem |

```text
[GSB] A UI icon sheet of six level-select node icons in a row on a plain white background, same scale, circular brass-framed seals: locked (dim grey-blue seal), unlocked (pale cyan ring with a small crystal), in progress (half-filled cyan ring), completed (solid ring with a small gold stamp), expert (violet ring with a double-arc glyph), boss (a larger node with an eye emblem). Premium hand-painted, no text.
Negative: [GN]
```

## L03 Medal Icons

```text
[GSB] A UI icon sheet of medal icons on a plain white background, in two rows. Row 1: Time medal in bronze, silver and gold, each a round brass medal with a small hourglass. Row 2: Actions medal (a small arrow-footprint emblem), Memory medal (a tiny shard emblem), Clean medal (a small shield emblem), Purist medal (an empty-hand emblem), Master medal (five tiny weapon emblems in a ring). Consistent size, glossy hand-painted, no text.
Negative: [GN]
```

## L04 Room Card (UI frame)

```text
[GSB] A UI frame concept for a room card in the level map, 3:2: a rounded parchment card framed in brass with a small thumbnail window at the top, an area for the room name (leave blank), a row of four small slots for medals, a small gold tab for the personal-best ghost, corner crystal accents glowing pale cyan. Premium hand-painted, no text.
Negative: [GN]
```

---

# GROUP 5: Final Quality Checklist

- [ ] Every mechanism has a five-state sheet that reads clearly at thumbnail size.
- [ ] No state relies on colour alone (shape, glyph or animation also changes).
- [ ] Mechanism colours are cooler and crisper than scenery; scenery stays low contrast.
- [ ] Tilesets are seamless on a 64 px grid and tested in a room mockup.
- [ ] Hazards, enemy echoes and Mira's cyan shadow are never confused.
- [ ] Backgrounds keep the playable foreground clear.
- [ ] All assets are exported on transparent backgrounds and named `MAP_<ID>_<state>_<frame>`.

**Next step (separate file):** the room-by-room level design: layout grids, mechanism placement, solution routes and par times for each chapter.

