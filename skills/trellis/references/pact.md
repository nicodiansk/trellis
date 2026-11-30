# The team pact

A PM follows many projects and sees only what is written down. The pact is five labels and three habits that everyone uses the same way. Teams can change the names: edit the "Also matches" column, or add a row, and the skill will follow.

## The labels

| Role | Default name | Also matches | Colour | When it goes on | What the comment says |
| --- | --- | --- | --- | --- | --- |
| needs-pm | needs-pm | serve-pm | pink | A decision or an answer from the PM is needed | The question, in one line |
| blocked | blocked | bloccato | red | The card cannot move | Blocked by what or whom |
| ask-client | ask-client | chiedere-al-cliente | yellow | An answer from the client is needed | The question for the client |
| new-request | new-request | nuova-richiesta | sky | The client asked for something not planned | Who asked and when |
| risk | risk | rischio | orange | Something could go wrong | What, and what happens if it does |

Whoever works on the card puts the label on; whoever solves it takes it off.

**Which names to use.** If the board already has some of these labels, use the naming it uses. If it has none, suggest the names in the user's language: the default names in English, the "Also matches" names in Italian.

**When creating cards from stories,** suggest:
- **ask-client** if the story has open questions for the client;
- **needs-pm** if it has a decision that belongs to the PM;
- **new-request** if the story is marked as one;
- **risk** if there is an open technical doubt, such as a volume nobody has tested.

These are suggestions: the user confirms them in the preview.

## The three habits

1. **Status in three lines**, as a comment on the card. When the user asks to update a status, use this format, in their language:

   ```
   Done: …
   Next: …
   Blocked by: … (or: nothing)
   ```

   ```
   Fatto: …
   Prossimo: …
   Bloccato da: … (oppure: niente)
   ```

2. **Files live in the shared folder, not in chat.** The card description links to the file; it does not hold a copy.
3. **Ask the project before asking the PM.** Not about Trello directly, but it is why cards must be complete: whoever looks for an answer should find it there.

## If the board has no pact labels

Say so before anything else, in this form:

> The board is missing the pact labels: needs-pm, blocked, … The connector can't create them. They take a minute in Trello: board › ⋯ › Labels › Create a new label, with these names and colours: …

Then it depends on the job:
- **Read-only jobs** (process check, what is waiting on the PM): go ahead with the rules that don't need labels, and say which ones you could not check. No need to ask.
- **Jobs that write** (cards, updates): ask whether to go ahead without labels or wait until they exist.
