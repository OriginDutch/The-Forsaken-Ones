# ChatGPT prompt pack: UI art for "The Forsaken Ones"

How to use this:
1. Start a new ChatGPT chat. Attach the two reference images (`ref_skill_icons.png` and `ref_hideout.jpg`), then paste **Part 1** as your first message.
2. Then send the assets in **Part 2** one message at a time (one image per message gives the best results). Wait for each, re-roll if it's off, then send the next.
3. Download every image as PNG and name it as given (`ui_frame.png` etc.), then upload them in our chat. I cut, size and build them in.

---

## Part 1: the style brief (paste once, first message)

```
You are the UI artist for "The Forsaken Ones", a dark-fantasy action RPG in 3D, seen from above, played as a necromancer on phone and PC. Think grim, worn, gothic, hand-made. It is inspired by Path of Exile's mood, but every design must be original: do not copy Path of Exile, Diablo or any other game's UI, logos, icons or ornaments.

I've attached two references:
1. ref_skill_icons.png: our painted skill icons. Match their painting style, lighting and level of detail. This is the house style.
2. ref_hideout.jpg: the game itself (the player's hideout). The UI sits on top of this, so it must feel like it belongs in this world.

ART DIRECTION
- Materials: blackened iron, aged bronze, old bone, worn dark leather, cracked dark stone. Small rivets, nicks, scratches, soot. Nothing shiny-new, nothing plastic.
- Ornament: restrained. Small, sharp details concentrated at corners and centres (a small skull, bone, a thorn, a rivet cluster). Most of every edge stays plain and quiet. "In between": clean and readable first, ornate second.
- Light: one soft light from the top-left, the same on every asset. Subtle, no lens flares, no heavy glow except where stated.
- Colours (use these exactly as the base palette):
  - background near-black brown #0d0a09, panel dark #16110f, panel edge #3b2d22
  - bronze trim #6b5232, bronze highlight #a8834f
  - bone/parchment text tone #e9ddc8, muted text #9c8b74
  - accent "ghost teal" #86f2d6 (action, selection, magic light)
  - gold/currency #e8c36a
  - rarity: magic blue #7d9bff, rare yellow #f2d06b, unique orange #d9772f
- Painting style: painted, slightly textured, crisp silhouette, readable when small (most pieces are shown 32–96 px tall on a phone).

TECHNICAL RULES FOR EVERY IMAGE
- Transparent background (PNG with alpha) unless I say otherwise. No backdrop, no scenery, no drop-shadow onto a background.
- NO text, letters, numbers or runes that look like letters anywhere. I add all text in the game.
- Straight-on, flat front view, like a UI element in a game, not a 3D object in perspective.
- Centred, with an even margin of about 6% of empty space around the object.
- Edges must be perfectly straight and horizontal/vertical where the shape is rectangular.
- Keep every asset in the exact same style as the others, as if made by one artist on one day.

Confirm you understand, then wait for my first asset.
```

---

## Part 2: the assets (one message each)

### 1. Window frame: `ui_frame.png`
```
Asset 1: the main window frame. Square image, 1024×1024, transparent background.
A rectangular frame for a game window: blackened iron with an aged bronze inner trim line. Ornament ONLY in the four corners (each corner ornament fits inside a 160×160 px square at that corner: a small bronze corner cap with a rivet cluster and a tiny bone or thorn detail). Between the corners the four edges are completely plain, straight, uniform and identical all along their length, about 28 px thick, so they can be stretched in the game. The inside of the frame is fully transparent. Top and bottom edges identical, left and right edges identical.
```

### 2. Small frame for key items: `ui_frame_key.png`
```
Asset 2: a smaller, more special frame for highlighted content (the selected zone, a selected item). Square 1024×1024, transparent background. Same construction rules as asset 1 (ornament only in corners within 140×140 px, plain straight edges about 20 px thick, transparent inside), but warmer: bronze-dominant with a faint ghost-teal (#86f2d6) inner glow line along the inside edge.
```

### 3. Title plate: `ui_title_plate.png`
```
Asset 3: a title plate that sits on top of a window, for the window's name. Wide image 1536×1024, transparent background, the plate itself about 1300×180 px centred. Dark iron bar with bronze edges; small ornamental end caps on the left and right ends only; the middle 80% is plain and flat so text can go on it. No text.
```

### 4. Buttons: `ui_btn_primary.png` and `ui_btn_secondary.png`
```
Asset 4: two buttons stacked vertically in one image, 1024×1024, transparent background, each about 900×220 px, with clear empty space between them.
Top: the PRIMARY action button. Dark stone slab with a bronze rim, and a ghost-teal (#86f2d6) glow seeping from cracks in the stone, as if a portal is behind it. Must read clearly as "the main button".
Bottom: the SECONDARY button. Same shape, plain dark iron with a muted bronze rim, no glow.
Both: ornament only on the far left and right ends; the middle 80% plain and flat for text. No text.
```

### 5. Tabs: `ui_tabs.png`
```
Asset 5: two tab shapes side by side, 1536×1024, transparent background, each about 600×200 px.
Left: ACTIVE tab: dark leather-and-iron tab with a bronze top edge and a thin ghost-teal line along its bottom.
Right: INACTIVE tab: the same shape, darker, duller, slightly recessed, no teal.
Flat front view, plain middle for text, no text.
```

