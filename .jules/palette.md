# Palette's Journal

## 2024-05-22 - Print Styles for Dark Mode Documents
**Learning:** Quotation documents in dark mode are practically unusable for printing. Users expect to print these for signing.
**Action:** Always include `@media print` styles that invert colors (white bg, black text) and hide interactive elements for document-like pages.

## 2024-05-22 - Language Selector Accessibility
**Learning:** Icon-only or text-only language buttons often lack state indication for screen readers.
**Action:** Use `aria-pressed` or `aria-current` to indicate the active language.
