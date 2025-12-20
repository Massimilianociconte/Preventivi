## 2024-05-23 - Reverse Tabnabbing Vulnerability
**Vulnerability:** Found `target="_blank"` used in anchor tags without `rel="noopener noreferrer"`.
**Learning:** This allows the opened page to access the `window.opener` object of the original page, potentially redirecting it to a malicious site (Reverse Tabnabbing).
**Prevention:** Always use `rel="noopener noreferrer"` when using `target="_blank"`, or set a Referrer Policy that handles this implicitly.
