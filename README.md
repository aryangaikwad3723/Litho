<div align="center">

# LITHO

**Forensic key-art direction, TDC-grade typography, and print-ready poster architecture for AI agents.**

*Skill design by **Aryan Gaikwad** — named after stone lithography, where negative space, conceptual friction, and ink-on-paper physics carry the story.*

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Standard-0e1012?style=flat-square)](skills/litho/SKILL.md)
[![Cross-Host](https://img.shields.io/badge/Hosts-Claude_%7C_Antigravity_%7C_Codex_%7C_GPT-c83e2b?style=flat-square)](skills/litho/PORTABLE_PROMPT.md)
[![Zero Deps](https://img.shields.io/badge/Scripts-Python_3_Stdlib-2b3036?style=flat-square)](skills/litho/scripts/print_math.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-e6dfce?style=flat-square)](LICENSE)

</div>

---

Most LLM poster prompts fail in three predictable ways: they pick a cliché aesthetic before looking at the image, write plot-summary taglines that repeat what is already drawn, and hallucinate contrast ratios or CMYK ink specs.

**Litho** fixes this with a **5-gate sequential discipline**, a **zero-dependency print-math calculator**, a **hostile 25-point jury overwrite gate**, and a **3-distance visual squint QA pipeline**.

## Specimen Gallery (Rendered Live From `litho`)

| Mode A — Key-Art Monograph (`3:4`) | Mode B — Swiss Exhibition Lithograph (`3:4`) |
| :---: | :---: |
| <img src="assets/specimen-keyart.png" alt="Light Is The Intruder — Mode A key-art specimen" width="420" /> | <img src="assets/specimen-swiss.png" alt="Negative Mass — Mode B Swiss typographic specimen" width="420" /> |

> - **Left ([`specimen-keyart.html`](skills/litho/examples/specimen-keyart.html)):** 35mm chiaroscuro plate audited for negative-space overhang coordinates (`0–48% X, 11–40% Y`), `44°` sunbeam avoidance, and `Instrument Serif` + `IBM Plex Mono` Criterion-grade hierarchy.
> - **Right ([`specimen-swiss.html`](skills/litho/examples/specimen-swiss.html)):** Pure typographic & geometric two-ink lithograph (`#EBE4D5` cotton stock + `#131312` carbon + `#CF3322` multiply overprint) locked to a 4-column Kunsthalle grid.

---

## How Litho Works

### 1. Input Mode Router
- **Mode A — Image-Locked:** Audits the supplied image's geometry, gaze vectors, lighting angle, and active negative space before naming any movement or font.
- **Mode B — Concept-to-Canvas:** Invents one physically renderable visual metaphor first, keeps any raster generation 100% text-free, and composites crisp vector typography on top.
- **Mode C — Brief & Copy Triage:** Strips cluttered event/marketing dumps down to a strict 3-tier hierarchy (`Hook` / `Counterpoint` / `Micro-Archive`).

### 2. Five Sequential Gates
1. **Forensic Image Read (Zero Style Bias):** Anatomy, silhouette primitives, exit vectors, Kelvin light split, depth planes, canvas surgery, and aspect-ratio lock.
2. **Concept & Style Deduction:** `< 2s` visual-verbal collision (words and image create a third meaning together), plus 1 earned movement and 3 master structural techniques.
3. **Copy & Friction Selection:** 5 title candidates scored on the Friction Test (must fail to make sense without the image) → lock `#1` + epigraph + tight body + placeholder metadata.
4. **Award-Grade Technical Direction:** `60/30/10` ink physics, `100K` small-type vs. Rich Black pre-press rules, `≥ 8:1` scale contrast, `≥ 35%` active negative space, tangent clearance (`≥ 2%` gap or decisive Z-mask), and **1 custom glyph surgery** locked to the focal vector.
5. **Hostile Jury Overwrite Gate:** Scores `0–5` across 5 D&AD/TDC axes (`≥ 21/25` bar), kills the single safest decision, and **physically overwrites** Steps 2–4 before rendering.

### 3. Deterministic Tooling (`Python 3 Stdlib`, Zero Pip Installs)
- [`print_math.py`](skills/litho/scripts/print_math.py) — Exact WCAG contrast ratios, CMYK Total Area Coverage (`TAC %`), out-of-gamut risk detection, PNG/JPEG header dimensions at `300 DPI`, and `≥ 8:1` scale verification.
- [`render_poster.py`](skills/litho/scripts/render_poster.py) — Renders any poster HTML/SVG to high-DPI `.png`, print `.pdf`, and a `10% / 30% / 100%` `squint-qa.png` sheet via Playwright or headless Chrome/Edge.
- [`validate_skill.py`](skills/litho/scripts/validate_skill.py) — Cross-host linter ensuring clean Agent Skills YAML frontmatter, zero vendor-locked shell tokens, and intact relative links/templates.

---

## Installation

### Antigravity / Claude Code / OpenAI Codex / Cursor
Clone this repository or copy `skills/litho/` into your agent's skills directory:

```bash
git clone https://github.com/aryangaikwad3723/Litho.git
```

| Host | Target Skill Path |
| :--- | :--- |
| **Antigravity** | `~/.gemini/config/skills/litho` (or `.agents/skills/litho`) |
| **Claude Code** | `~/.claude/skills/litho` (or `.claude/skills/litho`) |
| **OpenAI Codex** | `~/.agents/skills/litho` (reads `agents/openai.yaml`) |
| **Cursor** | `.cursor/skills/litho` |

### Web Chat (ChatGPT, Claude.ai, Gemini Gems)
Copy the self-contained single-file prompt from [`skills/litho/PORTABLE_PROMPT.md`](skills/litho/PORTABLE_PROMPT.md) directly into Custom Instructions, Project Instructions, or a new conversation.

---

## Local CLI Usage & Verification

```bash
# 1. Run all unit tests & cross-host skill validation
python -B skills/litho/scripts/test_poster_skill.py -v

# 2. Verify palette contrast, CMYK ink limit, gamut risk & scale ratio
python -B skills/litho/scripts/print_math.py contrast "#E6DFCE" "#0E1012"
python -B skills/litho/scripts/print_math.py tac 40 30 30 100 --stock uncoated
python -B skills/litho/scripts/print_math.py scale 2400 12.5 0.78 --dpi 300

# 3. Render HTML poster to PNG, PDF & 3-distance squint QA sheet
python -B skills/litho/scripts/render_poster.py skills/litho/examples/specimen-keyart.html --out-dir ./output
python -B skills/litho/scripts/render_poster.py skills/litho/examples/specimen-swiss.html --out-dir ./output
```

---

## Repository Structure

```text
litho/
├── .github/workflows/ci.yml              # CI: unit tests + cross-host skill validation
├── assets/
│   ├── specimen-keyart.png               # Mode A key-art showcase poster
│   └── specimen-swiss.png                # Mode B Swiss typographic showcase poster
├── skills/litho/
│   ├── SKILL.md                          # Core 3-mode router & 5 sequential gates
│   ├── PORTABLE_PROMPT.md                # Single-file copy-paste edition for chat LLMs
│   ├── agents/openai.yaml                # Codex/GPT UI metadata
│   ├── examples/                         # specimen-keyart.html & specimen-swiss.html
│   ├── references/                       # Forensic, movements, typography, ink, jury QA
│   ├── scripts/                          # print_math, render_poster, validate_skill, tests
│   └── templates/poster-base.html        # 3-layer starter canvas + optional press marks
├── CONTRIBUTING.md
└── LICENSE
```

## Author & License

Skill design by **Aryan Gaikwad** ([`@aryangaikwad3723`](https://github.com/aryangaikwad3723)). Released under the [MIT License](LICENSE).
