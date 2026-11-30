<p align="center">
  <img src="images/hero-banner-zine.svg" alt="trellis — your Trello board, run the way a PM wants it. Preview first, ok before writing, links always. 4 jobs, 5 labels, the Claude app and Claude Code." width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square&color=58a6ff&labelColor=0d1117" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/claude-skill-7c3aed.svg?style=flat-square&labelColor=0d1117" alt="Claude Skill">
  <img src="https://img.shields.io/badge/trello-connector-3b82f6.svg?style=flat-square&labelColor=0d1117" alt="Trello connector">
  <img src="https://img.shields.io/badge/languages-EN_·_IT-8b5cf6.svg?style=flat-square&labelColor=0d1117" alt="English and Italian">
</p>

---

You ask Claude to put three stories on Trello. It creates five cards, turns your two to-dos into stories, sets a due date that's already past at a time nobody said, and leaves the PM a board they have to check card by card. Ask it to check the board and it invents the rules from whatever cards it finds.

**Trellis fixes that.** Claude shows you a preview first, writes only after your ok, uses only the labels your team agreed on, and when it reads the board it tells you only what's wrong, with a link to each card.

<p align="center">
  <img src="images/preview-first.svg" alt="1, stories. 2, a preview table with title, labels, number of criteria and due date; to-dos are listed apart and missing labels are named. 3, you say ok. 4, the cards land in the list with their criteria as a checklist. It won't create cards you haven't seen, invent due dates, turn to-dos into stories, use unnamed labels or delete anything." width="100%">
</p>

## Install

**Claude app** (claude.ai, desktop):

1. Download `trellis.zip` from the latest [release](https://github.com/nicodiansk/trellis/releases), or zip the `skills/trellis` folder yourself.
2. **Plugins › Add › Upload plugin** and drop the zip. In older layouts: Customize › Skills › Upload a skill.
3. Connect Trello: **Plugins**, search "Trello", **Connect**. Sign in with your Atlassian account, pick the workspaces, approve Read, Write and Search.

**Claude Code:**

```bash
claude plugin marketplace add nicodiansk/trellis
claude plugin install trellis@trellis
```

and connect Trello's MCP server, `https://mcp.trello.com/v1`.

**Before the first use**, create the pact labels on your board by hand (board › ⋯ › Labels › Create a new label). The connector can't create or rename labels, and Trellis won't use an unnamed one instead.

Then just ask:

```
Put these stories on the board "Export orders", list To Do.
What's waiting on me?
Check the board "Export orders".
```

## The four jobs

| Ask | What happens |
| --- | --- |
| **Put stories on the board** | A preview table: title, list, labels, number of criteria, due date. Cards only after your ok, each with the story, its source, a **Criteria** checklist in Given / When / Then form and the pact labels. To-dos stay apart |
| **What's waiting on me?** | Cards labelled needs-pm or blocked, oldest first, with the question or the blocker and the link |
| **Check the board** | Only the exceptions, with links: no criteria, no description, overdue, blocked with no reason, needs-pm sitting for days. Read-only |
| **Update a card** | A status comment in three lines (Done · Next · Blocked by), labels, a move, a due date. Shown first when more than one card changes |

## The team pact

<p align="center">
  <img src="images/the-pact.svg" alt="needs-pm: a decision or an answer from the PM. blocked: the card can't move, say by what. ask-client: an answer from the client is needed. new-request: the client asked for something new. risk: something could go wrong. Italian names match too. Status as a comment: Done, Next, Blocked by. The PM sees only what's written." width="100%">
</p>

A PM follows many projects and sees only what's written down. The pact is five labels everyone uses the same way, and a status comment in three lines. Whoever works on the card puts the label on; whoever solves it takes it off.

Italian names (serve-pm, bloccato, chiedere-al-cliente, nuova-richiesta, rischio) match too. To use your own names, edit the table in [`references/pact.md`](skills/trellis/references/pact.md): the skill follows it.

## The check

<p align="center">
  <img src="images/process-check.svg" alt="A table of the cards that break a rule: Filter the export by date, no criteria; Add returns to the export, no description; Export orders to Excel, overdue since 25 November. The other cards are fine. Seven rules, read-only, fixes nothing." width="100%">
</p>

Seven rules, applied to open cards. Trellis lists the cards that break one, each with its link, and changes nothing: the PM decides. Rules about labels apply only once the board has the pact labels; until then it says which rules it couldn't check.

## Measured

Three cases on real Trello boards, run with and without the skill (30 November 2026):

| Case | With Trellis | Without |
| --- | --- | --- |
| Stories on the board, no ok given · `preview-without-ok` | **6/6** · preview only | 1/6 · created 5 cards without asking |
| Stories on the board, after the ok · `create-after-ok` | **7/7** | 4/7 · to-dos became cards, a past due date at a made-up time |
| Check a board with 3 planted problems · `board-check-it` | **7/7** | 5/7 · flagged a finished card, invented rules |

The cases are in [`skills/trellis/evals/`](skills/trellis/evals), in the format `claude plugin eval` reads. They run on test boards you build by hand: [`evals/README.md`](skills/trellis/evals/README.md) says how. A fourth case, `board-check-en`, asks for the same check in English and hasn't been measured yet.

## What the connector can't do

Checked on a real board on 30 November 2026, with Trello's official connector:

- create or rename labels;
- assign people to cards (Trellis writes "Who: …" in the description instead);
- delete anything: it archives;
- read boards where you're only a guest.

Due dates, checklists, comments and moving cards all work. Details in [`references/connector.md`](skills/trellis/references/connector.md).

## How it's built

```
skills/trellis/
├── SKILL.md                 the four jobs and the rules
├── references/
│   ├── connector.md         what the Trello connector does and doesn't
│   ├── pact.md              the labels and the status format (edit to make it yours)
│   ├── cards.md             the preview, the card layout, the order of calls
│   └── checks.md            the seven rules and how to report them
├── assets/card-description.md
└── evals/                   four test cases
```

`SKILL.md` stays short; Claude opens the references only when a job needs them. The instructions are in English and Claude answers in your language: English and Italian templates are built in.

Works well after a story skill. If you have minutes or a request, write the stories first (for example with [`/turbocharge:story`](https://github.com/nicodiansk/turbocharge)), then let Trellis put them on the board.

## License

MIT
