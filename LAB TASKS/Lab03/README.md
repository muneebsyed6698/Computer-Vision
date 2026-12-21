# Lab 03 - Geometric Transformations

**Files:** `Lab 03 Tasks.pdf` (tasks), `Lab03_Tasks.ipynb` (solution), `data/`, `outputs/`

| Task | Transformation | Check |
|---|---|---|
| 1 Fingerprint | 2x2 scale x3 with centering offset | Center maps to (199.5, 199.5), the screen center |
| 2 Satellite | 2x2 rotation on an enlarged canvas | No corners lost |
| 3 Barcode | 2x2 shear | All bars decode correctly |
| 4 Treasure map | 3x3 translation (+150, +80) | X is back on screen |
| 5 Microchip | Rigid, one 3x3 matrix | `R^T R = I`, det = 1, remaining angle 0 |
| 6 Blueprint | Similarity, one 3x3 matrix | Angles preserved, scale 3.33 |
| 7 Glitched image | Affine from 3 points, 6x6 system | Same as `cv2.getAffineTransform` |
| 8 Sidewalk art | Homography from 4 points, 8x8 system | Same as `cv2.getPerspectiveTransform` |
| 9 Stadium | Homography stitching of two views | Views differ by 1.5 / 255 in the overlap |
| 10 Forger | Scale, then rigid, then projective | Corners land exactly on the frame |

**Two ideas to remember**
- To transform about a point `c`, use `T(c) M T(-c)`. Read it from right to left.
- In Task 4 the X is hidden to the *left and up*, so the map moves *right and down*: both values are positive.

**Inputs:** the fingerprint, barcode, map, chip, blueprint, chalk art, pitch and museum wall are drawn in the notebook with known distortions, so each fix can be checked. For your own photos in Tasks 7 to 10, replace the image and the point coordinates.
