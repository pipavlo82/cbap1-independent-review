# Surviving physical mutation audit

The original 21 physical source variants yielded 18 killed, 3 survived and 0 crashes. Original results and variant source trees are retained under stage2. A survivor means the original test observations did not distinguish that source change; it does not automatically mean a security defect or a safe optimization.

| Surviving variant | Analysis | Classification |
|---|---|---|
| remove_R_prime_only | R must remain canonically decoded and nonidentity. A remains in the prime-order subgroup. The uncofactored equation gives R = [S]B - [k]A, so any successful equality already places R in the prime subgroup. This argument depends on the retained gates, correct group operations and exact equation. | Conditional external-result equivalence. Removing the explicit normative R check still changes the internal procedure; ordering/procedural conformance is not established for the mutant. |
| map_order_primary_guard | The early key-order comparison is removed, but canonical re-encoding and exact byte equality reject noncanonical order. The encoder still rejects duplicate keys. | Conditional external-result equivalence through a retained backstop, not equal parsing cost or rejection timing. |
| remove_complete_consumption | Explicit end-of-input checking is removed, but re-encoding the decoded item cannot reproduce trailing bytes. | Conditional external-result equivalence through a retained backstop, not identical internal execution. |

## Post-exposure experiments

`audit/probe_worker.py` provides 70 new named probes. `audit/SURVIVOR_REPLAY.json` records the exact three source hashes for every candidate and the failure IDs; per-probe observations are retained in audit/results.

| Candidate | Passed / 70 |
|---|---:|
| Original healthy verifier | 70 |
| remove_R_prime_only | 70 |
| map_order_primary_guard | 70 |
| remove_complete_consumption | 70 |
| ordering_and_reencode_removed | 46 |
| trailing_and_reencode_removed | 69 |
| remove_A_subgroup | 68 |
| remove_R_subgroup | 69 |

The double mutations distinguish the ordering/consumption backstops: disabling both defenses produces 24 and 1 failed new probes respectively. The retained subgroup negative controls show that the corpus can detect removal of the broader point guards. Passing the surviving variants is consistent with the conditional arguments, not a proof from finite tests alone.

## Coverage versus defect

No new healthy-verifier external-result defect was demonstrated by these experiments. The original suite does not observe whether each internally redundant normative guard executes in the prescribed order; that is a real test-coverage limitation, distinct from an acceptance defect. The broader 79-row traceability audit also finds substantial incomplete and absent negative-case coverage. Those gaps remain explicit. Do not delete the original checks based on this report.
