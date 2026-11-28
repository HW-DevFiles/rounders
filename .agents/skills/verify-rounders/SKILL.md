---
name: verify-rounders
description: Build and drive Rounders on a checkout-isolated iPhone simulator, reject stale builds, inspect accessibility, and capture behavior proof with simctl and XCUITest.
---
# Verify Rounders

Use this skill for real UI verification, screenshots, and regression sweeps of the iPhone app. Requires Xcode, Python 3, and an installed iOS runtime; no accounts, API keys, paid services, or third-party drivers.

## Pick a flow

- Main checkout: use this driver; it creates its own simulator, never `rounders-demo`.
- Isolated checkout: use the same commands from that tree. The resolved checkout path hashes to a different simulator name and `/tmp/rounders-verify-<hash>` build/evidence folder.
- Each checkout supports one sequential driver session. Do not run concurrent commands in the same checkout. Separate checkouts have separate simulators and DerivedData. Never pass `booted` or another lane's UDID.

## Quick start

From the repository root (the driver also resolves its own root):

```sh
D=.agents/skills/verify-rounders/driver.py
python3 "$D" launch -inputDebug -seed 42
python3 "$D" doctor
python3 "$D" drive /tmp/rounders-plan.json
python3 "$D" screenshot /tmp/rounders-proof.png
python3 "$D" cleanup
```

`launch`/`restart` build a scratch copy of the actual app and local packages, install it, and relaunch only the owned simulator app. They never edit app source or the existing test suite. Xcode/simulator commands may need sandbox escalation. Stop if a runtime is missing; install it through the environment owner.

## Doctor

Run after launch and before collecting proof. Nonzero means stop: source-content fingerprint changed (including resources/config/project/driver), installed executable differs from the recorded built executable, wrong checkout/simulator identity, simulator stopped, or app absent from its simulator process list. Rebuild with `launch` after source edits. The manifest prints root, source fingerprint, binary fingerprint, and UDID. A successful compile alone does not establish the installed instance is current.

## Command surface

`python3 "$D" help` is canonical.

- `launch|restart [app arguments...]`: fresh build and launch; no arguments starts at Title. `-inputDebug -seed 42` enables existing diagnostics and deterministic seeds. `-autoplay` bypasses Title and uses a bot; label that evidence separately.
- `doctor`: validate source/build/installed app/instance/process.
- `screenshot /absolute/outside-repo.png`: current simulator screen.
- `snapshot`: XCUITest accessibility tree and screenshot attachments.
- `tap accessibility.identifier`: actual XCTest tap, before/after captures.
- `hold normalizedX normalizedY seconds`: actual touch hold, e.g. `0.85 0.45 0.2` for Hop.
- `drive /tmp/plan.json`: sequence operations in one XCTest session; prefer this for coherent proof.
- `cleanup`: shut down and delete only the recorded, name-checked simulator. Keeps proof/logs in `/tmp`; no worktree operations.

Plans are JSON arrays:

```json
[
  {"op":"launch","args":["-inputDebug","-seed","42"]},
  {"op":"assert","id":"menu.race"},
  {"op":"capture","name":"title"},
  {"op":"tap","id":"menu.race"},
  {"op":"assert","id":"race.pause"},
  {"op":"tap","id":"race.pause"},
  {"op":"assert","id":"menu.resume"},
  {"op":"capture","name":"paused"}
]
```

Other operations: `assert` accepts `contains` (accessibility label substring) and `timeout` seconds; `hold` accepts `x`, `y`, `seconds`; `orientation` accepts `value: left|right`; `wait` accepts `seconds`. There are no text fields in this app. XCTest terminates the app at teardown on the tested runtime. A standalone command uses `activate`, which launches Title if no app is running. Use one `drive` plan for a whole interaction sequence and capture snapshots inside that plan; separate tap/snapshot calls cannot preserve the previous test’s state. `launch` followed by `doctor` or simctl `screenshot` keeps the app live. Xcode orchestration takes seconds between commands. Test runs disable parallel testing to avoid simulator clones.

Every drive exports screenshot/tree attachments beside its `.xcresult` and prints their paths. XCTest activity records retain each trigger and assertion. `build-for-testing` and `test` logs are in the same external state folder. For console diagnosis, use `xcrun simctl spawn <manifest UDID> log show --last 5m --predicate 'process == "Rounders"'`; results log `ROUNDERS_RESULT`. There is no network/account backend; do not fabricate network proof.

## Proof bar

Read [the feature map](references/features/README.md) and the relevant area first. Drive production menus/touch controls; do not invoke model handlers or mutate state to make screenshots. Capture the trigger and stable result together as XCTest activities plus paired screenshots/tree attachments, or a simulator recording (`simctl io <owned UDID> recordVideo /tmp/proof.mov`, stop with SIGINT).

Verify side effects: debug tick freezes/resumes, restart resets the round, difficulty survives menu navigation but resets on process relaunch, seed is retained only when explicitly supplied, Results has six rows and appropriate finish/DNF values. Pixels alone and “look, it opens” are insufficient. Name every untested/unreachable path and blocker; cover the closest real path. Autoplay and virtual controller tests do not prove human touch skill or physical controller forwarding.

## Driving conventions

Prefer stable identifiers in accessibility snapshots. SpriteKit terrain is rendered, not an accessible DOM: pair images with HUD/debug labels and actual touch actions. Hand visuals are not tappable accessibility buttons; use their screen positions as documented in the feature map. Wait on identifiers with `assert`; use bounded waits only to sample advancing simulation. Record seed, mode, runtime, checkout fingerprint, diagnostics flag, and evidence paths. Keep proof outside the repo. Finish broad sweeps with [multi-surface journeys](references/features/multi-surface-journeys.md).
