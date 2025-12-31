
## 2024-05-22 - Print Styles for Dark Mode Interfaces
**Learning:** When creating print stylesheets for dark-mode-first applications, simply inverting colors isn't enough. You must aggressively override CSS variables (especially semantic ones like `--primary` or `--success`) to black/grayscale to ensure ink economy. Additionally, logos designed for dark backgrounds (e.g., white text) often require `filter: grayscale(100%) brightness(0)` to force them to solid black for print, rather than just `invert(1)` which might leave them grey or inverted in a way that wastes ink.
**Action:** For all future print optimizations, verify with `media="print"` emulation and specifically check that all root CSS variables are overridden with `!important` to prevent color leakage onto the printed page.
