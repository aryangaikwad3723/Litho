# 03 — Bespoke Typography (TDC Standard)

Typography on a collector poster is **architecture**, not overlaid captions.

## 1. Non-Negotiable Scale & Hierarchy Rules
- **Minimum Scale Contrast:** Display title height must be **≥ 8×** metadata cap-height (`8:1` minimum; `10:1`–`16:1` for Swiss/Monolith styles). Express every font size as **% of poster height** (e.g., Title `11.5%`, Subhead `2.2%`, Metadata `0.9%`).
- **2-Family Ceiling:** Use at most **2 type families** (or 1 superfamily across contrasting weights/widths).
- **Optical Alignment:**
  - Place visual focal gravity at **46–48% from top** (optical center sits higher than 50% mathematical center).
  - Round (`O`, `C`, `G`, `S`) and pointed (`A`, `V`, `W`) display glyphs extend `1.5–3%` past cap-height/baseline edges so edges *look* flush.
  - Hang quotation marks, bullets, and hyphens outside left/right alignment columns (`hanging-punctuation: first last`).
  - Use `font-variant-numeric: tabular-nums` for edition stamps, years, timestamps, and coordinates.
- **Rag & Line-Break Hygiene:** Break multi-line titles by semantic tension, never arbitrary container wrapping. Eliminate single-word orphans.

## 2. Pairing Matrix (Commercial Reference + Free Open-Source Equivalent)

| Aesthetic Register | Commercial Benchmark | Open-Source Alternative (Google / Open Foundry) | Best Paired Metadata Face |
| :--- | :--- | :--- | :--- |
| **Compressed Theatrical Monolith** | Druk Condensed / Tungsten | `Anton` / `Oswald` (700) / `Six Caps` | `IBM Plex Mono` (400/500) |
| **High-Contrast Literary Serif** | Editorial New / Didot / Bodoni | `Instrument Serif` / `Bodoni Moda` / `Cormorant Garamond` | `Space Mono` / `Inter` (500, +180 tracking) |
| **Sharp Neo-Grotesque Grid** | Neue Haas Grotesk / Akzidenz | `Space Grotesk` / `Plus Jakarta Sans` / `Inter` | `JetBrains Mono` (400) |
| **Expressive Variable Editorial** | GT Super / Recoleta / Cooper | `Fraunces` (softness/wonk axis) / `Bricolage Grotesque` | `IBM Plex Sans` (uppercase +160 tracking) |
| **Avant-Garde / Kinetic Geometric** | Monument Extended / Eurostile | `Syne` (700/800) / `Unbounded` / `Archivo Black` | `JetBrains Mono` / `Space Grotesk` |

*Tracking & Leading Baselines:*
- All-caps condensed display: tracking `-0.02em` to `+0.02em`, leading `0.86–0.94`.
- Wide/editorial serif display: tracking `-0.03em` to `-0.01em`, leading `0.90–1.02`.
- Micro-metadata (`≤ 1.2%` height): all-caps tracking `+0.14em` to `+0.24em`, leading `1.35–1.50`.

## 3. 10 Custom Glyph Surgery Patterns (Pick Exactly One)

Every poster must execute **one** deliberate custom modification locked to the image's focal vector or physical prop:

1. **Vector-Locked Terminal Shear:** Slice a letter terminal (`R`, `K`, `E`, `T`) at the exact angle (`±1°`) of a blade, gaze line, or architectural roof edge.
2. **Ligature Bridge:** Connect two adjacent letters (`AI`, `ST`, `TH`, `OO`) with a hairline or extended crossbar passing *behind* or *around* a foreground silhouette.
3. **Counter Knockout:** Punch or unmask the interior counter of `O`, `A`, `D`, or `0` so the subject's eye, light flare, or core color shines exclusively through that opening.
4. **Depth-Mask Interruption (Z-Slice):** Split one glyph across foreground and background—e.g., left vertical stem passes *behind* the subject's shoulder while the crossbar extends *in front* of the torso.
5. **Exaggerated Ink Trap:** Carve razor-sharp geometric notches into acute interior joints (`M`, `N`, `V`, `W`, `A`) to evoke physical metal/screenprint press bite.
6. **Extended Spine / Crossbar:** Lengthen a single crossbar (`T`, `H`, `E`, `F`) across `25–60%` of the canvas as a structural horizon or reading track.
7. **Baseline Drop-Anchor:** Drop one key glyph `8–15%` below the baseline to counterbalance an asymmetric visual mass on the opposite side.
8. **Split-Axis Mirror / Inversion:** Flip or split one character horizontally/vertically along the image's symmetry fracture line.
9. **Implied Negative-Space Glyph:** Omit one outer stroke where the subject's high-contrast edge completes the letter silhouette automatically.
10. **Micro-Data Inside Stem:** Embed `0.6%`-height archival coordinates or edition stamp inside the wide vertical stem of a monumental letter (`I`, `L`, `T`).

