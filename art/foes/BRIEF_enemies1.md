# Enemy batch 1 — shared brief (concept art: Blender model + renders)

Game: "Untitled exile game", 3D dark-fantasy ARPG, seen from above ~50°, PoE-like grim style (but original designs, never copies).

Read first, fully:
- /home/claude/v3/SPEC.md (model rules: only kit.py materials, original designs, silhouettes, small renders, ONE Blender process at a time on 2 shared cores)
- /home/claude/v3/kit.py and /home/claude/v3/art/foes/common.py (finish(), hero_shot, game_shot, export)
- /home/claude/v3/art/foes/foes.py: study the bellringer, gravedigger, coffinguard and wispmother blocks — these are NORMAL enemies and are your quality/size bar. Look at their renders (art/foes/<key>_hero.png and _game.png) with the Read tool.

Rules:
- Do NOT edit any existing file. Write only your own file (named in your task) in /home/claude/v3/art/foes/, same structure as foes.py: KEY=sys.argv[1]; exec kit.py and common.py; one `if KEY==...` block per enemy; ends with finish(KEY,H,R_,glows=...).
- Run from /home/claude/v3/art/foes with: `flock /tmp/blender.lock python3 <yourfile>.py <key>`. Other agents share the machine: always use flock, never run Blender without it, never two at once. Keep renders at the kit defaults.
- These are normal enemies, not bosses: about human size (a person is 1.8 tall) unless stated, and about 6k–12k triangles in the export (bellringer ~10k). Plain enemies may be at the low end.
- This batch deliberately is NOT undead (except where stated): humans, beasts, demons, crystal creatures. Make them read clearly as their family from above.
- Process per enemy: build, render, LOOK at both pngs with Read, improve; at least two improvement rounds. Log runs to your own log file (named in your task).
- Report at the end, short: per enemy the output files, triangle count, one line on the design, anything you couldn't get right.
