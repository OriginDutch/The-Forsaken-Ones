# ChatGPT prompt pack, part 2: the missing basics

Send these in the same ChatGPT chat as the first set, so the style carries over. One message per asset. Same rules as before: transparent PNG unless stated, no text anywhere, flat front view.

If ChatGPT has lost the thread, paste this line first: "Same style brief as before: The Forsaken Ones, blackened iron, aged bronze, bone, dark leather, ghost-teal accent #86f2d6, gold #e8c36a, one light from the top-left, painted, no text, transparent PNG."

---

## A. Window surfaces

### 15. Window background: `ui_panel_bg.png`
```
Asset 15: the background fill that sits INSIDE every window frame. Square 1024×1024, NOT transparent, fill edge to edge. Very dark worn leather over stone (#16110f to #120e0c), extremely subtle texture: faint grain, a few soft scuffs, nothing that draws the eye. It must tile seamlessly in both directions (no visible seams when repeated), no vignette, no darker edges, no ornaments. Text in bone colour (#e9ddc8) has to stay easy to read on top of it.
```

### 16. Tooltip background: `ui_tooltip_bg.png`
```
Asset 16: background for item tooltips. Portrait 1024×1536, transparent background. A near-black panel (#0d0a09, slightly see-through feel but fully opaque paint) with a thin, crisp aged-bronze border line and four tiny rivets in the corners. Plain everywhere else so text fits. Same width of border all round.
```

### 17. Divider: `ui_divider.png`
```
Asset 17: a horizontal divider line used between sections in a window. Wide 1536×1024, transparent background, the divider about 1300 px long and 40 px tall, centred. A thin bronze line that fades out at both ends, with one small ornament in the exact centre (a tiny skull or a bronze diamond with a rivet). Everything except the centre ornament is a plain line.
```

### 18. Settings controls: `ui_controls.png`
```
Asset 18: settings controls in one image, 1536×1024, transparent background, evenly spaced with clear gaps:
- Row 1: a CHECKBOX unchecked (small dark iron square with bronze rim) and the same CHECKBOX checked (a ghost-teal bone tick inside).
- Row 2: a SLIDER track (long thin dark groove with bronze ends) and, separately, its HANDLE (a small bronze knob with a rivet).
- Row 3: a TOGGLE switch off (handle left, dark) and on (handle right, ghost-teal glow in the track).
Same materials as the buttons. No text.
```

## B. In-game HUD (to match the new windows)

### 19. Life and mana globes: `ui_globes.png`
```
Asset 19: the life and mana globe FRAMES for the HUD, side by side, 1536×1024, transparent background, each about 600×600 px. Each is an ornate round frame of blackened iron and aged bronze, heavier at the bottom like a cradle (bone claws or a small skull at the base), with a fully transparent round hole in the middle where the liquid is drawn in the game. Left one has small red-bronze accents (life), right one small blue accents (mana). Do NOT paint any liquid inside: the middle stays transparent.
```

### 20. Skill button ring: `ui_skill_ring.png`
```
Asset 20: the ring that frames a round skill button on the HUD. Square 1024×1024, transparent background, ring about 820 px wide. Aged bronze ring on blackened iron, four small rivets at 12, 3, 6 and 9 o'clock, a thin ghost-teal inner line. Middle fully transparent (the skill icon shows through). Must still read at 64 px.
```

### 21. Boss health bar: `ui_boss_bar.png`
```
Asset 21: the frame of the boss health bar shown at the top of the screen. Wide 1536×1024, transparent background, the bar about 1400×120 px, centred. Long blackened iron bar with bronze rim, a larger ornament at the centre top (a horned skull) where the boss name plate sits above, and small spiked end caps left and right. The inside of the bar is a fully transparent channel (the red health is drawn in the game). No text.
```

### 22. Minimap frame: `ui_minimap_frame.png`
```
Asset 22: frame for the minimap in the top-right corner. Square 1024×1024, transparent background. A square frame with slightly rounded corners, blackened iron and bronze, thicker than the window frame, with a small compass-like ornament on the top edge (no letters, no N/E/S/W). Inside fully transparent.
```

## C. Title, cover and screens

### 23. Sigil: `ui_sigil.png`
```
Asset 23: the game's emblem (a sigil, not a logo with text). Square 1024×1024, transparent background, about 800 px wide. A circular bronze-and-iron seal: a hooded skull crowned by a broken halo, with a crescent moon behind and a faint ghost-teal glow in the eye sockets, ringed by a band of small bone spikes. Bold, simple, must read at 32 px (it becomes the app icon and favicon) and also look good large. No letters or runes.
```

### 24. Cover art, wide: `cover_wide.png`
```
Asset 24: the key art / title screen for PC. Landscape 1536×1024, NOT transparent, painted scene. A lone hooded necromancer in a red robe seen from behind and slightly above, standing on a broken stone causeway at night, raising a hand with a ghost-teal flame; ahead lies a ruined cursed island under a huge pale moon, crumbling gothic arches, skeletal shapes rising from shallow black water, fog. Very dark overall, cold moonlight plus the teal glow as the only strong light. Leave the upper-middle third calm and dark (empty sky) so the game title can be placed there. Same painted style as our icons and portraits. No text, no logo.
```

### 25. Cover art, phone: `cover_tall.png`
```
Asset 25: the same scene as asset 24 recomposed for a phone in portrait, 1024×1536, NOT transparent. The necromancer in the lower third, the cursed island and moon in the middle, a calm dark band of sky in the top quarter for the title, and calm dark ground at the very bottom for a "Play" button. No text.
```

### 26. Death screen: `screen_death.png`
```
Asset 26: the background shown when the player dies. Landscape 1536×1024, NOT transparent. A dark, mostly empty image: cracked stone ground seen from above, a dropped red hood and a broken wand lying in a pool of cold light, scattered bones, heavy black vignette at all edges. Quiet and grim, low detail, the centre calm so large text can sit on it. No text.
```

### 27. Loading screen: `screen_loading.png`
```
Asset 27: a loading screen background. Landscape 1536×1024, NOT transparent. The map device from the portraits image (a ring of standing stones with a swirling ghost-teal portal) in a dark hideout courtyard at night, seen at an angle, with the portal as the only real light source. Calm lower third for a loading bar and a tip line. No text.
```

---

## What I make in code instead (no image needed)

- **The game title "The Forsaken Ones"** as real type (in the Cinzel font, bronze, engraved look) placed over the cover art and the sigil. Image models mangle letters, and real type stays sharp at every size.
- **Loading bar, health/mana liquid, cooldown sweeps, glow and hover states:** drawn live in the game.
- **Darkening, brightening and tinting** any image above where it needs to sit better.
