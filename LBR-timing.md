# Lanterns Before Rain · OpenShot timing exercise

Download [the silent timing cards](LBR-24fps.mp4). The six cards correspond to LBR-01 through LBR-06 in [templates.csv](templates.csv). The MP4 was decoded and checked frame by frame with PyAV. OpenShot import and export remain untested.

1. Choose a 1280 × 720 project at exactly 24 fps. Place the MP4 at time zero on a reference track.
2. On a separate track arrange six stills in order. Use straight cuts with no overlaps. Each end below is exclusive.
3. Toggle the reference track to compare the frame before and after each cut. Hide the reference before exporting your own sequence. Check for 600 frames at 24 fps.

| Shot | Start (s) | End (s) | Frames from zero, inclusive |
|---|---:|---:|---|
| LBR-01 | 0 | 3 | 0–71 |
| LBR-02 | 3 | 7 | 72–167 |
| LBR-03 | 7 | 10 | 168–239 |
| LBR-04 | 10 | 15 | 240–359 |
| LBR-05 | 15 | 20 | 360–479 |
| LBR-06 | 20 | 25 | 480–599 |

## 中文练习

下载[无声校时卡](LBR-24fps.mp4)，选用 1280 × 720、24 fps。把样片放在参考轨起点，另一轨按表依次排入六张图，硬切且不重叠。逐帧对照每个切点前后两帧，导出前隐藏参考轨。总长 25 秒，第 599 帧为末帧。样片已用 PyAV 逐帧校验，OpenShot 导入和导出尚未实测。
