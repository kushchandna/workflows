# Standing rules

Every BMAD skill loads this file through `_bmad/custom/rules.toml`.

## Commits

- Keep commit messages short and direct.
- Never add AI, Claude or co-author attribution to commits or pull requests.

## Dependencies

- Before adding a dependency, check its latest LTS release (or latest stable when it has no LTS), then ask before adding it.

## Code

- Log at the level that fits: debug for detail, info for normal events, warning for recoverable problems, error for failures.
- Write comments only to explain why, never what.
- Keep README files minimal.

## Tests

- Never weaken, skip or delete a test to make it pass. Fix the code, or stop and report.
- The dev agent never edits acceptance tests under `tests/acceptance/`. The Test Architect writes them from the story before the code exists. If one looks wrong, stop and report it. A Claude Code hook enforces this.

## Escalation

- A scope change, or any security or data risk, always stops the work and goes to a human.