## 4. Tangent Elimination Rule
Inspect every intersection between typography and subject contours:
- **Forbidden:** A serif tip, ascender, or baseline resting `0–1.5%` away from a jawline, horizon, or shoulder (creates visual vibration).
- **Required:** Either separate by **≥ 2.0% of canvas width** OR **decisively overlap/interleave** by ≥ 15% of the glyph's body with an explicit Z-mask.

## 5. Tested SVG / CSS Glyph-Surgery Recipes

Use these tested browser/print primitives instead of improvising fragile CSS:

- **Offline-Resilient Stack:** Always append local/system classics after web fonts (`"Instrument Serif", "Iowan Old Style", "Palatino Linotype", Georgia, serif`; `"IBM Plex Mono", "SF Mono", "Cascadia Mono", Consolas, monospace`) so offline/air-gapped renders preserve serif/mono contrast.
- **Z-Slice Depth Interleaving:** Place background letters in `.layer-2-behind` (`z-index: 2`), subject cutout/silhouette in `.layer-2-subject-mask` (`z-index: 3`), and foreground letters/arms in `.layer-2-front` (`z-index: 4`) using shared `12×12` CSS Grid coordinates.
- **Counter Knockout (SVG Mask):** Punch the interior of an `O` or `0` to expose a focal light plate underneath:
  ```html
  <svg viewBox="0 0 1000 300" aria-hidden="true">
    <defs>
      <mask id="counter-window">
        <rect width="100%" height="100%" fill="black" />
        <circle cx="500" cy="150" r="88" fill="white" />
      </mask>
    </defs>
    <!-- Underlying light/subject revealed solely inside the counter -->
    <rect width="100%" height="100%" fill="#c83e2b" mask="url(#counter-window)" />
  </svg>
  ```
- **Vector Terminal Shear (Locked Angle):** Clip a monumental `<text>` or `<path>` terminal at the exact focal angle `θ` with `clip-path: polygon(0 0, 100% 0, 88% 100%, 0 100%)` (adjust bottom-right X% to match `tan(θ)`).
- **Extended Crossbar Spine:** Render the letter minus its horizontal bar or extend a `1.5px–3px` SVG `<line>` / CSS rule seamlessly from the cap-height or x-height coordinate across `25–60%` of the grid.

## 6. Category & Script Calibration
- **Theatrical / Criterion Homage:** Reserve the bottom `6–8%` solely for a tight single-rule archival credit strip (`0.8–1.0%` height); avoid multi-row studio billing blocks unless historically authentic and capped under `10%` total height.
- **1:1 Vinyl / Soundtrack Sleeve (`12×12"`):** Account for outer edge wear and an optional `6mm` spine wrap; never anchor critical micro-type within `12mm` of the left spine fold.
- **Exhibition / Architectural Monolith (`B1`):** Anchor one monumental vertical/horizontal axis across the full bleed and let metadata read like a museum wall plaque (`tabular-nums`, `≥ +180` tracking).
- **Bilingual / Non-Latin Pairing (CJK, Arabic, Devanagari, Cyrillic):** Match stroke modulation and optical weight—never scale Latin and non-Latin to identical cap-heights (`CJK` glyphs appear 8–12% heavier at equal `px`; scale Latin `+8%` or lighten CJK weight one step).

