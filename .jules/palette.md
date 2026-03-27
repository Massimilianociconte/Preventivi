## 2024-05-23 - Print Styles for Quotations
**Learning:** For document-based web pages like quotations or invoices, missing `@media print` styles is a critical UX gap. Users often need to print these or save them as PDFs. A default dark mode theme prints poorly (wasting ink, poor readability).
**Action:** Always verify if a page is "document-like" and implement high-contrast (white/black) print styles that hide interactive elements like language switchers.

## 2024-05-23 - Language Switcher Interaction
**Learning:** Relying on `event.target` in inline `onclick` handlers is brittle and can lead to bugs if the event object is not implicitly available or if the target is a child element.
**Action:** Explicitly pass `this` or the event object to handlers, and handle state changes (like `aria-pressed`) programmatically on the correct element.
