## 2025-01-24 - CLI Progress Feedback Polishing
**Learning:** For CLI tools, high-quality progress feedback requires immediate flushing and fixed-width formatting to prevent flickering and jumping. Timezone-aware datetime handling is also a UX concern as it prevents deprecation warnings from cluttering the user's terminal in modern Python environments.
**Action:** Use `flush=True` and `%-8d` style formatting in `print` calls with `\r`. Centralize timestamp parsing into aware UTC datetimes early to avoid warnings and ensure consistent comparisons.
