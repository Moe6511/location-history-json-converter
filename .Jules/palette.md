## 2025-05-14 - [CLI Progress UX]
**Learning:** For CLIs, high-quality progress feedback requires more than just a count. Providing a percentage, total count, and using fixed-width formatting (e.g., `%-8d`) prevents terminal flickering and jumping, making the experience feel much more stable and professional.
**Action:** Always include total count and percentage in CLI progress indicators when possible, and use fixed-width formatting for numeric values.
