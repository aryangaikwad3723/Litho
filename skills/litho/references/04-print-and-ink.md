# 04 — Ink Physics, Color Gamut & Print Production

Design for **physical ink on paper**, even when delivering digitally.

## 1. Palette Architecture (Strict 60 / 30 / 10)
- **60% Dominant Field:** Ground color or deep shadow atmosphere (paper stock tone, ink void, sky mass).
- **30% Secondary Structural Tone:** Mid-plane subject body, architectural block, or primary display type tone.
- **10% Focal Accent:** High-chroma strike or luminous highlight (never flood > 12% of total area with accent ink).
- **Contrast Discipline:**
  - Display type vs. underlying field: minimum `4.5:1` luminance contrast (or intentional tonal camouflage *only* when paired with a crisp edge rim or high-contrast subhead).
  - Micro-metadata (`≤ 1.2%` height): minimum `7:1` contrast so thin strokes stay razor-sharp in print.

## 2. CMYK Pre-Press & Ink Physics
- **Rich Black vs. Pure 100K Rule:**
  - Large dark areas / giant display fills: **Rich Black** (`C40 M30 Y30 K100`, total ink limit ≤ `260%` for uncoated stock, ≤ `300%` coated).
  - Small metadata, hairlines, and ≤ `10pt` body type: **Strict Pure Black (`C0 M0 Y0 K100`) set to Overprint**. Never use 4-color rich black on tiny type—plate misregistration creates rainbow halos.
- **Gamut Shift Warning:** Electric cyan (`#00FFFF`), neon violet (`#8F00FF`), and vivid sRGB oranges collapse in standard CMYK (`FOGRA39` / `GRACoL 2013`). Either clamp saturation within printable gamut *or* specify a **Spot Pantone** / fluorescent Pantone 5th plate.
- **Overprint / Multiply Simulation:**
  - In layered digital compositing, set warm/midtone display ink over textured plates to `multiply` at `85–95%` opacity (or `screen`/`color-dodge` at `15–25%` only when catching an active light source) so underlying paper grain and halftone dots bleed *through* the letterforms.

## 3. Lighting Integration on Typography
Typography must obey the light source established in Step 1:
- **Shadow-Side Type:** Deepen luminance `-10%` or warm/cool tint toward the ambient bounce fill so letters don't look pasted on top in pure `#FFFFFF`.
- **Light-Catching Rim:** If display glyphs cross a hard key-light beam, apply a directional gradient (`angle = key light angle`, `2–3` subtle stops across `6–10%` luminance delta) or masked halation bloom (`1.5–4px` soft red/amber fringe on high-contrast film emulation).

## 4. Tactile Surface & Screenprint Stack
- **Film / Litho Grain:** Monochrome noise (`3%–7%`), `overlay` or `soft-light` at `12–28%` opacity. Never use chromatic rainbow RGB noise.
- **Halftone / Screenprint LPI:**
  - Coarse punk/risograph screenprint: `35–55 LPI` (visible dot structure at 1 ft).
  - Vintage theatrical offset litho: `85–110 LPI`.
  - Fine museum archival: `150–175 LPI` stochastic or pure continuous-tone giclée.
- **Paper Stock Spec:** Name exact weight & surface (e.g., `300gsm Munken Lynx Rough uncoated`, `310gsm Hahnemühle Photo Rag`, `270gsm Mohawk Superfine Eggshell`).

## 5. Standard Export & Bleed Specifications
- **Bleed:** `3mm` (`0.125"`) on all four sides beyond trim box. Extend background plates, full-bleed rules, and textures all the way to the bleed edge.
- **Safe Zone:** Keep all non-bleed typography, micro-metadata, and seals **≥ 5–8% of canvas width** (minimum `10mm` on large format) inside the trim line.
- **Print Master:** `PDF/X-4` (embedded fonts or outlined vectors, `300 DPI` effective raster resolution at 100% print scale, `CMYK GRACoL 2013` or `FOGRA39` + named Spot Pantone channels if used).
- **Gallery Digital Plate:** `sRGB IEC61966-2.1`, lossless `PNG` (`≥ 2400px` short edge) + clean web preview.

## 6. Deterministic Math Verification (`scripts/print_math.py`)
Never guess contrast ratios, total ink coverage, or scale jumps. Verify with:
```bash
python scripts/print_math.py contrast "#E7E1D5" "#0E1012"
python scripts/print_math.py tac 40 30 30 100 --stock uncoated
python scripts/print_math.py gamut "#C83E2B"
python scripts/print_math.py scale 2400 11.5 1.0 --dpi 300
```

