# Lighting experiment 01

Independent experiment based on art/torven-cloth-v2. No gameplay, skill, model, animation or material-palette changes.

## Compare

Rebuild from the complete repository with `python3 tools/build.py`. The built HTML is intentionally not committed by this change.

- `dist/index.html?lighting=classic`: committed lighting coefficients and sky profiles (baseline).
- `dist/index.html?lighting=v2` or no query: experimental lighting.
- Test both with identical zone seed, weather/time, camera, equipment and motion. Compare crypt, island day/night, rain, lava and deep caves. Test the original hero as well as Torven V2.

The experimental profile reduces the white rim on cloth, preserves material colour, lowers broad specular highlights, reduces hero and idle spell point-light intensity, adds controlled diffuse bounce and reduces daylight intensity/exposure. The same four-sample shadow filter is used with a wider footprint. Ambient, direct and fog profiles remain biome-aware. No additional lamps or shadow taps are introduced.

## Verification

A local fixture using the repository source, V2 hero data, and selected real environment assets successfully passed the normal build's source-patch assertions and the generated JS syntax check. The fixture uses placeholder UI art and does not include the full sound/asset bank. All ten generated GLSL program pairs compiled and linked on Mesa OpenGL ES 3.2 at both nine and sixteen light slots (20 total). A full browser playtest and visual review remain outstanding: the Chromium executable was unavailable in the test environment.

This is a proposal, not an approved replacement. A/B test in the actual game before merging. Local custom lighting changes from other work are not included in this branch.
