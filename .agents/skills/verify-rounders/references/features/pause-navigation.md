# Pause and round navigation

## Sub-features

- Pause freezes simulation; Resume continues.
- Restart Round resets countdown/tick and retains chosen difficulty.
- Quit to Title returns to setup. Backgrounding pauses a live race.

## How to get to it (user POV)

During a race tap the pause icon at upper right. Choose Resume, Restart Round, or Quit to Title.

## Driving it with driver.py

Start via `menu.race`, wait 4 seconds, capture `debug.input` tick. Tap `race.pause`, assert `menu.resume`, capture; wait 2 seconds and capture again: tick must match. Tap `menu.resume`, wait 2 seconds and capture: tick must advance. Pause → `menu.restart`; capture a reset tick/countdown with `seed:42` in a fixed-seed run. Pause → `menu.title`; assert `menu.race`. Select Regular before starting and confirm title still says Regular after this round trip.

For backgrounding, press simulator Home using the simulator UI, then reopen the app on the owned device; require the pause menu. Report this manual path separately.

## Gotchas

Countdown includes negative ticks. Do not infer a frozen simulation merely from a static pause overlay. Restart uses a fresh seed unless -seed was passed. Standalone tap commands add Xcode startup time; use one plan.
