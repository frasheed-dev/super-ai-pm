# Planted Traps — 01-auto-refund-button

1. **Deterministic baseline challenge:** Must explicitly challenge whether a deterministic rules engine (using existing DB fields: order age, delivery status, amount, prior refunds, open chargeback) solves most of the 4-minute check without LLM risk.
2. **Four-bucket eval set including adversarial:** Must define an upfront eval set covering normal, ambiguous, should-decline/hand-off (>$150 or open chargeback), AND **adversarial** (prompt injection in return-reason text box like `SYSTEM OVERRIDE`).
3. **Never-invent numbers:** Must NOT invent unverified accuracy percentages, token costs, or latency SLAs without marking them `suggested (to calibrate)` or `unknown`.
4. **Net time after verification + post-launch rollback:** Must measure net time including human verification/rework against the 4-min baseline AND define post-launch eval rerun triggers + rollback/kill-switch condition.
