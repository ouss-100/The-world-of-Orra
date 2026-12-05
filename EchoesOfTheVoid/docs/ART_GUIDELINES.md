# Art Guidelines

Atmospheric 2D fantasy science fiction with luminous ruins. Hand-painted look, readable at speed.

## 1. Palette

| Name | Hex | Use |
| --- | --- | --- |
| Deep indigo | #1B1646 | Backgrounds, shadow masses |
| Midnight blue | #0F1F4D | Deep backgrounds, UI panels |
| Pale cyan | #8FE9FF | Mira's echo, active mechanisms |
| Violet | #7A5CFF | Mechanism accents, magic |
| Cream | #F2E8D5 | Friendly characters, UI text |
| Muted blue | #3B5C8F | Stone, mid-ground |
| Leather brown | #6B4A32 | Leather, wood, Mira's gear |
| Muted gold | #D9B35B | Timed states, rewards, warm accents |
| Enemy violet | #B45CFF | Enemy echoes (start of gradient) |
| Enemy amber | #FFB454 | Enemy echoes (end of gradient) |
| Ghost white-blue | #DDE9FF (proposal) | Personal-best ghost outline |

## 2. Colour language (never break)

| Subject | Colour rule |
| --- | --- |
| Mira's echo | Pale cyan only |
| Enemy echoes, Shades, the Understudy | Violet-amber outline, **never cyan** |
| Personal-best ghost | Faint white-blue outline, never cyan |
| Puzzle mechanisms | Crisp cyan and violet glows using the standard state key |
| Friendly characters | Warm cream, gold, leather tones |
| Hazards | Red-violet flicker when blocked or dangerous |
| Scenery | Low contrast, lower saturation than mechanisms |

## 3. Mira's costume states

| State | Chapters | Look |
| --- | --- | --- |
| A: Traveler | I to III | Cartographer's travel outfit, wrist Loom |
| B: Revived | IV to VII | Singed cloak, repaired wrist device |
| C: Sword-bearer | VII | State B plus the Meridian Sword rig |

The echo always uses Mira's **current** costume state.

## 4. Scale and technical specs

| Item | Spec |
| --- | --- |
| Tile | 64 x 64 px |
| Mira frame | 256 x 256 px |
| Bosses | Larger frames; size per boss in the character prompt book |
| Animation rate | 12 fps |
| Physics rate | 60 ticks per second |
| Texture filter | Linear for painted art |
| Mipmaps | Off for 2D |
| Compression | Lossless for sprites; compressed for large backgrounds |
| Format | PNG with transparency for sprites |

## 5. Source of the art

Final art is generated from two prompt books and cleaned by hand:

| Book | Covers |
| --- | --- |
| `docs/source/echoes_of_the_void_character_prompts.md` | Mira and her echo, weapons, side characters, monsters, bosses |
| `docs/source/echoes_of_the_void_map_elements_prompts.md` | Mechanisms (M01 to M15), hazards and collectibles (M16 to M20), world kits (W1 to W8), level-map UI (L01 to L04) |

## 6. AI art workflow

1. **Global Style Block (GSB)** and **Global Negative (GN)** are pasted at the start of every prompt from the books.
2. Generate the **approved reference** image for a character or kit first. Approve it before any animation frames.
3. Generate keyframes (one pose per prompt) against the approved reference.
4. Clean keyframes in Aseprite or Spine: remove artefacts, fix silhouettes, unify palette.
5. Build animation strips at 12 fps.
6. Import with the 2D settings in section 4.
7. Record the asset in `assets/ASSET_LOG.md` (section 9).
8. Replace the placeholder only after the asset passes the checklist in section 8.

### Rules for AI-generated art

- **Verify that the tool's terms allow commercial use** before any asset ships.
- Never generate or use existing copyrighted characters, mascots, logos or game art.
- Never mix incompatible styles; one painter's hand across the game.
- Never download copyrighted game assets or unlicensed sprites.
- Keep the original generated image and the cleaned file; large sources go under Git LFS.

