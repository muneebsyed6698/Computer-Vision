# Lab 06 - Hough, SIFT, Wavelets and Boundary Detection

**Files:** `Lab 06 Tasks.pdf` (tasks), `Lab06_Tasks.ipynb` (solution), `data/`, `outputs/`

| Task | Method | Result |
|---|---|---|
| 1 Screen detection | Canny + `HoughLinesP` at each known station | 6 of 6 screens found; a simulated off and a missing screen are both reported |
| 2 Asset tracking | SIFT, ratio test, RANSAC homography | Workstation, monitor, Mac mini and keyboard found; an unrelated image is rejected |
| 3 Sensor anomalies | Haar wavelet denoising, residual limit | 7 of 7 injected faults, 0 false alarms at 4 sigma |
| 4 Object in video | SIFT on every frame | Found in all 72 frames with rotation, scaling and occlusion |
| 5 Panorama | SIFT + homography, blended seams | 3 views stitched |
| 6 Lane detection | Top-hat, Canny, `HoughLinesP` | Markings and driving lane on 2 road photos |
| 7 Coin counting | `HoughCircles` | 24 of 24 coins, 12 of 12 whole candies |
| 8 Security zone | New edges inside the zone | Alarm while the object is inside, no false alarms |

## Running
- Tasks 4 and 8 open a video window. Press **q** to close it. Set `SHOW_WINDOW = False` on a machine without a display.
- **Webcam:** set `VIDEO_SOURCE = 0` in Task 4 or 8. In Task 4 also change `obj` to a photo of your object. In Task 8 keep the zone empty for the first 5 frames.
- **Own panorama:** replace the files in `data/pano/`, named in left-to-right order.

## What is simulated
The video clips, the panorama views, the sensor data and the faults in Task 1 are generated, so results can be checked against known answers. Real footage will be harder. In Task 2 the reference was cut from the same room photo, which makes matching easier than usual.

In Task 6 the driving lane is right on both roads, but on `image2.jpg` the white edge lines are each counted twice, so it reports 5 markings where there are 3.

The station corners (Task 1) and road regions (Task 6) are set by hand for these photos and must be changed for another camera.
