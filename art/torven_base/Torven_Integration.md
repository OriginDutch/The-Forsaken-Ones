# Torven – character base / integration handoff

The new body is an original, textured, articulated base for modular armor. It is not a class-specific skin and does not include his final arena outfit. Keep the existing playable hero as fallback until the new path works.

## Source and runtime assets
- **Torven_Rigged.blend**: editable master, with packed textures, armature, actions and approximate equipment masking vertex groups.
- **Torven_Rigged.glb**: standard glTF 2.0 runtime asset; one textured skinned body, 23 joints, up to 4 normalized influences per vertex, embedded 2048×2048 albedo and tangent-space normal map.
- Seven retargeted clips: Torven_idle, Torven_run, Torven_cast, Torven_throw, Torven_dash, Torven_hurt, Torven_death. 182 source frames total at 30 fps. Use current gameplay animation state, timing and events rather than tying gameplay to clip duration.
- Rest pose is A-pose, approximately 1.8 m tall. Blender uses Z-up; standard glTF uses Y-up. Do not apply a second coordinate conversion. Confirm scale, facing, and ground contact against the existing hero in engine.

## Integration strategy for Claude

The current renderer in the reviewed local project snapshot (src/engine.js) uses a 20-byte packed vertex format, a single bone index per vertex, palette materials and a 23-bone pose texture. A GLB file is NOT a drop-in replacement for hero_core.json. Do not overwrite that file or collapse the new body's weights to a single bone.

1. Add an isolated textured, weighted player rendering path (or an offline conversion to a new packed format with four joints, four normalized weights, UVs and tangent). Reuse game animation state, not the old body's bind pose. Use new glTF local transforms and inverse bind matrices to compute skin matrices. Convert asset axes into the game's coordinate space exactly once.
2. Use linear blend skinning for positions/normals/tangents with up to four influences. Include the same deformation in every relevant pass, including shadows. Sample base color in sRGB and normal maps in linear space. Preserve the existing world lighting and disabled/enabled player lighting behavior. Do not add a bright material/emission workaround.
3. Keep the current hero and equipment rendering path as a fallback. Make Torven opt-in initially. Render one hero without changing NPC/monster/environment batching.
4. Bind weapon meshes to Wrist.R and Wrist.L using the NEW joint transforms, after establishing the local grip offsets. Mesh has open/relaxed hands and no dedicated finger bones. Fit the grip poses and weapon offsets visually.
5. The old armor meshes are made for the old body proportions. Do not assume they will fit. Generate each new armor item independently and fit it to this A-pose, use the same armature and transfer/adjust weights. The Blender master contains MASK_Head, MASK_Hair, MASK_Chest, MASK_Arms, MASK_Hands, MASK_Legs and MASK_Feet authoring selections. They are approximate, can overlap, and are not runtime mask data. Refine masks per garment; export mask/index groups or separate render primitives as needed. Hide only covered body regions while equipment is equipped. Hair/beard are part of body mesh and should not be assumed to be separate objects.
6. Verify all seven clips in the actual game with different camera angles, terrain, and equipment; test walking/idle transitions, dash, casting/throw timing, shadows, death, and weapon attachment. Compare against original behavior and measure actual frame time. Do not remove the fallback until those checks pass.

## Remaining asset limitations
- The source mesh originated from generated geometry and has a few residual topology defects away from the closed neck join. No manual quad retopology was performed. It has been reduced for runtime, not rebuilt to flawless production topology.
- All source frames were evaluated in Blender. Strong motion may still reveal localized joint stretching; check dash/throw and extreme poses especially. No finger/facial animation or final armor is supplied.
- This is a standard rigged game asset, NOT a claim that the existing proprietary packed renderer already loads it. No repository files were changed by this asset pass.
