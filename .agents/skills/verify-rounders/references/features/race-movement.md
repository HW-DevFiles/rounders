# Race movement and Laundry Lane

## Sub-features

- Automatic running; hold Hop for variable height.
- Tuck under arches, Plonk in air, Plonk-roll after a sufficient fall.
- Three route forks, hazards, pits, Anchors, scrolling camera and six-runner HUD.
- Synthesized local-player event sound effects.

## How to get to it (user POV)

Choose LET’S ROUND. Hold the right half away from the Hand circle to Hop; hold the left half to Tuck/Plonk. Reach the finish on Laundry Lane.

## Driving it with driver.py

Launch `-inputDebug -seed 42` through Title. Capture countdown and running HUD. In a single plan use `hold` at (0.85,0.45) for 0.15 seconds, then (0.15,0.45); inspect `debug.input` for `seen:hop`, `down` and increasing first two `zoneCounts`. Capture visible jump/tuck and tick progression; repeat after camera scrolling and with `orientation` right. Terrain is visual: demonstrate clearing a gap, tucking an arch and route choice in screenshots/recording, rather than claiming counters prove physics. Compare short and longer holds in separate fresh rounds. Listen for local-player event effects with simulator audio enabled; note audio as manual coverage because PNG/tree captures cannot prove sound. Attempt Plonk from a jump/fall; show landing and subsequent motion.

Closest deterministic course-completion evidence is the Results autoplay path; label any untraversed manual forks.

## Gotchas

Mouse is one finger; no simultaneous holds. A touch keeps its original action until release. Timing depends on simulator speed and interruptions. Coordinate samples are normalized to the landscape app frame. Generic holds cannot prove all seven route variants; use the simulation suite as supplemental evidence, not UI proof.
