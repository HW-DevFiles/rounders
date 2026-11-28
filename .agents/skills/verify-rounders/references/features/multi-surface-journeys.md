# Multi-surface journeys

## Sub-features

- Difficulty → race → pause → title retains field.
- Race → Results → Race Again → Title.
- Touch geometry survives scrolling and landscape reversal; input mode changes survive navigation.

## How to get to it (user POV)

Use the normal Title, race HUD, pause menu and receipt in sequence.

## Driving it with driver.py

1. On Title toggle Regular; start, wait past countdown, pause, compare frozen ticks, resume and compare advancing ticks. Restart, verify reset; quit and confirm Regular label. Relaunch normally and confirm Errand default.
2. Run the Results receipt sequence, verify six rows/seed then Race Again and Title. Contrast fixed seed and fresh unseeded restarts.
3. Deliver all four touch zones before/after scrolling and orientation reversal; capture debug counters, HUD and Hand locations. Use physical controller then mouse/touch and verify prompts and pause navigation continue working.

Use feature-file assertions/captures inside one plan per journey. Run doctor before and after, re-launching if the test framework has terminated the app. Finish with cleanup and retain external proof paths.

## Gotchas

Background/relaunch is not saved-game continuation. Physical controllers, simultaneous multi-touch and all route/Knack outcomes need explicit coverage or skip reasons. A virtual controller self-test and autoplay are closest automated checks, not replacements for those paths.
