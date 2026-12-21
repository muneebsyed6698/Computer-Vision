# Task 1 - Chest X-Ray Enhancement

Input: `data/sample_xray.png` (synthetic, underexposed)

| Step | Method | Effect |
|---|---|---|
| 1 | Histogram equalization | Spreads the dark levels (raw range 0-98) over 0-255 |
| 2 | `COLORMAP_JET` | Turns small intensity steps into visible hue changes |
| 3 | Gray-world color balance | Scales each channel to the same mean, removing a cast |
| 4 | Threshold at 215 | Keeps the densest 15% of pixels |
| 5 | Log transform of the raw image | Opens the dark background and shows the chest outline |
| 6 | Gamma 0.7, 0.5, 0.35 | 0.5 chosen: lungs readable, bones still distinct |

Equalization, log and low gamma also amplify noise in dark areas. The images are visual aids, not measurements.
