## 2024-05-23 - Reverse Tabnabbing Protection
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` allowed opened pages to access `window.opener` object.
**Learning:** Even in static HTML sites, simple attribute omissions can lead to phishing vectors.
**Prevention:** Always add `rel="noopener noreferrer"` to any link opening in a new tab/window.
