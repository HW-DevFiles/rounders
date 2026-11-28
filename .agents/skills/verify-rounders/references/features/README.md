# Rounders feature map

Behavior inventory for this branch's one-course offline iPhone demo.

## Baseline preconditions

- Xcode plus iOS runtime; driver-owned landscape iPhone simulator, fresh `launch`, then passing `doctor`.
- Use `D=.agents/skills/verify-rounders/driver.py`. All plans/proof live under `/tmp` or your external task folder.
- Normal start uses Title. Add `-inputDebug -seed 42` for observations; repeat visual checks without diagnostics when checking layout. `-uiTest` skips Title; `-autoplay` delegates Clem to a bot.
- No login, network service, saved progression, loadout picker, other courses, or paid capability exists.
- User input goes through XCTest taps/holds; accessibility identifiers are preferred. Never call internal handlers as proof.

## Proof and skip reporting

Report action, expected result, observed result, manifest fingerprint/UDID, and exported attachments/xcresult/log paths. Include trigger and stable end-state captures in the same drive. Verify accessibility/debug state as well as pixels. Cover reachable modes and success/back/restart paths affected by the change. Do not invent error dialogs or persistence the app lacks.

Explicitly name skipped paths and whether hardware, simulator forwarding, native-driver limits, or time blocked them. Physical controller checks require hardware; the closest automated path is existing snapshot-controller coverage. Touch-zone counters prove delivery, not successful jumping or Knack damage. Autoplay proves race completion, not manual controls.

## Full sweep order

Walk top to bottom, then finish journeys. Feature files share exactly four H2s.

## Entry and navigation

- [Title and difficulty](title-difficulty.md)
- [Pause and round navigation](pause-navigation.md)

## Racing

- [Race movement and course](race-movement.md)
- [Hands, Knacks, and recovery](hands-recovery.md)
- [Results and replay](results-replay.md)

## Input and integration

- [Controller and input modes](controller-input.md)
- [Multi-surface journeys](multi-surface-journeys.md)
