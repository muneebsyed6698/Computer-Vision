# Lab 01 - Introductory Computer Vision

**Files:** `Lab 01 Tasks.pdf` (tasks), `Lab01_Tasks.ipynb` (solution), `data/`, `outputs/`

| Task | What it does |
|---|---|
| Part 1 | Installs the libraries and checks that they work |
| 1 Grocery manager | `GroceryManager` class with add, remove, view and total; rejects bad input and unknown items |
| 2 Student records | Nested dictionary, `top_student()` and `search_by_major()` |
| 3 Safe loading | `if image is None` check, BGR to RGB |
| 4 Canvas | 800x800 target with 5 circles and a bounding box; center is (400, 400) |
| 5 Blur and ROI | 25x25 Gaussian blur, 300x300 crop from the exact center |
| 6 Alpha blending | Semi-transparent blue strip over the bottom 20%, with a title |
| 7 Thresholding and rotation | Global against adaptive, then 45 degrees at scale 0.8 |
| 8 Bitwise masking | Hexagon from image 1 placed into image 2 |
| 9 Pandas profiling | `.describe()` for the R, G and B channels |

**Worth knowing for Task 7:** a scale of 0.8 is not quite small enough to keep the corners at 45 degrees (about 0.71 is needed for a square). The notebook shows the requested version and one on a larger canvas where nothing is cut.

**Run:** open the notebook in this folder and choose *Run All*. To use your own picture in Task 3, put it in `data/` and change `image_path`.
