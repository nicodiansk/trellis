# Putting stories and tasks on the board

## 1. The preview

Before creating anything, show a table and ask for the ok. In the user's language, for example:

```markdown
Board: <name> · list: <list name>

| # | Card | Labels | Criteria | Due |
| --- | --- | --- | --- | --- |
| 1 | Export orders to Excel | risk | 4 | — |
| 2 | Filter the export by date | ask-client | 3 | — |

The cards go to «To Do». No due dates: nobody promised any.
Labels missing on the board: …  (only if some are missing)
Shall I go ahead?
```

- **List**: the one the user names. Otherwise the first list on the board, if its name is like "To Do", "Backlog" or "Da fare". If it is unclear, ask.
- **Labels**: only those on the board, suggested as in pact.md.
- **Due**: "—", unless the material contains a promised date.
- **Tasks that are not stories** (sending a file, asking for access) do not become cards. List them under the table and ask whether the user wants them as cards.

If the user changes something, redo the table. If they say ok, create exactly that.

## 2. What a card looks like

**Title**: the story's title, verb + object. No prefixes, no numbers. A new request keeps a clean title: the new-request label and the "New request" line in the description say it.

**Description** (markdown), from `assets/card-description.md`. In English:

```markdown
**As** <role>, **I want** <what>, **so that** <why>.

**New request:** <who asked and when, only if it is one>
**Source:** «<sentence>» (<minute or line of the minutes>)
**Depends on:** <link to the card, if any>
**Who:** <name, only if stated>

**Open questions**
- <question>
```

In Italian:

```markdown
**Come** <ruolo>, **voglio** <cosa>, **per** <perché>.

**Nuova richiesta:** <chi l'ha chiesta e quando, solo se lo è>
**Da dove:** «<frase>» (<minuto o riga del verbale>)
**Dipende da:** <link alla card, se c'è>
**Chi:** <nome, solo se detto>

**Domande aperte**
- <domanda>
```

Drop empty lines: no "Depends on: —". If a card depends on another one created in the same run, link to that card. Keep placeholders such as [TBD] or [DA DEFINIRE] exactly as the user wrote them.

**Checklist** named "Criteria" ("Criteri" in Italian): one item per acceptance criterion, in Given / When / Then form (Dato / Quando / Allora), in the story's order.

**Labels**: those in the preview, with `attach_label` after the card is created.

**Due date**: only the one in the preview.

## 3. Order of calls

For each card, in the preview order:

1. `trelloWriteCard` `create` with `listId`, `name`, `desc`, `pos` (1, 2, 3…) and the due date if any;
2. `trelloWriteChecklist` `create` with the checklist name, then one `add_item` per criterion with `pos: "bottom"`;
3. `trelloWriteCard` `attach_label` for each label.

If a call fails, don't retry blindly: read the card with `trelloReadCard` `get`, see what is already there, and add only what is missing. This avoids duplicates.

## 4. At the end

List the cards created, with links, and what could not be done (for example a person to assign by hand, or a missing label).
