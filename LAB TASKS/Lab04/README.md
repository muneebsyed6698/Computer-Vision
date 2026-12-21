# Lab 04 - Texture Analysis for Material Classification

**Files:** `Lab 04 Manual.pdf`, `Lab04_Tasks.ipynb` (solution), `outputs/`

No separate Lab 04 task sheet was available. This solves the one task given in the manual (section 3.6, page 14). If your instructor gave another sheet, it is not covered here.

**Task:** extract texture features from wood, metal and fabric, describe at least two techniques, and discuss their advantages and limitations.

| Technique | Idea | Accuracy (5-fold) |
|---|---|---|
| Local Binary Pattern | Compares each pixel with its 8 neighbours; 10-bin histogram | 100% |
| Energy + contrast histograms | Local sum of squares and local standard deviation | 87.5% |
| Both combined | | 99.2% |

**Stress test on new samples**

| | Unchanged | Brighter | Low contrast | Noisy |
|---|---|---|---|---|
| LBP | 100% | 100% | 100% | 39% |
| Energy + contrast | 84% | 33% | 33% | 38% |
| Both combined | 96% | 40% | 44% | 49% |

LBP ignores lighting but is weak against noise. Energy and contrast depend on absolute brightness. With three classes, 33% is pure chance.

**Data:** the textures are generated in the notebook, so real photos will score lower. To use photos, put at least 10 images each in `data/wood`, `data/metal` and `data/fabric`; the notebook then uses them automatically.
