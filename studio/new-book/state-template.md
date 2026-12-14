# State after Ch.N (<POV>, <week and date>)
<!-- prose: 300 words max, same headings as the previous state -->

## Where things stand
## Characters: emotional state and active goal
## Facts established
## Open threads / hooks
## Intimacy beats used

## Ledger
<!-- copied forward every chapter; `python tools/check_state.py books/<slug> N` compares it with the last state -->
```yaml
ledger:
  leads:                     # where each lead is at the END of the chapter; `how` is required when it changed since last chapter
    Alice: {where: "Southwark flat", how: "night bus from Piccadilly"}
    Benedict: {where: "Chelsea townhouse"}
  objects:                   # things that exist once or are counted; copies_ok: true only when a second one is made on the page
    - {id: strongbox_key, where: "Alice's coat pocket", status: whole, count: 1}
  spent: [first_strike]      # one-time events that have happened; append-only; the outline's `once:` ids
  threads:                   # plants not yet paid off; closed needs closed: N
    - {id: bank_letter, opened: 1, status: open}
  retired: []                # [{id: old_drawer, why: "burned in Ch.5"}] for an object that leaves on purpose
```