### 6. Inventory cell: `ui_cell.png`
```
Asset 6: one inventory grid cell, square 512×512, NOT transparent: fill the whole image edge to edge. A slightly recessed square of very dark worn leather (#15100e) with a thin darker groove along all four edges. It must tile seamlessly: placed in a grid next to copies of itself there must be no visible seams. Very subtle texture, low contrast, nothing in the middle.
```

### 7. Equipment slot silhouettes: `ui_slot_icons.png`
```
Asset 7: nine faint silhouette icons for EMPTY equipment slots, arranged in a 3×3 grid, 1024×1024, transparent background, evenly spaced. Each is a simple, recognisable silhouette in pale bone colour (#9c8b74) at low opacity, like an embossed hint: 1 wand/weapon, 2 lantern/offhand, 3 hood/helmet, 4 robe/body armour, 5 gloves, 6 boots, 7 belt, 8 amulet, 9 ring. Same line weight and size for all nine. No frames around them.
```

### 8. Gem socket: `ui_socket.png`
```
Asset 8: a round socket that holds a support gem, square 1024×1024, transparent background, the socket about 760 px wide, centred. An aged bronze ring set into dark stone, with three small rivets and a thin worn groove; the centre is a dark empty hollow (fully opaque very dark, not transparent). Seen straight on.
```

### 9. Currency: `ui_coin.png`
```
Asset 9: the gold currency coin, square 1024×1024, transparent background, coin about 700 px wide. A worn, slightly irregular old gold coin (#e8c36a with darker gold shading) stamped with a small skull-and-crescent emblem (no letters). Clear silhouette that still reads at 16 px.
```

### 10. Close button: `ui_close.png`
```
Asset 10: a small square close button, 1024×1024, transparent background, about 600×600 px. Dark iron square plate with a bronze rim and an X made of two crossed bones. Reads clearly at 32 px.
```

### 11. Rarity header bars: `ui_rarity_bars.png`
```
Asset 11: four tooltip header bars stacked vertically, 1024×1536, transparent background, each about 900×200 px with space between. They sit at the top of an item tooltip. Same shape for all four: a dark bar with a thin ornamental rim and small end flourishes, middle plain for text. Colours top to bottom: NORMAL (grey-bone), MAGIC (deep blue, rim #7d9bff), RARE (dark amber, rim #f2d06b), UNIQUE (burnt orange-brown, rim #d9772f, slightly more ornate end flourishes). No text.
```

### 12. Region emblems: `ui_regions.png`
```
Asset 12: six round emblem badges, one per world region, arranged in a 3×2 grid, 1536×1024, transparent background. Same badge construction for all six (dark iron disc with an aged bronze rim); only the central motif and an accent tint change:
1 THE CRYPT: a cracked tombstone, accent grey-bronze
2 THE DROWNED COAST: an anchor wrapped in kelp, accent sea-teal #3aa79a
3 THE WILDS: a twisted antler crown with leaves, accent moss green #7c9b3c
4 THE DEEP: a crystal cluster, accent violet #7d6fd8
5 THE RUINS: a broken column, accent sand-bronze #c9a36a
6 THE ASH: a cracked ember-filled skull, accent ember orange #e8643c
Motifs simple and bold enough to read at 32 px. No text.
```

### 13. NPC portraits: `ui_portraits.png`
```
Asset 13: three round character portrait busts in matching round bronze frames, side by side, 1536×1024, transparent background. Painted in the house style, head and shoulders, three-quarter view, grim and characterful, original designs:
1 ODO THE TRADER: a weathered old merchant, hood, scarred face, a coin pouch strap, shrewd eyes.
2 SISTER VEY, GEM CUTTER: a gaunt middle-aged woman in a dark veil and leather apron, a loupe over one eye, glints of gems.
3 THE MAP DEVICE: not a person: a stone ring with a glowing ghost-teal portal inside, as the "portrait" for the map device window.
No text.
```

### 14. Atlas background (only if we go with an atlas map for the map device): `ui_atlas.png`
```
Asset 14: the world atlas, a dark painted map, 1536×1024, NOT transparent. Seen from straight above, like an old map on dark vellum, mostly very dark with muted colour. Six distinct regions arranged around the map with clear empty space at each for a marker: a crypt and graveyard area in the centre; a drowned coast with islands, a flooded temple and a frozen fjord along the left and top-left; wild forests and farmland at the top; a deep underground area shown as dark caverns and crystal veins at the bottom-left; ruins, a fallen city and a red canyon on the right; an ash volcano at the bottom-right. Subtle, so markers and text placed on it stay readable. No text, no labels, no compass rose letters.
```

---

## Part 3: if something comes out wrong

- **Text appears anyway:** "Remove all text and letter-like marks, keep everything else identical."
- **Style drifts:** "Match asset 1's materials, light direction and level of detail exactly; this one is too [shiny / cartoonish / detailed]."
- **Background not transparent:** "Same image, but on a fully transparent background, PNG."
- **Edges not straight or not stretchable:** "Make the edges between the corner ornaments completely plain, straight and identical along their whole length."
- **Too busy:** "Half the ornament. Keep only the corner details."
