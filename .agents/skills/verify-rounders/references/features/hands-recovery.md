# Hands, Knacks, and recovery

## Sub-features

- Parcels fill Left then Right Hand; full inventory wastes pickups.
- Paper Dart, Overdue Bill, Drawing Pins, Gum Patch, Bubble Mailer, Tamper Seal, Tailwind, First Class.
- Shared half-second lockout, valid-target gating, edge-triggered use.
- Bonk recovery at Anchor, retained Hands, temporary invulnerability, third-Bonk advance.

## How to get to it (user POV)

Collect yellow parcels on the course. Tap either bottom yellow Hand circle to use its item. Hazards/pits can Bonk you back to an Anchor.

## Driving it with driver.py

Capture empty `hand.left`/`hand.right` labels, then collect a parcel through actual racing and capture its name/icon. Hold briefly at x=200/frameWidth, y=(frameHeight-78)/frameHeight for Left Hand, or x=(frameWidth-200)/frameWidth for Right Hand. Capture `zoneCounts` third/fourth entries and inventory before/after consumption. Show the attack, speed, guard or trap effect in the same recording; an input counter alone is insufficient. Try holding rather than repeated tapping and show no repeated firing. Try an empty Hand and verify no item appears.

For recovery, record a pit/hazard contact, return to an Anchor, inventory retained, and resumed movement. Compare positions and Hands before/after. Repeat at the same Anchor for third-Bonk advance when reachable.

## Gotchas

Hand labels allow inspection but have hit-testing disabled: use coordinates. Dim can mean empty, cooldown, or no valid target. Paper Dart requires an ahead rival. Items are course pickups, not a selectable loadout. Random pickups mean each of eight effects may require another seed/run; name unobserved effects. Do not count bots using an item as Clem-input coverage.
