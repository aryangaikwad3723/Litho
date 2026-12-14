# Contributing to Litho

Thank you for improving **Litho**. Every pull request must preserve both **typographic/print craft rigor** and **cross-LLM portability** (Claude, Antigravity, Codex/GPT, Gemini).

## Standards

1. **Keep `SKILL.md` Lean:** Stay concise (`≤ 220` lines). Push deep craft tables, pairing matrices, and SVG recipes into `skills/litho/references/`.
2. **Cross-Host Compatibility:**
   - Use only portable Agent Skills YAML frontmatter keys (`name`, `description`, `license`, `metadata`, `allowed-tools`).
   - Avoid host-locked shell substitutions (`${CLAUDE_*}`, `$ARGUMENTS`) in markdown or scripts.
3. **Sync the Portable Prompt:** When changing core gates or constraints in `SKILL.md`, mirror the change in `skills/litho/PORTABLE_PROMPT.md`.
4. **Zero Third-Party Python Dependencies:** Keep `scripts/print_math.py`, `scripts/validate_skill.py`, and `scripts/test_poster_skill.py` pure Python 3 stdlib.
5. **Visual Proof for Template/Example Changes:** If you modify `templates/poster-base.html` or `examples/`, re-render via `render_poster.py` and inspect the `10%` squint and `100%` gallery views before opening a PR.

## Local Verification

```bash
python -B skills/litho/scripts/test_poster_skill.py -v
```
