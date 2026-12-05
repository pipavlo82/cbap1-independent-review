# Filing window and horizon boundaries

Authority: unchanged draft-pinto-cbap-1-01, Sections 6 and 7.1 (steps20–22). V3 adds tests, not a new normative version. The window is `[executed-at, filing_deadline)`, where deadline is executed-at plus the positive duration, with uint64 overflow rejected first.

| verification_time | Expected and observed |
|---|---|
|1800000299|not_open|
|1800000300|open|
|1800003899|open|
|1800003900|closed|

All17 structured fields match the author's expectations. The three new window IDs share the existing positive bundle but have distinct context bytes. Current verification time does not retroactively alter signed execution order. A `closed` window can coexist with valid binding/access/acknowledgement results; it is not an execution or adjudication verdict.

Independent fixture generation additionally tests time0, adjacent seconds on both edges, uint64 maximum, typed-invalid times with malformed outer bytes (B1 wins), one-second and two-second windows, zero duration (B14), and uint64 deadline exactly maximum versus overflowing by one (B21). Signature fixtures are generated from explicit public test seeds by cryptography, not the author's producer; they share the historical independent CBOR/hash helpers, a disclosed independence limit.

For each of acceptance valid-until, terms expires-at and discovery available-until, deadline−1 fails B22; deadline and deadline+1 pass. This follows the written `>= deadline` predicates even though the filing window itself is half-open. Whether producers describe those end instants as exclusive or last-valid-second is a documentation question; the verifier comparison is unambiguous. Echo originally raised the producer-facing distinction in issue10; this review does not claim that finding as new.

Combined independently signed inputs show action-digest failure preceding any window classification and URI failure preceding contradictory authorization projection. No later window status is populated after those failures. Data: results/INDEPENDENT_CONTROLS.json and ADDITIONAL_BOUNDARIES.json. The closed-deadline physical mutant now differs on V3; the original V1 corpus lacked that positive edge, as Echo reported in issue9. Frozen own95 already contained its separate small-time edge control.

Classification: no implementation discrepancy observed in this scope. No claim of real-world timestamp truth, freshness, service availability or timely filing is established.
