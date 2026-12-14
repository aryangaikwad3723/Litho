# Litho

Cross-LLM skill package for **D&AD- and TDC-grade key-art direction, typographic architecture, copy friction, and print-ready HTML/SVG/PDF poster production**.

## Package Layout

```text
litho/
├── SKILL.md                          # Core 3-mode router, 5 sequential gates & host adapter
├── PORTABLE_PROMPT.md                # Single-file copy-paste edition for web chat LLMs
├── agents/
│   └── openai.yaml                   # Codex / OpenAI skill UI metadata
├── references/
│   ├── 01-forensic-audit.md          # Anatomy, gaze vectors, lighting physics, canvas surgery
│   ├── 02-movements-and-masters.md   # Earned movements, master mechanics, Mode B/C triage
│   ├── 03-typography-tdc.md          # Font pairings, optical rules, 10 glyph-surgery patterns
│   ├── 04-print-and-ink.md           # 60/30/10 ink math, 100K vs rich black, LPI, bleed/trim
│   └── 05-jury-qa-rubric.md          # 25-point hostile jury rubric, overwrite gate, visual QA
├── templates/
│   └── poster-base.html              # Print-ready 3-layer HTML/CSS/SVG poster starter (+ press marks)
├── examples/
│   ├── specimen-keyart.html          # Mode A chiaroscuro key-art specimen ("LIGHT IS THE INTRUDER.")
│   ├── specimen-swiss.html           # Mode B Swiss two-ink exhibition specimen ("NEGATIVE MASS.")
│   └── assets/plate-atrium.jpg       # Clean textless photographic plate for Mode A specimen
└── scripts/
    ├── print_math.py                 # Deterministic contrast, CMYK TAC %, gamut & 300 DPI math
    ├── render_poster.py              # Renders HTML -> PNG, PDF, and 3-distance squint QA sheet
    ├── validate_skill.py             # Cross-host frontmatter, link, template, and portability linter
    └── test_poster_skill.py          # Stdlib unit tests for print_math & package validation
```

## Installation by Host

- **Antigravity / Claude Code / Cursor / Codex:** Copy `skills/litho/` into your skills folder (`.agents/skills/litho`, `.claude/skills/litho`, or `~/.gemini/config/skills/litho`).
- **ChatGPT / Claude.ai / Gemini Web Chat:** Paste `PORTABLE_PROMPT.md` into Custom Instructions, Project Instructions, or a new conversation.

## Local Math, Test & Render Commands

Run unit tests and package validation:

```bash
python -B scripts/test_poster_skill.py
```

Verify palette contrast, CMYK total ink coverage, and scale contrast:

```bash
python -B scripts/print_math.py contrast "#E6DFCE" "#0E1012"
python -B scripts/print_math.py tac 40 30 30 100 --stock uncoated
python -B scripts/print_math.py scale 2400 12.5 0.95 --dpi 300
```

Render an HTML poster to PNG, print PDF, and a 3-distance visual QA sheet (uses Playwright or auto-detects headless Chrome/Edge):

```bash
python -B scripts/render_poster.py examples/specimen-keyart.html --out-dir ./output
```
