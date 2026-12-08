# Project 01 · Turn any photo into a cartoon

Classic image processing with OpenCV. No neural network, no training — 10 lines.

![Before and after](before_after.jpg)

## Run it

```bash
pip install opencv-python
python cartoon.py        # reads photo.jpg, writes cartoon.jpg
```

To use your own image, replace `photo.jpg` (or change the file name on line 2).

## The code

```python
import cv2 as cv
img = cv.imread("photo.jpg")
for _ in range(6):
    img = cv.bilateralFilter(img, 9, 75, 75)
gray = cv.medianBlur(cv.cvtColor(img, cv.COLOR_BGR2GRAY), 7)
edges = cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_MEAN_C, cv.THRESH_BINARY, 9, 6)
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
hsv[..., 1] = cv.multiply(hsv[..., 1], 1.5)
img = cv.cvtColor(hsv, cv.COLOR_HSV2BGR) // 20 * 20
cv.imwrite("cartoon.jpg", cv.bitwise_and(img, img, mask=edges))
```

## How it works

| Lines | Step | What it does |
|---|---|---|
| 3–4 | **Bilateral filter ×6** | Smooths flat areas into soft color regions but keeps strong edges sharp. Running it several times gives the "painted" look. |
| 5 | **Grayscale + median blur** | Removes small texture (fur, concrete) so only real outlines remain. |
| 6 | **Adaptive threshold** | Turns local brightness changes into black "ink" lines. `blockSize=9` is the neighborhood size; `C=6` removes weak, noisy edges. |
| 7–8 | **Saturation ×1.5** | Converts to HSV and boosts the S channel (`cv.multiply` saturates at 255, so nothing overflows). |
| 9 | **Posterize** | Integer division `// 20 * 20` keeps 13 levels per channel, so you get flat comic-style colors. |
| 10 | **Combine** | Applies the ink lines as a mask on top of the colors and saves the result. |

## Tweak it

- **Fewer / thicker outlines:** increase `C` (line 6) or the median blur size (line 5, odd numbers only).
- **Flatter colors:** use a bigger step in line 9, for example `// 32 * 32`.
- **More vivid:** raise `1.5` on line 8 (try `1.8`).
- **Softer painting:** fewer passes in `range(6)`.

---

Part of **Computer Vision in 10 lines** by [@won_code](https://instagram.com/won_code).