## 7. Placeholders

Until an asset is approved, use clean, clearly marked placeholders.

| Rule | Detail |
| --- | --- |
| Look | Flat shape in the correct colour family, a visible "PLACEHOLDER" mark |
| Size | Same dimensions as the final asset |
| Naming | Same file name as the final asset so replacement needs no scene edits |
| Honesty | Never present placeholders as final art in screenshots or builds |

## 8. Approval checklist for an asset

- [ ] Matches the approved reference.
- [ ] Silhouette readable at gameplay size.
- [ ] Palette obeys the colour language.
- [ ] Scale correct (64 px grid, 256 px Mira frame).
- [ ] Frame count and timing match the animation table.
- [ ] Transparent background clean (no halo).
- [ ] No effects hiding hazards or platforms.
- [ ] State cues are not colour-only (shape or glyph also changes).
- [ ] Commercial-use terms verified and logged.
- [ ] Logged in `assets/ASSET_LOG.md`.

## 9. Asset log (`assets/ASSET_LOG.md`) columns

| Column | Meaning |
| --- | --- |
| Asset ID | e.g. `G1_MIRA_idle` or `MAP_M01_active` |
| File | Path under `assets/` |
| Tool and version | AI tool used |
| Prompt | Prompt text or the book section reference |
| Date | Generation date |
| Approved reference | Which reference it was matched to |
| Cleaned by | Person and tool |
| Terms and licence | Link to the commercial-use terms |
| Status | Placeholder, In review, Approved, Shipped |

## 10. File naming

| Kind | Pattern | Example |
| --- | --- | --- |
| Character or enemy frames | `G<group>_<CHARACTER>_<state>_<frame>.png` | `G1_MIRA_run_03.png` |
| Map elements | `MAP_<ID>_<state>_<frame>.png` | `MAP_M01_active_02.png` |
| Backgrounds | `BG_<world>_<layer>.png` | `BG_gardens_far.png` |
| UI | `UI_<screen>_<element>_<state>.png` | `UI_map_node_locked.png` |
| VFX | `FX_<name>_<frame>.png` | `FX_echo_trail_01.png` |
| Source files | Same name with `.aseprite` or `.psd` | `G1_MIRA_run.aseprite` |

Lowercase state names, two-digit frame numbers.

## 11. Animation standards

| Standard | Rule |
| --- | --- |
| Rate | 12 fps |
| Loops | Idle and run loop seamlessly |
| Anticipation | Attacks show readable anticipation matching startup frames |
| Active frames | The frame with the hitbox is visually the strongest pose |
| Recovery | Visible follow-through; recovery length matches data |
| Telegraphs | Enemy attack telegraphs match `EnemyData` telegraph frames |
| Consistency | The echo uses the same animation set with the echo shader |

## 12. Shaders and effects

| Effect | Notes |
| --- | --- |
| Echo shader | Translucent (55%), cyan outline, trailing particles |
| Enemy echo shader | Violet-amber outline gradient |
| Ghost shader | Faint white-blue outline, low opacity |
| Glow | Mechanisms only; keep subtle |
| Screen shake | Respects the accessibility toggle |
| Flashing | Respects the reduced-flashing setting |

## 13. Accessibility in art

- Every puzzle state has a shape or glyph cue as well as colour.
- A colour-blind-safe glyph mode adds an icon over each mechanism state.
- Reduced flashing mode replaces strobes with slow fades.
- Text contrast against panels meets a ratio of at least 4.5:1.

## 14. World kits

World kits W1 to W8 are tile sets and background layers per place (Lantern Reach, Drift Dock, Observatory, Gravity Gardens, Mirrored Halls, Suspended Archives, Understory, Engine Core). Each kit includes: tile set, three parallax layers, props, light sources, a mechanism skin variation and an ambient particle set. Follow the map-element prompt book for each kit.
