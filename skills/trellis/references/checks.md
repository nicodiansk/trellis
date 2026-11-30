# The process check

The PM should not have to open every card to know whether the process holds. The check reads the board and returns **only the exceptions**, each with its link and the rule it breaks. It changes nothing: the PM decides what to do.

## The rules

Apply them to open cards. Skip cards in the done list ("Done", "Fatto", "Completato" and the like) for rules 1–3 and 5.

| # | Rule | How to check |
| --- | --- | --- |
| 1 | Every card has acceptance criteria | A checklist with at least one item (usually "Criteria" or "Criteri") |
| 2 | Every card says what and why | The description is not empty |
| 3 | Blocked means blocked by something | A card with the blocked label has a comment saying by what |
| 4 | needs-pm does not sit still | A card with needs-pm and no activity for more than 3 working days |
| 5 | Due dates are met or moved | A card whose due date has passed and is not complete |
| 6 | New requests get seen | A card with new-request still in the first list after more than 5 working days |
| 7 | Labels are the pact's | Unnamed labels, or labels outside the pact, used on cards |

Rules 3, 4, 6 and 7 apply only if the board has the pact labels. Rules 4 and 6 use the card's activity (`trelloReadCard` `list_activity`, or `lastActivityAt`).

Missing assignees are not a rule: the connector cannot assign people, and many teams don't use them.

## How to read the board

- `trelloReadCard` `list_by_board` for cards grouped by list;
- `trelloReadChecklist` `list_by_card` or `trelloReadCard` `get` for checklists and comments, when they are not already in the answer.

Read large boards page by page (`cursor`).

## How to answer

In the user's language, for example:

```markdown
Check of board <name> · <date> · <N> open cards

3 exceptions:

| Card | List | Rule | Detail |
| --- | --- | --- | --- |
| [Filter the export by date](link) | To Do | 1 · criteria | No checklist |
| [Test environment access](link) | Doing | 3 · blocked | No comment says by what |
| [Export orders](link) | Doing | 5 · due date | Due 4 Dec, not complete |

The other <N-3> cards are fine.
```

If there are no exceptions, say so in one line. Don't suggest card-by-card fixes unless the user asks: the PM knows what to do from the table.
