# Torven — experimental character model and cloth fix v2

Marcel requested a separate prototype to test in the actual game. This branch is an isolated art test, not a change to main or a final art/story decision.

## Integration

The complete Torven prototype is already installed on this branch under `assets/models/`. The twelve modified files are the six existing mesh slots (both full and low detail): hero_core, robe_head, robe_chest, robe_gloves, robe_boots, robe_belt. No source, gameplay, renderer, equipment or story code was changed. Existing weapon/offhand and alternative armour files are untouched.

Switch to this branch or start a disposable test copy of Claude's current development branch, then bring in only these twelve model files. Do not merge this whole branch blindly into active development. In particular, if the renderer or hero asset interface has changed, verify compatibility before using the files. If the previous ChatGPT V1 prototype is already installed, only the two robe_chest files differ from it. Against the original main model, all twelve files differ.

Build and test through the current workflow (see AGENTS.md). Test at the ordinary gameplay camera, in actual environments, using idle/run/cast/throw/dash/hurt/death; verify basic attack, dash, weapon/offhand sockets, equipped/unequipped state, alternative gear and LODs. Capture the model in motion and report problems before changing further art or design. Do not commit generated dist changes or merge to main without Marcel's approval.

## Technical details

The asset format remains the existing 20-byte packed vertex stream, 23 joints, 7 clips, 182 stored animation frames. The original prototype v1 animation is byte-identical to this v2 one. The coat is a connected, split mesh with pelvis-bound waist vertices and thigh-bound lower vertices. The red edging shares the deformation. The front hem is longer than v1, the rear tapers upward. No cloth simulation or new runtime joints are required.

The new coat passes the knee/shin/foot triangle-intersection check across all 182 stored frames at each detail level. V1 had 168/182 affected frames. At 713 quarter-frame linear interpolation samples per detail level, 3 full-detail and 4 low-detail dash samples still intersect. All other clips are clear in that test. This is not a guarantee of zero clipping: tests exclude upper thighs, panel self-intersection, gear, arbitrary transitions and actual renderer interpolation. Coat flares more and follows thigh movements more stiffly. The running comparison is in `preview.png`.

The editable animated Blender model was delivered in the separate Torven_ClothFix_v2.zip; it can also be regenerated using `build_review_rig.py`. The branch contains the game JSON files and source/check scripts, rather than duplicating the large .blend binary.

## Reproduction and tests

The frozen preceding prototype is in `baseline/models/` (Git shares identical asset blobs). Run from the repository root:

```bash
blender -b --python-expr "import sys; sys.path.insert(0,'art/torven_v2'); import export_v2; export_v2.main()"
blender -b --python-expr "import sys; sys.path.insert(0,'art/torven_v2'); import interpolation_test; interpolation_test.main()"
python art/torven_v2/validate.py
```

See collision_report.json and rig_validation.txt for the prior verified results. Game-runtime testing remains outstanding. The exported review rig uses an actual armature for inspection; the game itself continues using its original packed joint representation.
