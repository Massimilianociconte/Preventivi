## 2024-05-23 - Language Switcher Accessibility
**Learning:** Static site language switchers often lack semantic roles. Adding `role="group"` and `aria-pressed` states significantly improves screen reader experience without visual changes.
**Action:** When auditing language controls, always check for `aria-pressed` or `aria-current` to indicate active state.
