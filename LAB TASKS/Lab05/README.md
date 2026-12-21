# Lab 05 - Image Segmentation

**Files:** `Lab 05 Tasks.pdf` and `Image Link - Lab 05 Tasks.pdf` (tasks), `Lab05_Tasks.ipynb` (solution with all written answers), `data/`, `outputs/`

| Task | Chosen parameters | Result |
|---|---|---|
| 1 Uneven document | Adaptive Gaussian, block 21, C=8 | Readable everywhere; global thresholds fail at the dark bottom left |
| 2 Adaptive strategy | 18 combinations tested | Gaussian, 21, 8 is the most legible |
| 3 Otsu | Automatic | T = 162; follows contrast and brightness changes |
| 4 Color sorting | H 100-130, S >= 90, V >= 60 | All 3 blue candies |
| 5 Canny | 3 pairs; (50, 150) saved | Complete outlines |
| 6 Region growing | Seed (265, 170), T = 45 | Bright lesion isolated |
| 7 Watershed | 0.6 x max distance | 24 coins (plain counting gives 1) |
| 8 Watershed tuning | 5 experiments | Useful range about 0.45 to 0.8 |
| 9 K-Means | K = 2, 4, 6 | RMS difference 29.6, 19.3, 15.5 |
| 10 Unknown image | Otsu, HSV, region growing | Region growing best: 93% of its mask is on the dog |

**Images:** sudoku, smarties, coins, brain MRI and dog match the image list. Task 9 uses a fireworks photo instead of `dog.jpeg`, which is used in Task 10.
