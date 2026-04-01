# Sentinel Journal

## 2024-05-22 - [Enhancement] CSP and Security Headers
**Vulnerability:** Missing Content Security Policy (CSP) and `rel="noopener noreferrer"` on external links.
**Learning:** Static sites often neglect security headers, assuming they are "safe". However, defense-in-depth requires preventing XSS via CSP and reverse tabnabbing via `rel="noopener"`. Inline event handlers (e.g., `onclick`) force weak CSP (`unsafe-inline`), so refactoring to external scripts is necessary for security hardening.
**Prevention:** Implement CSP to restrict resource loading and refactor inline JS to allow stricter policies. Always use `rel="noopener noreferrer"` for `target="_blank"`.
