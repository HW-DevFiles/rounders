# Title and difficulty

## Sub-features

- Title branding, Laundry Lane field description, control hints.
- Default Errand; Difficulty toggles Regular and back.
- LET’S ROUND starts a six-runner countdown.

## How to get to it (user POV)

Launch normally. Select Difficulty to change the field, then LET’S ROUND.

## Driving it with driver.py

Full-file drive: `python3 "$D" drive /tmp/title-plan.json` with:

```json
[
 {"op":"launch","args":["-inputDebug","-seed","42"]},
 {"op":"assert","id":"menu.difficulty","contains":"Errand"},
 {"op":"capture","name":"default-title"},
 {"op":"tap","id":"menu.difficulty"},
 {"op":"assert","id":"menu.difficulty","contains":"Regular"},
 {"op":"capture","name":"regular-title"},
 {"op":"tap","id":"menu.difficulty"},
 {"op":"assert","id":"menu.difficulty","contains":"Errand"},
 {"op":"tap","id":"menu.race"},
 {"op":"assert","id":"race.pause"},
 {"op":"assert","id":"hud.rank","contains":"/ 6"},
 {"op":"assert","id":"debug.input","contains":"seed:42"},
 {"op":"capture","name":"started-round"}
]
```

The before-tap attachments plus field label changes and live rank/seed prove the full path.

## Gotchas

Difficulty is in-memory, not a saved preference. Autoplay and -uiTest bypass this entry; never use them as Title coverage.
