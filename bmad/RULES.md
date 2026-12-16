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
- The one change the dev agent makes there: when building a story, remove `.skip` from that story's acceptance tests (`test.skip(` becomes `test(`) and change nothing else, then make them pass.

## Questions during implementation

- Never stop to wait for an answer while implementing. This overrides any build step that would halt for a human, including `blocked` for an intent gap.
- When a question comes up, create a new branch from the current commit, named `<current-branch>--<short-decision>`, make the decision yourself and keep implementing on that branch.
- Record each decision in the build report and the milestone PR: the question, what you chose and why, the options you didn't take, and the branch it started from.
- Flag a decision clearly in the report when it changes scope or carries a security or data risk.
