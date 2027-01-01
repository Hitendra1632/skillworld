# Move check

Checked on sheet.png, after the last change. "Near" is the distance from the camera to the closest object; above 0 means it is never inside one.

| Picture | Second | Main subject visible | Camera height | Near | Anything wrong |
|---|---|---|---|---|---|
| 1 | 0.00 | Yes | 0.5 m | 2.5 m | No. Close on the front wheels as planned, so the roof is cut off |
| 2 | 0.53 | Yes | 0.5 m | 2.8 m | No. Close on the front wheels as planned, so the roof is cut off |
| 3 | 1.06 | Yes | 0.6 m | 2.2 m | No. Close on the front wheels as planned, so the roof is cut off |
| 4 | 1.59 | Yes | 0.8 m | 1.4 m | No. Close on the front wheels as planned, so the roof is cut off |
| 5 | 2.12 | Yes | 1.1 m | 2.2 m | No. The edge of the roof is cut off |
| 6 | 2.65 | Yes | 1.3 m | 3.2 m | No. The edge of the roof is cut off |
| 7 | 3.18 | Yes | 1.8 m | 4.5 m | No |
| 8 | 3.71 | Yes | 2.7 m | 5.7 m | No |
| 9 | 4.24 | Yes | 4.6 m | 2.4 m | No |
| 10 | 4.78 | Yes | 7.5 m | 5.7 m | No. A street lamp passes at the left edge and does not hide the tram |
| 11 | 5.31 | Yes | 10.8 m | 14.7 m | No |
| 12 | 5.84 | Yes | 14.1 m | 23.7 m | No |
| 13 | 6.37 | Yes | 16.8 m | 21.1 m | No |
| 14 | 6.90 | Yes | 18.2 m | 20.4 m | No |
| 15 | 7.43 | Yes | 18.3 m | 20.4 m | No |
| 16 | 7.96 | Yes | 18.0 m | 20.5 m | No |

## What was fixed

1. Round 1: a street lamp filled the corner at 4.8 seconds, the driver was hidden by the roof, and the city was cut off at the end. The camera now passes between the lamps, the driver sits lower and the camera ends farther back.
2. Round 2: the tram touched the bottom edge at the end. The camera path was changed again.
3. Round 3: the tram is clear of the edges. One more correction to the path followed: the camera now slows until it is almost still at the end, instead of drifting along with the tram.

## The change you asked for

"Lower and closer at the start." The camera starts at 0.5 m instead of 0.9 m, and 2.5 m from the nearest part of the tram instead of 3.1 m. All 192 frames were compared with the older version: only frames 1 to 48 (0.0 to 2.0 seconds) changed. The older version is kept as scene-v1.html.
