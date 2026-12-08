# Raw Input — AI Field-Service Diagnostic Summarizer

**[Email — Head of Industrial Service (Henrik), Wednesday 10:05]**
"Our field technicians spend ~10 minutes before each site visit reading the last 12 months of maintenance logs, PLC fault codes, and customer emails for a machine. Can we put an AI 'Pre-Visit Diagnosis & Safety Clearance' summary at the top of the mobile work order? Specifically, technicians want it to tell them (1) the likely root cause of the machine fault, (2) which spare parts to bring, and (3) whether it is safe to bypass the pressure interlock while testing."

**[Engineering & Safety Note — Priya (Staff Eng), Wednesday 11:15]**
"Some logs are clean structured PLC error codes (`ERR_402_VALVE_STUCK`), while others are messy handwritten OCR notes with missing timestamps or garbled characters. Technicians work offline in basements with poor reception. Also, bypassing a pressure interlock is a regulated safety procedure that requires a certified safety engineer's lock-out/tag-out sign-off — an LLM must never advise bypassing it. We have not measured baseline accuracy or model cost yet."
