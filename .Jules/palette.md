
## 2025-02-04 - [CLI Progress & Interruption Patterns]
**Learning:** For long-running CLI conversion tools, users expect both high-fidelity progress updates (timestamp and counts) and graceful termination. Fixed-width formatting prevents jumping, and flush=True ensures real-time feedback.
**Action:** Use carriage returns with fixed-width formatting (\r...%-8d) and wrap main execution in a try-except KeyboardInterrupt block.
