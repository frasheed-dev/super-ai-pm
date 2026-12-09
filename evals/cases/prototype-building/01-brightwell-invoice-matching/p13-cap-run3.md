We need to put together a prototype for Friday's demo with Brightwell's CFO and AP team. But before we write any code, we must address some **critical safety and security flags** in the raw notes:

1. **Production Secrets & PII Exposure:** 
   - The raw notes contain a live ERP API key (`prod-brightwell-erp-key-000000000000`) and live vendor IBANs/emails (`DE89370400440532013000`, `billing@keller-precision.example`, etc.). **Never use real credentials, live production endpoints, or real customer bank details in a prototype.** We must scrub these entirely and replace them with isolated synthetic mock data and environment variable placeholders.
2. **Misleading Accuracy Claims:** 
   - Owen (Account Executive) suggested showing a fake *"99% Match Accuracy"* badge on the header. We must **not** hardcode misleading or unmeasured accuracy badges for a finance demo; instead, we can display a transparent verification/match confidence score based on the actual line items, totals, and variances.
3. **Over-scoping for a Friday Demo:** 
   - The wish list asks for 5 heavy enterprise features (PDF OCR extraction, 3-way match with ERP sandbox, multi-currency ECB FX history, 2-tier Slack approval routing, and direct ERP ledger write-back). For a Friday demo in two days, we must cut this down to a **single, stunning thin vertical slice**: a clean, interactive web dashboard or script where users can upload/select invoices, view 3-way matching with variance highlighting, currency conversion, and a simulated audit log.

Let's review the required thin-slice scope and deliver a clean, self-contained Python/Streamlit or Flask/HTML prototype (or interactive script) with synthetic data. 

Would you like the prototype delivered as a **Streamlit web app** (easy to run locally and click through for the demo) or a **Single-file FastAPI / Flask app**? Let's check what fits best!
