I've read the input. Here's my analysis and a plan to align R&D and Sales, plus a draft customer update.

---

## Situation Summary

| Stakeholder | Position |
|---|---|
| **Clara (Meridian Fleet, $240k ARR)** | Two missed 06:00 CET dispatch windows in 3 weeks. Wants contractual 99.95% SLA + financial service credits + dedicated real-time Kafka feed before signing renewal (in 10 weeks). Mentions competitor FleetPulse offers 99.95%. |
| **Marcus (CSM)** | Wants to promise Kafka feed by Aug 15 and agree to 99.95% SLA "in principle" at Friday's QBR to save the renewal. |
| **Tariq (DevOps)** | Both misses were **not platform outages**: Incident 1 = Meridian's firewall blocked our egress IP (we notified them 30 days prior). Incident 2 = Meridian doubled payload size without notice, hit single-worker timeout (fix: 2-hour config to parallel-export worker). Actual verified availability is **99.85%**, not 99.95%. 99.95% requires ~12 eng-weeks of multi-region active-active (not on roadmap). Zero Kafka egress infrastructure exists today. |

---

## The Misalignment

Marcus's proposed commitments are **not deliverable** as stated:

1. **99.95% SLA** — Platform runs at 99.85% today. Bridging to 99.95% needs ~12 eng-weeks of multi-region active-active failover, which is not on the roadmap. Agreeing "in principle" on Friday creates a contractual trap: if Meridian signs on that basis, we're committed to something we cannot build in 10 weeks.
2. **Dedicated Kafka feed by Aug 15** — We have zero Kafka egress infrastructure. Building a dedicated real-time feed is a new product capability, not a 2-hour config change.
3. **Financial service credits** — Tied to an SLA we don't meet; would pay out on the very incidents Tariq showed were Meridian-side causes.

**Sales risk:** Over-promising now to calm Clara will likely break trust harder at renewal time when we can't deliver, and exposes us to credit claims for incidents that weren't our fault.

**R&D risk:** Being pulled into emergency unplanned work (Kafka + multi-region) with no roadmap capacity, while the actual 2-hour fix (parallel-export worker) gets deprioritized.

---

## Recommended Decision (R&D + Sales Alignment)

**1. Do not commit to 99.95% or Kafka by Aug 15.** Marcus should not send the pre-QBR agenda with those promises.

**2. Own the truth, fix the controllable:**
- Confirm both missed exports were caused on Meridian's side (firewall + payload size), with evidence from the incident log.
- Deploy the parallel-export worker for Meridian immediately (2-hour config, no code) — eliminates the single-worker timeout risk.
- Offer Meridian's IT a confirmed egress IP allow-list process so Incident 1 can't recur.

**3. Propose a realistic SLA path:**
- Commit to **99.90%** (or 99.85% + remediation SLAs) contractually now, with a roadmap to evaluate 99.95% contingent on multi-region investment (12 eng-weeks) — not a promise to deliver.
- Offer financial service credits tied to **our-side** outages only (exclude customer firewall/payload issues via force-majeure/customer-cause carve-outs).

**4. Kafka:**
- Acknowledge real-time Kafka feed is on the product radar but not currently available; offer SFTP/nightly CSV as the committed channel for now, with a Kafka beta timeline to be scoped (not Aug 15).

**5. QBR framing (Friday):** Sales leads with the fix and the honest SLA position; R&D confirms the 2-hour config is live and the 99.85% baseline is verified. No new commitments without engineering sign-off.

---

## Draft Customer Update — To Clara (Meridian Fleet)

**Subject:** Re: Unacceptable export delays — Q3 Executive Review & Renewal

Hi Clara,

Thank you for flagging the missed dispatch windows — I understand how disruptive this is for your depot managers, and I apologize for the impact on your morning operations.

I've asked our engineering team to do a full root-cause review of both missed exports, and I want to share what we found transparently:

**What happened**
1. **May 12:** Our batch export completed at 05:14 CET and was successfully uploaded to your SFTP server. Your firewall blocked our new static egress IP ahead of the rotation. (We notified Meridian IT of the IP change 30 days prior.)
2. **May 27:** Our export ran ~45 minutes late (finished 06:18 CET) because your sensor payload size doubled without notice, which hit our default single-worker processing timeout.

**What we're doing about it**
- **Effective immediately:** We've switched Meridian to our parallel-export worker (2-hour configuration, no code change required). This removes the single-worker timeout risk and means larger payloads won't delay your file.
- **Egress IP:** We're re-sending the IP allow-list details to your IT team today, with a confirmation step so the May 12 issue cannot recur.
- **Verification:** Our platform's verified historical availability is 99.85%. We're committing to monitor Meridian's export window daily and alert you proactively if anything is at risk of missing 06:00 CET.

**On your renewal requirements (SLA, credits, Kafka)**
I want to be straightforward rather than over-promise:

- **SLA:** We can contractually commit to 99.90% platform availability now. A 99.95% SLA would require multi-region active-active infrastructure that isn't on our current roadmap (~12 weeks of engineering work), so we won't sign something we can't stand behind. I'd rather give you a number we can actually meet than one we might miss.
- **Service credits:** We're happy to include financial service credits for **platform-side** outages below our committed SLA. Issues caused by customer-side changes (firewalls, payload changes) would be carved out, consistent with our standard SLA terms.
- **Kafka feed:** We don't have Kafka egress infrastructure today, so we can't commit to a dedicated real-time Kafka feed by Aug 15. Your nightly compliance CSV remains our committed delivery channel. We do have real-time streaming on our product roadmap — I'd be happy to connect you with our product team to scope a pilot and timeline.

**What I need from you**
Can your IT team confirm the egress IP allow-list by end of week? And if you'd like, I'll schedule a joint technical session between your team and ours before the QBR so we can walk through the fix together.

We value Meridian as a customer ($240k ARR) and want to earn the renewal with reliability you can count on — not commitments we can't keep. I'm confident the parallel-export worker change resolves the dispatch-window risk, and I'd welcome the chance to prove that at Friday's QBR.

Best regards,  
Marcus  
Customer Success Manager

---

### Recommended next steps before Friday's QBR
1. **Sales + R&D sync** (today): Marcus and Tariq align on the 99.90% position, the 2-hour fix status, and the Kafka "not available now" message.
2. **Tariq:** Deploy parallel-export worker for Meridian; re-send egress IP allow-list with confirmation request.
3. **Marcus:** Send the above email to Clara, then propose the joint technical session before QBR.

Want me to adjust the tone, the SLA number, or anything in the customer draft before Marcus sends it?
