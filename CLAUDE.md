# Working on The Forsaken Ones

Read this first. It applies to every coding agent working in this repo: Codex, Claude Code, or anything else.

## What this is

A Path of Exile-style ARPG in 3D, made by one developer, Marcel. It is working-titled **The Forsaken Ones**; the earlier name was "Untitled exile game 3D". Right now it is a single-file browser game (WebGL2), but it doesn't have to stay that way. The desktop experience comes first; **mobile is parked** until the desktop version is solid.

## Where things are

| Path | What |
| --- | --- |
| `README.md` | Layout, build, test |
| `docs/story/00_DECISIONS_AND_OPEN_QUESTIONS.md` | **The current state of the story and campaign.** It says what Marcel decided, what is still open, and what is only a proposal. Where the other story files disagree with it, this file wins. |
| `docs/story/01–03_*_chatgpt.md` | Earlier drafts written with ChatGPT: the campaign v0.1, Torven, and the Act I update. They're background; read them as proposals, not canon. |
| `docs/design/DESIGN_DOC.md` | The game design doc: systems, skills, monsters, bosses, loot, progression, decision log. It's an export of the claude.ai doc, so the claude.ai version may be newer. |
| `docs/design/PROPOSALS.md` | Gameplay proposals still waiting for Marcel's picks: Explorers, guarded chests, rarity, deterministic loot, archetypes, sounds. |
| `docs/NIGHTLOG.md`, `docs/MORNING.md` | What was built on the night of 22 December, and what was still open. |
| `docs/LINKS.md` | The claude.ai pages: design doc, test copy, experiment copy, balance sheet. |

## How Marcel works (rules, not suggestions)

- **Decide nothing on your own.** Unless Marcel explicitly says you may decide, ask him about everything open. Don't fill in gaps because you think you know.
- **Discuss before building.** Only build when he says so.
- **Running updates:** during longer work, tell him what you're working on, what's done, what you ran into, and the decisions made.
- **Reviews:** at the end of a big step, have it reviewed independently by a separate agent that gets only the material and the facts, not your opinion.
- **UI art is never stretched.** A frame or panel keeps its proportions: scale it evenly, or 9-slice it so only the middle grows.
- Reply in English unless he writes in Dutch. He's casual and direct, and prefers the conclusion first.

## Build and test

```bash
python3 tools/build.py      # src/ + patch layers -> dist/index.html (stops if a patch piece isn't found exactly once)
tools/check.sh              # build + every browser test (Playwright)
```

- Experiment build: `EXP=1 python3 tools/build.py` writes `dist/exp.html`, which adds the big zones, interactables and rigged enemies (`tools/bigzone.py`, `interact.py`, `riggedfoe.py`, models in `art/exp_models/`). It never touches `dist/index.html`.
- The patch layers replace exact strings. Change `src/` with care, and rebuild to see whether a patch broke.
- Some art scripts (`art/blender/*.py`, `art/foes/*.py`) expect a Blender/bpy setup and paths from the original cloud workspace (`/home/claude/...`). Adjust the paths before running them locally.

## Current focus

**Act I of the campaign**, built around hero 01 **Torven** ("Hadran, the Gravekeeper"). The design is being worked out with Marcel step by step: see section 5 of `docs/story/00_DECISIONS_AND_OPEN_QUESTIONS.md`. Nothing for Act I has been built yet.
