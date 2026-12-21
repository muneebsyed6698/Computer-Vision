"""Creates SYNTHETIC stand-ins for the three Kaggle datasets used in Lab 02.

The results are drawn phantoms, not patient images. They let the notebooks run without a Kaggle account.
Replace the files in each data/ folder with real samples (same file names) before submitting.

Run from the Lab02 folder:  python make_sample_data.py
"""
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).parent / "StudentName_Medical_Imaging_Portfolio"
rng = np.random.default_rng(42)


def ell(shape, c, ax, ang=0, blur=0):
    m = np.zeros(shape, np.float32)
    cv2.ellipse(m, c, ax, ang, 0, 360, 1, -1, cv2.LINE_AA)
    return cv2.GaussianBlur(m, (0, 0), blur) if blur else m


def mix(img, mask, value):
    return img * (1 - mask) + value * mask


def to_u8(img):
    return np.clip(img, 0, 255).astype(np.uint8)


def chest_xray(n=512):
    s = (n, n)
    img = np.zeros(s, np.float32)
    img = mix(img, ell(s, (256, 330), (225, 300), 0, 12), 150)                       # body
    lungs = np.maximum(ell(s, (160, 250), (72, 150), 6, 8), ell(s, (352, 250), (72, 150), -6, 8))
    img = mix(img, lungs, 52)
    img = mix(img, ell(s, (285, 330), (70, 85), -25, 9) * 0.85, 175)                 # heart
    img = mix(img, ell(s, (256, 520), (215, 105), 0, 8), 180)                        # diaphragm
    img += 60 * ell(s, (365, 345), (42, 46), 0, 16)                                  # hazy fluid, right of the image
    ribs = np.zeros(s, np.float32)
    for y in range(110, 400, 36):
        cv2.ellipse(ribs, (150, y + 42), (112, 46), 12, 185, 345, 1, 9, cv2.LINE_AA)
        cv2.ellipse(ribs, (362, y + 42), (112, 46), -12, 195, 355, 1, 9, cv2.LINE_AA)
    img += 34 * cv2.GaussianBlur(ribs, (0, 0), 1.5)
    img[:, 238:274] += 45                                                            # spine
    cv2.ellipse(img, (170, 112), (95, 24), -10, 190, 350, 215, 11, cv2.LINE_AA)      # collar bones
    cv2.ellipse(img, (342, 112), (95, 24), 10, 190, 350, 215, 11, cv2.LINE_AA)
    img = cv2.GaussianBlur(img, (0, 0), 1.2)
    return to_u8(img * 0.36 + rng.normal(0, 1.6, s))                                 # severe underexposure


def cardiac_pair(n=384):
    """CT and MRI drawn from the same geometry, so they are perfectly aligned."""
    s = (n, n)
    body, lungs = ell(s, (192, 200), (175, 140)), np.maximum(ell(s, (100, 190), (62, 88), 8), ell(s, (296, 200), (54, 80), -8))
    heart = ell(s, (205, 190), (76, 66), 25)
    lv, rv = ell(s, (228, 200), (30, 38), 25), ell(s, (172, 178), (24, 40), 35)
    scar = ell(s, (262, 214), (9, 20), 20, 2)
    bone = np.maximum(ell(s, (192, 292), (24, 20)), ell(s, (192, 72), (30, 7)))
    for a in np.deg2rad([200, 225, 315, 340, 20, 45, 135, 160]):
        bone = np.maximum(bone, ell(s, (int(192 + 163 * np.cos(a)), int(200 + 128 * np.sin(a))), (12, 6), np.degrees(a) + 90))

    ct = np.zeros(s, np.float32)
    for m, v in [(body, 105), (lungs, 18), (heart, 122), (lv, 138), (rv, 134), (bone, 240)]:
        ct = mix(ct, m, v)
    ct = cv2.GaussianBlur(ct, (0, 0), 0.7) + rng.normal(0, 4, s)                     # sharp, weak soft-tissue contrast

    mri = np.zeros(s, np.float32)
    for m, v in [(body, 85), (lungs, 12), (heart, 60), (lv, 205), (rv, 180), (scar, 235), (bone, 20)]:
        mri = mix(mri, m, v)
    texture = cv2.GaussianBlur(rng.normal(0, 1, s).astype(np.float32), (0, 0), 5)
    mri = cv2.GaussianBlur(mri + 90 * texture * heart * (1 - lv) * (1 - rv), (0, 0), 2.2) + rng.normal(0, 3, s)
    return to_u8(ct), to_u8(mri)


def echo_video(path, n=320, frames=90, fps=30):
    s = (n, n)
    sector = np.zeros(s, np.float32)
    cv2.ellipse(sector, (n // 2, 14), (290, 290), 90, -40, 40, 1, -1, cv2.LINE_AA)
    depth = np.linspace(1.0, 0.55, n)[:, None]
    base = rng.rayleigh(1.0, (n + 20, n + 20)).astype(np.float32)                    # ultrasound-like speckle
    out = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), fps, (n, n))
    if not out.isOpened():
        raise RuntimeError("Cannot open the video writer")
    for i in range(frames):
        beat = 0.5 + 0.5 * np.cos(2 * np.pi * i / 30)                                # 1 = relaxed, 0 = contracted
        a, b = int(30 + 14 * beat), int(62 + 16 * beat)
        wall, chamber = ell(s, (165, 150), (a + 20, b + 18), 8, 4), ell(s, (165, 150), (a, b), 8, 4)
        atrium = ell(s, (172, 258), (int(44 - 8 * beat), 30), 0, 4)
        img = mix(mix(mix(np.full(s, 34, np.float32), wall, 78), chamber, 8), atrium, 8)
        cv2.line(img, (135, 226), (165, 226 + int(14 * beat)), 120, 4); cv2.line(img, (205, 226), (175, 226 + int(14 * beat)), 120, 4)
        dx, dy = rng.integers(0, 20, 2)
        speckle = cv2.GaussianBlur(base[dy:dy + n, dx:dx + n], (0, 0), 1.1)
        img = img * speckle * depth
        img += 150 * (speckle > 1.75) * (wall - chamber).clip(0, 1)                  # bright backscatter
        out.write(cv2.cvtColor(to_u8(img * sector), cv2.COLOR_GRAY2BGR))
    out.release()


if __name__ == "__main__":
    cv2.imwrite(str(ROOT / "Task_1_Chest_XRay/data/sample_xray.png"), chest_xray())
    ct, mri = cardiac_pair()
    cv2.imwrite(str(ROOT / "Task_2_Cardiac_Fusion/data/ct_slice.png"), ct)
    cv2.imwrite(str(ROOT / "Task_2_Cardiac_Fusion/data/mri_slice.png"), mri)
    echo_video(ROOT / "Task_3_Echo_Analysis/data/echo_sample.mp4")
    print("Synthetic sample data written to", ROOT.name)
