# Task 3 - Real-Time Echocardiogram Analysis

Input: `data/echo_sample.mp4` (synthetic, 90 frames at 30 fps)

## Running the video loop
1. Open `realtime_echo.ipynb` in this folder and run all cells.
2. A window opens with the raw video on the left and the enhanced one on the right.
3. Press **q** in that window to stop.

On a machine without a display, such as Colab, set `SHOW_WINDOW = False`. The result is always saved as `output/side_by_side.mp4`.

## Pipeline for each frame
Equalize, log, gamma 2.2, `COLORMAP_JET`, gray-world color balance.

Log and gamma run before the color map because they act on intensity. Applied to JET colors they would change the hues. Gamma is above 1 to push bright backscatter down.

**Speed:** about 23 ms per frame on the test machine, within the 33 ms available at 30 fps.
