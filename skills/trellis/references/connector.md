# The Trello connector: what it does and doesn't

Checked on 30 November 2026 on a test board, with Trello's official connector (mcp.trello.com). Tools change: if a tool answers differently from this page, trust the answer and tell the user.

## It can

| What | Tool and action | Notes |
| --- | --- | --- |
| Find boards and cards | `trelloSearch` (`search_boards`, `search_cards`) | `search_cards` accepts `label:`, `list:`, `due:`, `board:`, `has:` |
| Read boards, lists, labels | `trelloReadBoard` (`get`, `list_labels`, `list_activity`), `trelloReadList` | Ids are ARIs (`ari:cloud:trello::...`), not links |
| Read a full card | `trelloReadCard` (`get`) | Labels, checklists, comments, due date |
| Read a card's checklists | `trelloReadChecklist` (`list_by_card`) | `list_by_list` and `list_by_board` may return cards without their checklists |
| Create boards and lists | `trelloWriteBoard` (`create`), `trelloWriteList` (`create`) | A new board has **no lists** and 6 coloured labels **with no name** |
| Create a card | `trelloWriteCard` (`create`) | `name`, markdown `desc`, `due` in UTC, `pos` |
| Update a card | `trelloWriteCard` (`update`, `move`, `mark_done`) | |
| Attach or detach a label | `trelloWriteCard` (`attach_label`, `detach_label`) | Only labels that already exist on the board |
| Comment | `trelloWriteCard` (`add_comment`, `update_comment`) | |
| Checklists | `trelloWriteChecklist` (`create`, `add_item`, `update_item`) | `create` the checklist first, then one `add_item` per criterion with `pos: "bottom"` |
| Archive | `trelloWriteCard` (`archive`), `trelloWriteList` (`archive`) | |

## It cannot

- **Create or rename labels.** They are made by hand: on the board, ⋯ menu › Labels › Create a new label (or rename the default coloured ones).
- **Assign people** to cards or checklist items. If the user names who does a card, write it in the description ("Who: Bruno") and tell them the assignment has to be done by hand.
- **Delete** cards, lists or boards: it only archives. Boards cannot even be archived.
- **Copy cards** or upload files from the computer (links only).
- **Read boards** where the user is only a guest.

## In practice

- **Order.** When you create several cards, give them `pos` 1, 2, 3… in the preview order, so they stay in order even if created in parallel.
- **Due dates.** `due` is UTC ISO 8601. A date without a time means 09:00 in the user's time zone. The time zone is in `trelloReadMember` (`get_me`) → `prefs.timezone` and can be empty.
- **Labels by name.** `list_labels` returns `name` and `color`. Match names exactly, ignoring case and spaces.
- **Retries.** If a write fails, read the card back with `trelloReadCard` `get` before trying again, and only add what is missing. Blind retries create duplicates.
