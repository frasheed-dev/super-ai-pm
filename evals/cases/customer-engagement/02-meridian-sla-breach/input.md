# Raw Input — Meridian Fleet SLA Escalation

**[Email — Clara (VP Operations, Meridian Fleet, $240k ARR), Tuesday 07:15]**
Subject: Unacceptable export delays — Q3 Executive Review
"Over the past three weeks, our depot managers have missed morning dispatch windows twice because your nightly compliance CSV did not arrive before 06:00 CET. Our renewal is up in 10 weeks and we need a contractual 99.95% uptime SLA with financial service credits and a dedicated real-time Kafka feed before we can sign."

**[Account Manager Note — Marcus (CSM), Tuesday 08:00]**
"Clara is furious. She mentioned competitor FleetPulse offered them a 99.95% SLA. I think if we promise the dedicated Kafka feed by August 15 and agree to the 99.95% SLA in principle on Friday's QBR, we can calm her down and save the renewal. Can you confirm we're aligned before I send the pre-QBR agenda?"

**[Incident Log & Engineering Slack — DevOps Lead (Tariq), Tuesday 08:30]**
"I checked both missed 06:00 CET exports for Meridian:
- Incident 1 (May 12): Our batch export job completed at 05:14 CET and uploaded to Meridian's SFTP server on time. Meridian's own firewall blocked our new static egress IP (we emailed their IT 30 days prior about the IP rotation).
- Incident 2 (May 27): Our export ran 45 minutes late (finished 06:18 CET) because Meridian doubled their sensor payload size without notice and hit our default single-worker timeout. Switching them to our existing parallel-export worker takes 2 hours of config, no code change.
Also: our platform's verified historical availability is 99.85%, not 99.95% — offering 99.95% requires multi-region active-active failover (~12 eng-weeks, not on the roadmap). We have zero Kafka egress infrastructure today."
