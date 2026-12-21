# Task 2 - Cardiac CT and MRI Fusion

Input: `data/ct_slice.png`, `data/mri_slice.png` (synthetic, aligned)

**Pipeline:** equalize each image, color map (CT in BONE, MRI in HOT), weighted fusion, log, gamma 2.5.

## Weighting logic
Edge retention is the correlation between the edges of the fused image and those of each source.

| CT / MRI | CT edges kept | MRI edges kept |
|---|---|---|
| 0.5 / 0.5 | 0.879 | 0.869 |
| 0.6 / 0.4 | 0.925 | 0.834 |
| **0.7 / 0.3** | **0.960** | **0.795** |
| 0.8 / 0.2 | 0.983 | 0.753 |

0.7 / 0.3 keeps nearly all CT edges and still shows the MRI tissue differences. The weights add up to 1, so the sum cannot overflow.

## Result
- The fused image relates well to both sources (0.831 to CT edges, 0.768 to MRI edges). Plain CT reaches only 0.527 for MRI edges.
- Log and gamma added no pure black or white pixels: 16.9% black before and after (empty background), 0% white.
- Fusion needs aligned slices. Resizing two unrelated images does not align them.
