---
name: race-pacing
description: Calculate even running or swimming splits, target pace, and finish time for a supplied distance.
---

# Race pacing

Confirm distance and units. Convert the distance to metres and time to seconds. From this directory run python3 scripts/calculate.py SPORT METRES with either --seconds TOTAL or --pace SECONDS_PER_UNIT. The pace unit is a kilometre for running and 100 metres for swimming. Use 1609.34 m per mile and 21097.5 m for a half marathon. Report the even-pace target and the requested cumulative splits. These times assume constant pace.

Example: run 10000 --seconds 3120 gives 5:12/km, 26:00 at halfway and 52:00 at the finish.
