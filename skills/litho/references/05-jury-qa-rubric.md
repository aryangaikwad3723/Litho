# 05 — Hostile Jury Critique & Verification Gate

Step 5 is **not** a polite victory lap. Treat it as a hostile D&AD / TDC jury room trying to cut the poster from the shortlist.

## 1. The 25-Point Jury Rubric

Score the completed draft (Steps 2–4) silently from `0` to `5` on each axis. Minimum passing score is **`21/25`** with **no single axis below `4`**:

| Axis | 1–2 (Cut / Reject) | 3 (Shortlist-Adjacent) | 4–5 (Pencil / TDC Winner) |
| :--- | :--- | :--- | :--- |
| **1. Conceptual Friction** | Title summarizes the image or uses trailer tropes | Clever wordplay, but predictable pairing | Text + image collide in < 2s to unlock a third meaning |
| **2. Typographic Authority** | Default font pairing, weak contrast (`< 6:1`), no glyph craft | Clean hierarchy, decorative font tweak | Bespoke optical rhythm, ≥ `8:1` scale jump, focal-locked glyph surgery |
| **3. Spatial Tension** | Centered symmetry by default, uniform padding | Balanced thirds, safe margins | Charged `≥ 35%` active negative space; eye locked inside frame |
| **4. Depth & Tangent Control** | Text flatly pasted on top; letters graze subject edges | Clean separation, basic behind-head mask | Intentional FG/MG/BG interleaving; zero accidental tangents (`≥ 2%` gap or decisive slice) |
| **5. Material & Print Realism** | Pure `#000000`/`#FFFFFF` digital flatness, impossible RGB neon | Generic grain overlay added at end | True ink-overprint physics, 100K small type, believable paper/halftone stack |

## 2. Mandatory Overwrite Protocol
1. Name the **single lowest-scoring or safest decision** in Steps 2–4 (e.g., *"Title sits cleanly in an empty sky box instead of piercing the architectural depth plane"* or *"Color palette drifts into safe warm-key/cool-shadow split"*).
2. Design a **structural replacement**—not an extra flourish, sticker, or glow. (Prefer subtraction, scale extremity, rotation, or conceptual inversion.)
3. **Physically overwrite** the affected lines in Steps 2–4 and the final poster layout before emitting output. Never leave the old safe choice in the final spec.

## 3. 3-Distance Visual QA (Required When Rendering PNG/HTML)
When generating a visual file, render `squint-qa.png` (or inspect `10%`, `30%`, and `100%` zoom) and verify all 5 binary checks:
- [ ] **10% Scale Squint Test:** Primary silhouette + single dominant focal hook remain unmistakable at thumbnail size.
- [ ] **30% Scale Scan Test:** Title + subhead contrast reads cleanly; active negative space feels deliberate, not empty.
- [ ] **100% Tangent & Clip Audit:** Zero glyphs clipped by trim/safe zones; zero accidental edge kisses (`0–1.5%` gap).
- [ ] **Micro-Type Legibility:** Metadata remains crisp (`≥ 7:1` contrast, no muddied texture underneath).
- [ ] **Alignment Precision:** Optical edges, baselines, and hairlines align cleanly across grid columns.

If any check fails, edit the layout/CSS/SVG and re-render before finalizing.

## 4. Calibration Exemplars (Reject vs. Winner)

### Example A — Conceptual Friction (Image: lone diver floating upside-down above sunken cathedral spire)
- **Reject (Plot Narration, 2/5):** *"INTO THE ABYSS — SOME DEPTHS NEVER FORGIVE."* (Describes what the picture already shows; trailer cliché.)
- **Award-Grade (2-Second Collision, 5/5):** *"THE SKY WAS BELOW US."* (Reverses spatial gravity in 5 words; cannot make full sense without the inverted diver + spire.)

### Example B — Step 5 Hostile Overwrite (Image: chiaroscuro portrait looking 22° top-right)
- **Weak Draft (Before Step 5):** Title stacked cleanly in a centered top header box (`14%` margin); bright `#FFFFFF` letters over dark slate; subtitle centered beneath.
- **Hostile Jury Overwrite (Applied Directly to Steps 2–4):** Kill centered symmetry—it neutralizes the `22°` exit vector. Shift display title into columns `6–12` anchored at `Y=46%` (right along the gaze trajectory), drop luminance to warm paper `#E4DEC9` set to `multiply` with `1` stem passing behind the subject's collar mask (`Z-Slice`), and shear the final `K` terminal at `22°` to lock onto the gaze ray.

## 5. Strict 3-Layer Build Order (Every Output)
Always end with this exact production stack for Photoshop, Figma, or HTML/SVG:
- **Layer 1 — Base Image, Canvas Surgery & Color Grade:** Outpaint/crop geometry, tonal curve compression, background desaturation, 60/30/10 base ground.
- **Layer 2 — Bespoke Typography, Depth Masks & Vector System:** Behind-subject type planes → Subject cutout/depth mask → In-front-of-subject type planes → Custom glyph surgery vector → Hairline grid, seal, and micro-metadata.
- **Layer 3 — Ink Traps, Textures & Print Finish:** Directional light-catch gradient, ink multiply/overprint pass, monochrome film grain (`3–7%`), halftone screen (`LPI`), paper stock tooth overlay, and crop/bleed marks.

