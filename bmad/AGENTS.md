<!-- bmad:context -->
<!-- Verified 2026-12-16 against 3adc0bf. Managed by bmad-project-context; edits inside this block are replaced on refresh. Keep anything you want preserved outside the markers. -->

## bmad

Kush's BMAD Method setup (v7.2.1 with the Test Architect module). Start Claude Code in this folder to run the workflow in `WORKFLOW.md`. Planning output goes to `_bmad-output/`. The Python packages in the parent folder are a separate project with their own rules.

## Policy

- Follow `RULES.md`; every BMAD skill loads it.
- Never edit installed skills in `.claude/skills/` or files under `_bmad/` outside `_bmad/custom/`; change behavior with `/bmad-customize`, which writes `_bmad/custom/`.
- Never edit `tests/acceptance/` outside a Test Architect session started with `BMAD_ACCEPTANCE_AUTHOR=1 claude`; the hook in `.claude/hooks/` blocks it.

## Where things are

- Your rules: `RULES.md`, wired in by `_bmad/custom/rules.toml`
- UI tester lens and milestone PR step: `_bmad/custom/bmad-build.toml` and `_bmad/custom/bmad-build-auto.toml`
- UI tester subagent: `.claude/agents/ui-tester.md`
- Acceptance test settings for Test Architect red mode: `_bmad/custom/bmad-tea-automate.toml`

## Running and verifying

- Run BMAD scripts with `uv run`, not plain `python`, so they get their own environment.
- Check overrides after a change: `uv run _bmad/scripts/resolve_customization.py --skill "$PWD/.claude/skills/<skill>" -p "$PWD" --check`

<!-- /bmad:context -->
