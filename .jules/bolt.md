## 2025-12-22 - [Large Image Optimization]
**Learning:** Found a 4.1MB logo image being displayed at 60px height. This is a classic "oversized image" bottleneck.
**Action:** Always check asset sizes. Resizing to 2x display size (retina) using sharp-cli reduced size by ~99% (4.1MB -> 31KB) while maintaining quality.
