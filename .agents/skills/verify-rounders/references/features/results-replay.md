# Results and replay

## Sub-features

- Six placement rows, YOU/AI, finish time or DNF, Bonk count and seed receipt.
- Race Again and Title. Fixed-seed replay or fresh unseeded round.

## How to get to it (user POV)

Finish a round. The receipt appears after all finish, ten seconds after Clem finishes, or at the three-minute limit. Choose Race Again or Title.

## Driving it with driver.py

Use `launch` operation with `args: ["-autoplay","-seed","42"]` for the deterministic supplemental drive. Assert `results.title` with `timeout: 150`, `results.seed` contains `Seed 42`, capture six rows and verify Clem/Bap/Tuppence/Humbug/Bobbin/Pumice, times, no DNF for this fixture. Tap `menu.again`; assert `race.pause`, then pause → `menu.title`, assert Title. Also drive a manual Title-start race to Results; a DNF is valid when the time limit is reached. Compare receipt seed against starting debug seed.

Without -seed, restart a round and compare debug seeds: they should differ. Process relaunch returns to Title, with Errand and no receipt; there is no race-save round trip.

## Gotchas

Autoplay is a bot demonstration; it does not prove manual completion or a selected Regular field. Compare fixed-seed outputs only with the same field and input stream. Result logging is supplemental; inspect the rendered receipt too.
