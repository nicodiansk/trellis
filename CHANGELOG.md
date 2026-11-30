# Changelog

## 0.1.0 · 2026-11-30

First release.

- The Trellis skill for Claude: runs a project's Trello board through Trello's official connector.
  - **Stories to cards**: a preview table first, cards only after the ok, each with the story, its source, a Criteria checklist and the pact labels. To-dos stay apart.
  - **What's waiting on the PM**: cards labelled needs-pm or blocked, oldest first, with links.
  - **Process check**: seven rules, read-only, only the exceptions with links.
  - **Card updates**: a three-line status comment, labels, moves, due dates.
- The team pact: five labels (needs-pm, blocked, ask-client, new-request, risk, with Italian names) and the status format, editable in `references/pact.md`.
- English and Italian templates; Claude answers in the user's language.
- Install as a plugin in Claude Code (`claude plugin marketplace add nicodiansk/trellis`), or upload `trellis.zip` in the Claude app.
- Four eval cases in the `claude plugin eval` format, with instructions to build the test boards.
