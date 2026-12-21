# Lab 02 - Medical Imaging

**Files**
- `Lab 02 Tasks.pdf`: the tasks
- `StudentName_Medical_Imaging_Portfolio/`: the solution, in the folder layout the PDF requires
- `make_sample_data.py`: creates the sample inputs

## Before you submit
1. **Replace the sample data.** The Kaggle datasets need an account, so the bundled X-ray, CT, MRI and echo files are **synthetic drawings, not real scans**. Download a few real samples from the links below, save them under the same file names, and run the notebooks again. The comments about the pictures describe the synthetic samples, so check them against your own results.
2. **Rename** `StudentName_Medical_Imaging_Portfolio` using your name.

| File to replace | Dataset |
|---|---|
| `Task_1_Chest_XRay/data/sample_xray.png` | [Chest X-ray](https://www.kaggle.com/datasets/sachinkumar413/covid-pneumonia-normal-chest-xray-images) |
| `Task_2_Cardiac_Fusion/data/ct_slice.png` and `mri_slice.png` (a matched pair) | [Heart CT and MRI](https://www.kaggle.com/datasets/ziya07/heart-ct-and-mri-dataset) |
| `Task_3_Echo_Analysis/data/echo_sample.mp4` (a short clip) | [EchoNet-Dynamic](https://www.kaggle.com/datasets/manojkumarcs28/echonet-dynamic-by-stanford-university) |

EchoNet clips are often `.avi`. OpenCV reads them too: change `VIDEO` at the top of the notebook.
