# The Forsaken Ones

A small Path of Exile-style mapping ARPG in 3D for phone and PC (necromancer skills first; more archetypes later). Pick a zone at the map device, clear three zones and a boss, bank your loot in the hideout, push higher tiers.

The whole game ships as one self-contained HTML file (WebGL2, no server needed). Open `dist/index.html` in a browser to play.

## Layout

| Folder | What's in it |
| --- | --- |
| `src/` | Game source: `game2d.html` (game logic and UI), `engine.js` (WebGL2 renderer), `land.js` (zones, hideout, collision, steering), `beach3d.js` (terrain, water, weather), `beachprops.js` (props), `audio3.js` (sound) |
| `tools/` | `build.py` merges everything into `dist/index.html` and applies the patch layers in order: `beachpatch.py` (terrain), `sndpatch.py` (sound), `iconpatch.py` (painted icons), `uipatch.py` (menus as windows over the world), `uiart.py` (UI art, cut by `uicut.py`), `systems.py` (targeting, boss camera, taunt), `inventory.py` (backpack, stash, trader, gem cutter), `skills.py` (new skills), `polish.py` (controller and phone), `skinned.py` (weighted, textured models and opt-in hero bodies). `preview.py` makes the test copy; `check.sh` builds and runs every test |
| `assets/` | Built 3D models (`models/*.json`), floor textures, sound effects (`sounds/*.ogg`) |
| `art/` | Blender scripts that make the models (`kit.py` is the shared material and export kit), painted skill and item icons, concept scripts for enemies and bosses |
| `tests/` | Browser tests (Playwright): `s6.js` regression, `s7` windows, `s8` systems, `s9` inventory, `s10`/`s11` skills, `s12` controller; `shots_ui.js` screenshots every screen, `audit_phone.js` checks text and button sizes on phones |
| `dist/` | The built game: `index.html` |

## Build

```bash
python3 tools/build.py        # writes dist/index.html and checks the script parses
```

Needs Python 3 with Pillow (for the icons) and Node (for the syntax check).

## Test

```bash
npm i playwright && npx playwright install chromium
tools/check.sh                # build, make the test copy, run every test (about 25 minutes)
tools/check.sh quick          # the same without the slow regression run
```

How the patch layers work: each one replaces exact pieces of the merged source, and the build stops if a piece isn't found exactly once. So a change in `src/` that breaks a patch shows up at build time, not in the game.

## Hero bodies (weighted, textured)

Besides the classic hero (one joint per point, palette colours, slot pieces), the engine can draw a hero body with up to four joint influences per point, an albedo and a normal map (`tools/skinned.py`). It is **opt-in**; the classic hero is the default and the fallback.

- Turn it on with `?hero=torven_body` in the address, `localStorage.setItem('fo.hero','torven_body')`, or `heroBody('torven_body')` in the console; `heroBody(null)` goes back to the classic hero.
- Make one from a rigged `.glb` with `tools/blender/glb2skinned.py in.glb assets/models/<name>.json assets/models/hero_core.json` (Blender's `bpy` module). The `.glb` needs the hero's 23 joint names and one action per clip (`Torven_idle`, `Torven_run`, ...); the clips are baked into the hero's animation rows, so the existing pose code (state, timing, blending, cast/throw overlay) plays them unchanged.
- Torven's base body and its notes are in `art/torven_base/`. Weapon and lantern still show on a body; armour pieces don't (they are made for the classic body).

## Saves

The game saves in the browser (`localStorage`). When it runs as a claude.ai artifact it also syncs the save to the player's Claude account; on a normal website that part switches itself off.

## Notes

- The Blender scripts under `art/` were written in the original workspace and still point at absolute paths there (`/home/claude/...`). They need their paths adjusted before running elsewhere. They need Blender 5.x's `bpy` module.
- Design doc and content proposals live on claude.ai (links in `docs/LINKS.md`).
- `docs/NIGHTLOG.md` is the log of the overnight work session of 22 Dec 2026; `docs/night/` has its screenshots.
- The source PNGs in `art/ui` are large (about 57 MB). If the repo gets heavy, move them to Git LFS.
