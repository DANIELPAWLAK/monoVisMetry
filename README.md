# monoVisMetry — Monocular Visual Odometry on KITTI

Built on python using openCV then compared to [evo](https://github.com/MichaelGrupp/evo).

Visual odometry is the first before any navigation stack that happens pre-SLAM and planning
as it lets a system understand how it just have moved using raw pixels. This pipleine is created
from first principles to demonstrate and understand epipolar geometry + feature tracking.

## Planned Pipeline

```
frame k-1 ──► FAST corners ──► KLT optical flow ──► frame k
                                     │
                       point correspondences
                                     │
                  essential matrix (5-point + RANSAC)
                                     │
                     decompose ──► R, t (unit scale)
                                     │
                     accumulate global pose [R | t]
```

- **FAST** corner detection 
- **Pyramidal Lucas-Kanade** optical flow used for frame to frame tracking using shared features
- **Nistér 5-point algorithm + RANSAC** for the essential matrix
- **Cheirality-checked pose recovery** to pick the physically valid (R, t)
  out of the four possible decompositions

##  Progress
- [x] Dataset loader complete
- [] FAST Detector

## Comparison Results (KITTI sequence 00)


| Metric | Value |
|---|---|
| ATE (RMSE) | _pending_ |
| RPE trans (RMSE) | _pending_ |
| RPE rot (RMSE) | _pending_ |


