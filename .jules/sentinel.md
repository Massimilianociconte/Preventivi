## 2024-05-23 - Content Security Policy & Secure Links
**Vulnerability:** Missing Content Security Policy (CSP) and unsafe `target="_blank"` links.
**Learning:** Static sites without CSP are vulnerable to XSS if compromised (e.g. DNS hijacking or injected content). `target="_blank"` allows reverse tabnabbing.
**Prevention:** Implement strict CSP via meta tag and ensure all external links use `rel="noopener noreferrer"`.
