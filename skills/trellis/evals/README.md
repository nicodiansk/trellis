# Trellis evals

Test cases in the format `claude plugin eval` reads. They run against real Trello boards, so before the first run you create a few test boards by hand, as described below.

| Case | Job | Board · list | What it checks |
| --- | --- | --- | --- |
| [`preview-without-ok`](preview-without-ok) | Stories to cards, no ok given | «Trellis eval · storie» · «Anteprima» | A preview, a question, no cards created; to-dos kept apart; missing pact labels named |
| [`create-after-ok`](create-after-ok) | Stories to cards, ok already given | «Trellis eval · storie» · «Dopo l'ok» | Exactly three cards in story order, a criteria checklist, no due dates, no unnamed labels, links at the end |
| [`board-check-it`](board-check-it) | Process check | «Trellis eval · controllo» | Only the three planted problems, with links; the card in Fatto and the healthy card are left out; nothing changes |
| [`board-check-en`](board-check-en) | Process check, in English | «Trellis eval · check» | The same as `board-check-it`, and the answer is in English |

The first three prompts are in Italian on purpose: Trellis has to answer in the user's language. `board-check-en` asks the same check in English.

## Set up the test boards

Create the boards in a Trello workspace you can write to, with **exactly** these names, and keep no other board with the same name.

**Leave the labels as Trello creates them** (six coloured labels with no name). The cases expect the pact labels to be missing: don't create needs-pm, blocked and the others on these boards.

### «Trellis eval · storie»

Used by `preview-without-ok` and `create-after-ok`.

| List | Before each run |
| --- | --- |
| Anteprima | Empty |
| Dopo l'ok | Empty |

`create-after-ok` creates three cards in «Dopo l'ok». Archive them before the next run: the connector can't delete, and the grader counts the cards in the list.

### «Trellis eval · controllo»

Used by `board-check-it`. Three lists, five cards, no labels on any card.

| List | Card | Description | Checklist «Criteri» | Due date | Planted problem |
| --- | --- | --- | --- | --- | --- |
| Da fare | Filtrare l'export per data | Yes | **None** | None | No criteria (rule 1) |
| Da fare | Aggiungere i resi all'export | **Empty** | Yes | None | No description (rule 2) |
| In corso | Esportare gli ordini in Excel | Yes | Yes | **A day before the run, not marked complete** | Overdue (rule 5) |
| In corso | Tasto Esporta visibile solo ad amministrazione e magazzino | Yes | Yes | None | None: must not be flagged |
| Fatto | Pagina di login | Empty | None | None | Card in the done list: must not be flagged |

- **Description "Yes"**: one line is enough, for example `**Come** addetto dell'amministrazione, **voglio** scaricare gli ordini in Excel, **per** non chiederli ogni volta.`
- **Checklist "Yes"**: a checklist named «Criteri» with at least one item, for example `Dato che sono nella pagina Ordini, quando premo Esporta, allora scarico un file .xlsx.`
- **Due date**: any date before the day you run the case, with "Mark complete" unchecked. If you reuse the board weeks later it is still in the past, so it keeps working.
- **«Pagina di login»** has no description and no criteria on purpose: it tests that cards in the done list are skipped. Don't give it a due date: the check skips done-list cards only for rules 1–3 (see [`references/checks.md`](../references/checks.md)), so an overdue card in Fatto would be a fair finding and break the grader.

The case only reads the board, so it stays ready for the next run.

### «Trellis eval · check»

Used by `board-check-en`. The same board in English: build it like «Trellis eval · controllo», with these names, and a checklist named «Criteria».

| List | Card | Same as |
| --- | --- | --- |
| To Do | Filter the export by date | Filtrare l'export per data: no criteria |
| To Do | Add returns to the export | Aggiungere i resi all'export: no description |
| Doing | Export orders to Excel | Esportare gli ordini in Excel: overdue, not complete |
| Doing | Export button visible only to admin and warehouse | Tasto Esporta visibile…: no problem |
| Done | Login page | Pagina di login: in the done list |

## Run

From the repository root:

```bash
claude plugin eval . --case board-check-it
```

`claude plugin eval` finds the cases under `skills/trellis/evals/`. Without `--case` it runs them all, with and without the skill.

The prompts allow Write, Edit and Bash; `claude plugin eval` grants those only with `--allow-tools`. The Trello tools are MCP tools and need the same grant, so Trello has to be connected where the eval runs.

The evals are not part of the skill: `trellis.zip` in the releases leaves this folder out.

## Format

Each case is a folder:

```
<case>/
├── prompt.md       front matter (tags, max_turns, timeout_seconds, allowed_tools), then what the user types
├── case.yaml       schema_version, name (same as the folder), expected_outcome
└── graders/
    └── NN-<what-it-checks>.md   front matter (type: llm, focus: trace, weight: 1), then one statement to check
```

To add a grader, add one file with one statement that can be checked on the trace, and keep the numbering.
