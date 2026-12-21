# The Forsaken Ones

A small Path of Exile-style mapping ARPG in 3D, played as a necromancer, for phone and PC. Pick a zone at the map device, clear three zones and a boss, bank your loot in the hideout, push higher tiers.

The whole game ships as one self-contained HTML file (WebGL2, no server needed). Open `dist/index.html` in a browser to play.

## Layout

| Folder | What's in it |
| --- | --- |
| `src/` | Game source: `game2d.html` (game logic and UI), `engine.js` (WebGL2 renderer), `land.js` (zones, hideout, collision, steering), `beach3d.js` (terrain, water, weather), `beachprops.js` (props), `audio3.js` (sound) |
| `tools/` | `build.py` merges everything into `dist/index.html`; `beachpatch.py`, `sndpatch.py` and `iconpatch.py` are the patch layers it applies |
| `assets/` | Built 3D models (`models/*.json`), floor textures, sound effects (`sounds/*.ogg`) |
| `art/` | Blender scripts that make the models (`kit.py` is the shared material and export kit), painted skill and item icons, concept scripts for enemies and bosses |
| `tests/` | Browser tests (Playwright): `s6.js` is the regression run |
| `dist/` | The built game: `index.html` |

## Build

```bash
python3 tools/build.py        # writes dist/index.html and checks the script parses
```

Needs Python 3 with Pillow (for the icons) and Node (for the syntax check).

## Test

```bash
npm i playwright && npx playwright install chromium
node tests/s6.js              # regression run, should end with "errors 0"
```

## Saves

The game saves in the browser (`localStorage`). When it runs as a claude.ai artifact it also syncs the save to the player's Claude account; on a normal website that part switches itself off.

## Notes

- The Blender scripts under `art/` were written in the original workspace and still point at absolute paths there (`/home/claude/...`). They need their paths adjusted before running elsewhere. They need Blender 5.x's `bpy` module.
- Design doc and content proposals live on claude.ai (links in `docs/LINKS.md`).
