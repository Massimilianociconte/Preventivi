## 2024-05-23 - Massive Image Payload
**Learning:** Found a 4.1MB PNG being used for a 60px height logo. This is a common but critical oversight in static sites where assets are dropped in directly from design.
**Action:** Always check asset sizes with `ls -lh` or `du -h` before assuming they are optimized. Use `sharp-cli` to resize to 2x display size for retina support.
