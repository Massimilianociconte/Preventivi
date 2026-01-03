## 2024-01-03 - [Image Optimization and Resource Hinting]
**Learning:** Resizing large assets (like a 4MB logo) to their display dimensions (or 2x for retina) yields massive performance gains (99% reduction). `sharp-cli` is effective in this environment. Adding `preconnect` for fonts and explicit `width`/`height` attributes are simple, high-impact wins for LCP and CLS.
**Action:** Always audit image assets for size vs. display size. Use `preconnect` for critical third-party origins like Google Fonts. Ensure `<img>` tags have dimensions to prevent layout shifts.
