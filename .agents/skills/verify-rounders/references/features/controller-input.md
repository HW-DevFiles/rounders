# Controller and input modes

## Sub-features

- Touch/mouse, hardware keyboard fallback, generic extended gamepad polling.
- Cross Hop; Circle/down Tuck/Plonk; shoulders/triggers Hands; Triangle Pause.
- D-pad/stick menu selection, Cross confirm, Circle back; prompts follow last device.
- Last-used controller disconnect pauses where the OS reports it.

## How to get to it (user POV)

Connect a controller and keep the owned simulator focused. Use D-pad to choose and Cross to confirm; Triangle pauses during racing. Touch remains usable.

## Driving it with driver.py

Launch -inputDebug; `debug.input` should contain `virtual:ok` from existing snapshot self-tests. This is supplemental mapped-input evidence. With real hardware, record Cross/Circle/L1/L2/R1/R2/Triangle, D-pad/stick, prompt changes, then touch the pause icon and Resume. Inspect `padSeen`, input names and menu transitions. Disconnect the last-used controller and verify pause if the OS reports removal.

Keyboard fallback: Space/W/Up Hop, S/Down Tuck, Q/E Hands, P/Esc Pause, Up/Down menu, Space/Enter confirm. Test only when simulator forwarding works. Existing `RoundersUITests/TouchZoneTests` provide snapshot-controller and orientation-zone regression coverage on the owned UDID.

## Gotchas

Permanent virtual controller count does not prove a physical pad. Simulator may not forward Options or physical disconnect; Triangle is the closest real pause path. This driver has no controller injection or hardware-key command; name physical/keyboard checks as manual or skipped with the precise blocker.
