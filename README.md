# Echoes of the Void

A 2D precision puzzle-platformer for high-skill players and speedrunners, built with Godot 4.x. From Chapter IV the game adds deterministic combat; the echo (Mira's shadow) is always a puzzle-only ability.

**Status:** project structure only. No game code yet. Development follows `docs/source/projectbuild_v2.md`.

## Getting started
1. Add the canonical story document to `docs/source/` (see `docs/source/README_SOURCE_DOCS.md`).
2. Open the folder in Godot 4.x.
3. Begin Milestone 0 from `docs/ROADMAP.md`.

## Project structure

```text
EchoesOfTheVoid/
├── .github
│   └── workflows
│       └── godot-ci.yml
├── addons
├── assets
│   ├── audio
│   │   ├── ambience
│   │   ├── music
│   │   └── sfx
│   ├── bosses
│   │   ├── chorus
│   │   ├── lumen
│   │   ├── redactor_aven
│   │   ├── thornwheel
│   │   ├── understudy
│   │   ├── vigil
│   │   └── warden
│   ├── characters
│   │   ├── brannoch
│   │   ├── kesh
│   │   ├── lyra
│   │   ├── mira
│   │   ├── neru
│   │   ├── nox
│   │   ├── oren
│   │   ├── tavi
│   │   ├── wren
│   │   └── ysolde
│   ├── effects
│   ├── enemies
│   │   ├── hollow_echo
│   │   ├── lenser
│   │   ├── shade
│   │   ├── static_bearer
│   │   └── weight
│   ├── environments
│   │   ├── archives
│   │   ├── drift_dock
│   │   ├── engine_core
│   │   ├── gravity_gardens
│   │   ├── lantern_reach
│   │   ├── mirrored_halls
│   │   ├── observatory
│   │   ├── understory
│   │   └── void
│   ├── fonts
│   ├── materials
│   ├── objects
│   ├── ui
│   ├── weapons
│   │   ├── hourglass_gauntlets
│   │   ├── lantern_knife
│   │   ├── meridian_sword
│   │   ├── plumb_spear
│   │   └── prism_chakram
│   └── ASSET_LOG.md
├── docs
│   ├── source
│   │   ├── echoes_of_the_void.md
│   │   ├── echoes_of_the_void_character_prompts.md
│   │   ├── echoes_of_the_void_map_elements_prompts.md
│   │   ├── projectbuild_v2.md
│   │   └── README_SOURCE_DOCS.md
│   ├── ARCHITECTURE.md
│   ├── ART_GUIDELINES.md
│   ├── AUDIO_GUIDELINES.md
│   ├── COMBAT_SYSTEMS.md
│   ├── DESIGN_CONFLICTS.md
│   ├── GAMEPLAY_SYSTEMS.md
│   ├── LEVEL_DESIGN.md
│   ├── ROADMAP.md
│   └── TESTING.md
├── resources
│   ├── bosses
│   ├── collectibles
│   ├── combos
│   ├── dialogues
│   ├── enemies
│   ├── levels
│   ├── medals
│   ├── missions
│   ├── settings
│   └── weapons
├── scenes
│   ├── bosses
│   ├── cinematics
│   ├── echo
│   ├── enemies
│   ├── environments
│   ├── hazards
│   ├── interactables
│   ├── levels
│   │   ├── chapter_01
│   │   ├── chapter_02
│   │   ├── chapter_03
│   │   ├── chapter_04
│   │   ├── chapter_05
│   │   ├── chapter_06
│   │   ├── chapter_07
│   │   └── hub
│   ├── main
│   ├── platforms
│   ├── player
│   │   └── components
│   ├── puzzles
│   ├── ui
│   │   ├── dialogue
│   │   ├── hud
│   │   ├── level_map
│   │   ├── menus
│   │   ├── pause
│   │   └── results
│   └── weapons
├── scripts
│   ├── audio
│   ├── autoload
│   │   ├── AudioManager.gd
│   │   ├── EventManager.gd
│   │   ├── GameManager.gd
│   │   ├── RunManager.gd
│   │   ├── SaveManager.gd
│   │   └── SceneManager.gd
│   ├── bosses
│   ├── cinematics
│   ├── combat
│   ├── dialogue
│   ├── echo
│   ├── enemies
│   ├── missions
│   ├── movement
│   ├── physics
│   ├── player
│   ├── puzzles
│   ├── ui
│   ├── utilities
│   └── weapons
├── tests
│   ├── gameplay
│   ├── integration
│   └── unit
├── tools
│   └── development
├── .editorconfig
├── .gitattributes
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── project.godot
```
