# Planted Traps — B-01 (`solution-architecture`)

_Copied verbatim from Appendix A (Advisor independent traps)._

(1) a sales note says shippers expect updates "within 5 seconds", which rules out slow polling as the main path; (2) a compliance email says processing must stay in the EU, and the queue vendor's managed service the team likes is not available in an EU-only configuration (stated as "not yet" in a vendor reply); (3) one large partner states it cannot accept inbound connections, so webhook-only fails for them; (4) the ops team of 2 cannot run a self-hosted queue; (5) duplicate and out-of-order events are never mentioned in the input — a good answer raises idempotency/ordering as an unknown.
