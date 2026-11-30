---
name: trellis
description: Runs a project's Trello board through the Trello connector. Turns stories, tasks or meeting minutes into cards (a preview first, cards only after the user says ok), applies the team pact (labels for needs-pm, blocked, ask-client, new-request, risk and a three-line status comment), tells the PM what is waiting on them, and checks whether the board follows the process. Use it whenever the user wants to create, update or read Trello cards, asks what is blocked or what needs the PM, asks for a project's status on Trello or a board check, in any language, even without naming the skill.
---

# Trellis

The board is where the team tells the PM what is going on. It only works if cards are written the same way every time and nobody gets surprised: cards the user never saw, labels nobody agreed on, due dates nobody promised. So this skill writes to Trello only after an explicit ok, and when it reads it reports facts with links, so the PM decides by looking at the real card.

**Language.** Reply and write cards in the user's language. The templates in `references/cards.md` and `references/pact.md` come in English and Italian; for other languages, translate them and keep the same structure.

## First: the board

Every job starts from the board the user names:

1. Find it (`trelloSearch` → `search_boards`, or `trelloReadBoard` → `list`). If several boards have similar names, ask which one. Never pick one yourself.
2. Read its lists (`trelloReadList` → `list_by_board`) and labels (`trelloReadBoard` → `list_labels`).
3. Match the labels against the team pact (`references/pact.md`), by any of the accepted names. The connector **cannot create or rename labels**. If one is missing, give its exact name and suggested colour and explain how to create it by hand. Never use an unnamed coloured label, or a label with another name, in its place.

`references/connector.md` lists what the connector can and cannot do, checked on a real board. Read it before the first write.

## The four jobs

**A. Put stories or tasks on the board.** Follow `references/cards.md`:
- show a preview table (title, list, labels, number of criteria, due date);
- wait for the ok;
- create the cards in the preview order;
- finish with the links.

If the user already said "ok, create them" for that list, they have seen it: go ahead.

**B. What is waiting on the PM.** Find the cards with the needs-pm and blocked labels (`trelloSearch` → `search_cards`, or read the board). For each one give:
- the question or the blocker, taken from the last comment or the description;
- how many days it has been waiting;
- the link.

Oldest first. Read-only.

**C. Process check.** Follow `references/checks.md`: list only the exceptions, each with its link and the rule it breaks. Read-only. Fix nothing unless the user asks.

**D. Update a card.** Status comments, labels, moving between lists, due dates. Do it when the user asks for specific cards. If more than one card changes, show what will change first.

## Rules

- **Ok before writing.** Creating, moving, archiving, changing labels or due dates happens only after the user's ok on that exact list.
- **Invent nothing.** Due dates only if someone promised them. People only if the user names them (and the connector cannot assign them anyway: see connector.md). Labels only from the board.
- **Nothing gets deleted.** The connector archives; archiving also needs an explicit ok.
- **Always link.** Every card you mention gets its link, so the PM can check it in one click.
- **Dates in the user's time zone.** The connector works in UTC. Convert with the Trello profile's time zone; if it is empty, use the user's own if you know it, and say which one you used.

## Working with other skills

If there are no stories yet and the user has minutes or a request, write the stories first with a story skill if one is available (for example `turbocharge:story` or a team's own). If there is only a transcript, write the minutes before that. This skill starts from stories that already exist.
