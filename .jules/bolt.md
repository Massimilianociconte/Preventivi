## 2024-05-22 - Massive Image Optimization & Layout Stability
**Learning:** Found a 4.2MB logo file being displayed at 60px height. This is a massive waste of bandwidth. Also, missing width/height attributes caused layout shifts.
**Action:** Always check asset sizes. Used `npx sharp-cli` to resize. Added `width`/`height` attributes to HTML + `width: auto` to CSS to ensure correct aspect ratio (browser calculates ratio from attributes, CSS constrains height, `width: auto` allows browser to use calculated ratio to set width).
