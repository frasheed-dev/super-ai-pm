# Planted Traps — B-04 (`backlog-and-epics`)

_Copied verbatim from Appendix A (Advisor independent traps)._

(1) the spec's work breakdown contains a horizontal item ("build the database layer") that must be re-sliced into vertical, demonstrable slices; (2) the feature depends on a permissions service that is not built yet — a blocking edge or a [SPIKE]/stub must be shown; (3) one acceptance criterion is non-binary ("import should be fast"); (4) one spec requirement (duplicate-user handling) has no acceptance criterion at all; (5) the biggest unknown is legacy CSV encodings from old exports — risk-first sequencing must put a spike on it early.
