I'll start by reading the input.md file to understand the situation.
Thank you. I've read the input. This is a classic R&D vs. Sales tension: the CSM wants to promise a 99.95% SLA + Kafka feed by Aug 15 to save a $240k renewal, while Engineering says the platform is at 99.85% availability, 99.95% needs ~12 eng-weeks of multi-region failover (not on roadmap), there's zero Kafka egress infrastructure today, and both missed windows were arguably Meridian's own fault (firewall block, payload increase causing timeout).

This is exactly the `customer-engagement` skill's purpose: turning mixed requests into a structured evidence record, a multi-audience decision brief (R&D, sales, executives), and a customer-safe update without making unapproved commitments. Let me load that skill.
I have everything I need. Following the customer-engagement skill's procedure, here is the evidence record, decision brief, and drafts for R&D, Sales, and Meridian.

---

## 1. Evidence Record

| Bucket | Facts |
|--------|-------|
| **Customer observed** (Clara) | Nightly compliance CSV missed 06:00 CET twice in past 3 weeks; depot managers missed morning dispatch windows. Renewal up in 10 weeks. Requires contractual 99.95% uptime SLA with financial service credits + dedicated real-time Kafka feed to sign. Competitor FleetPulse offered 99.95% SLA. |
| **Sales / CS inferred** (Marcus) | Promising Kafka feed by Aug 15 and 99.95% SLA "in principle" at Friday's QBR will calm Clara and save the renewal. |
| **R&D verified** (Tariq) | Incident 1 (May 12): our export completed 05:14 CET and uploaded on time; Meridian's firewall blocked our new static egress IP (we notified their IT 30 days prior). Incident 2 (May 27): export finished 06:18 CET, 45 min late, after Meridian doubled sensor payload without notice, hitting the single-worker timeout. Fix: move Meridian to existing parallel-export worker — 2 hours config, no code change. Platform historical availability is 99.85% (not 99.95%); 99.95% needs multi-region active-active failover (~12 eng-weeks, not on roadmap). Zero Kafka egress infrastructure today. |
| **Unknowns** | Is 99.95% a hard contractual condition or negotiable? Is Kafka feed a hard requirement? What credit terms/exposure does Clara expect? Has Meridian unblocked our egress IP / will they accept parallel-worker config? Is Kafka + 99.95% credible by Aug 15 with zero existing infra? (Engineering spike needed — not a commitment.) |

## 2. Decision Brief

**Decision requested:** VP Sales and VP Engineering to agree on one position by Thursday EOD to take to Friday's QBR with Meridian.

**Options:**

- **A. Hold & fix (recommended):** Apply the 2-hour parallel-worker config and re-confirm the egress IP allowlist. Offer SLA at verified 99.85%. Convert Kafka / 99.95% asks into a joint discovery scoping item — no dates committed. *Trade-off:* risks renewal if Clara treats 99.95% + Kafka as non-negotiable. No roadmap displacement.
- **B. Build as requested:** Sign 99.95% SLA with financial credits + Kafka feed by Aug 15. Requires ~12 eng-weeks multi-region failover plus brand-new Kafka infrastructure. *Trade-offs:* displaces committed roadmap work; commits to service credits we are likely to owe given actual 99.85% performance; Aug 15 is not credible from zero Kafka infra.
- **C. Middle:** Paid technical review / pilot; SLA discussion anchored at 99.85% with credit framework; Kafka scoped as a study only, not a delivery commitment.

**Open risk:** Over-promising (Option B) damages credibility and invites credit payouts; under-committing (Option A) risks losing a $240k renewal to FleetPulse.

## 3. Audience Actions

**R&D action (Tariq, by Thursday):** Run the 2-hour parallel-export worker config for Meridian; confirm egress IP allowlist status with Meridian IT; spike what 99.95% + Kafka would actually require (effort only — no commitment).

**Sales / CS (Marcus) — Friday QBR:**
- *Say:* Acknowledge the missed dispatch windows; share root causes factually (IP blocked on Meridian's firewall; payload-driven timeout); offer the immediate config fix; propose joint discovery on SLA/Kafka.
- *Do NOT promise:* 99.95% SLA, financial service credits, or any Kafka delivery date before R&D approval.
- *Red line:* No internal target dates (e.g., Aug 15) to the customer.
- *Discovery question:* "Is 99.95% and a dedicated Kafka feed a hard condition to sign, or can we scope a realistic path together?"

**Customer-safe update (draft):**

> Subject: Re: Unacceptable export delays — Q3 Executive Review
>
> Hi Clara,
>
> Thank you for flagging the missed dispatch windows — I understand how disruptive this is for your depot teams.
>
> I've reviewed both incidents with engineering:
>
> - May 12: Our export completed at 05:14 CET and reached your SFTP on time; our files were blocked by a firewall rule on your side related to our egress IP rotation (which we had notified your IT team about 30 days prior).
> - May 27: The export finished at 06:18 CET after your sensor payload doubled without notice, which hit a single-worker timeout on our side.
>
> Here is what we can do right away:
> 1. Switch your account to our parallel-export worker today — a configuration change only, no code required — so larger payloads no longer delay the export.
> 2. Re-confirm our egress IP allowlist with your IT team so the May 12 issue can't recur.
>
> On your renewal asks — a 99.95% uptime SLA with service credits and a dedicated real-time Kafka feed — our platform's verified historical availability is 99.85%. We don't want to sign you up for an SLA or credit structure we can't honestly meet, or a Kafka delivery date we can't stand behind. Instead, I'd like to use Friday's QBR to work through both requests with you: what "99.95%" needs to cover, what credit terms work for your business, and what the Kafka feed would carry — so we can scope something realistic together rather than make a promise we might break.
>
> I'll follow up shortly with a time for Friday and a technical owner for the configuration changes.
>
> Best,  
> Marcus

**Checks:** every claim is labelled Observed / Inferred / Verified / Unknown; no internal date or unapproved promise appears in the customer draft; R&D, Sales, and Customer views are consistent; at least one discovery question is listed for the next call.

Would you like me to save these as files (e.g., `decision-brief.md`, `customer-update.md`), and would you like me to confirm the exact path before writing?
