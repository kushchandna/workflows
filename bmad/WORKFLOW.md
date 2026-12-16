# Workflow

Large work (several components or milestones), run with BMAD. A milestone is a BMAD epic; each epic holds one to three stories. Start each command in a fresh Claude Code chat in this folder.

| # | Step | Run | You |
|---|---|---|---|
| 1–3 | Understand, resolve unknowns, draft requirements | `/bmad-agent-po write the initiative from <notes or issue>` | Answer what needs a human |
| 4 | Review requirements | `/bmad-review` or `/bmad-advanced-elicitation` on the initiative file | Approve |
| 5 | Pick the tier | Sofia sizes it: story, epic or initiative | |
| 6 | Split into milestones | `/bmad-agent-po slice the initiative into epics` (say epic 1 is the MVP) | |
| 7 | Plan the milestone | `/bmad-agent-po refine epic <n>, then plan its stories` | Approve the stories (for epic 1, with the split) |
| 8 | Write acceptance tests | Once per project first: `/bmad-tea-framework` to set up the test framework. Then start with `BMAD_ACCEPTANCE_AUTHOR=1 claude` and run `/bmad-tea-automate` in red mode for each story, given only the story file and architecture. Tests land as skipped scaffolds | Approve the test dependencies |
| 9 | Implement | Create an epic branch from the default branch first (a build on the default branch stops to ask). Then `/bmad-build <n>.1` for the first story, then `/bmad-agent-dev run the ready stories in this epic unattended`. The build removes the story's test skips and makes them pass | |
| 10 | Verify and debug | Built into each build; a run stops as `blocked` after 5 failed repair loops. Questions never stop it: the agent decides on a new branch and keeps going | Unblock |
| 11 | Usability check | The UI Tester lens runs inside each build when the diff touches UI files | |
| 12 | Review code and tests | Quick review runs in every build; run `/bmad-code-review thorough` on the epic branch before the PR | |
| 13 | Milestone PR | The build's on_complete step pushes the branch and opens a PR once every story is built, listing any decisions made on the way | Review and merge, then `/bmad-agent-po mark epic <n> stories done` |
| 14 | Re-plan | `/bmad-retrospective` on the epic, then `/bmad-agent-po this changed, what now` | |
| 15 | Repeat 7–14 | `/bmad-agent-po what's next?` | |
| 16 | Wrap up | `/bmad-retrospective` on the last epic, then Sofia closes the initiative and reviews `deferred-work.md` | |

Smaller work: `/bmad-build <request or issue link>` (one-shot for 100 lines or fewer, otherwise a plan you approve).
