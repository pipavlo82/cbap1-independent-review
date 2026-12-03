# E03 citation clarification

3 December 2026. Addendum to the [frozen normative matrix](https://github.com/pipavlo82/cbap1-independent-review/blob/0e42b2bb0eaa5c468d550906e3b43bee28de09b0/stage1/NORMATIVE_MATRIX.md#independently-derived-normative-matrix).

**Disposition: `DERIVED_NORMATIVE_OBLIGATION`.** The matrix's E03 wording summarizes the joint effect of the draft's type requirements. There is no standalone MUST with the E03 wording. The authority is the frozen [draft-pinto-cbap-1-01 TXT](../../stage1/source/draft-pinto-cbap-1-01.txt), SHA-256 `abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279`.

| Passage | Normative basis |
| --- | --- |
| §5.1, TXT lines 341–344 | Core Deterministic CBOR permits the simple values false, true and null. A simple value used where the closed CDDL requires another type fails at the applicable closed-schema boundary. |
| §5.3, TXT lines 751–768 and the normative CDDL that follows | The normative closed data model assigns concrete types and literals. For example, `epoch = uint` and the filing-window duration is a `uint`. Boolean values satisfy neither an integer type nor an integer literal. |
| §5.5, TXT lines 1293–1304 | The verifier-local verification time must arrive as a typed integer in the inclusive uint64 range. A non-integer fails before local trust validation or consumption of bundle bytes. |
| §7.1 step 1, TXT lines 1654–1658 | The verifier returns `verification_time_invalid` for a type, sign, or range failure. A Boolean fails the type check even if a host language treats Booleans as integer-like. |

For E03, use §5.1, §5.3, §5.5 and §7.1 step 1. The original citation also named §5.4, which defines digest and construction rules and refers back to applicable encoding, schema and verification requirements. It supplies construction context. The four passages above provide the basis for E03. This clarification leaves the frozen matrix at its published commit.

## Existing evidence

| Case | Provenance and input | Replayed observation |
| --- | --- | --- |
| `bad-time-True` | Frozen vector. Boolean true reaches B1 with invalid trust and bundle inputs. | `verification_time_invalid` before B2 or bundle processing. All 17 result fields matched in normal and optimized Python. |
| `bad-time-False` | Frozen vector. Boolean false reaches B1 with invalid trust and bundle inputs. | `verification_time_invalid` before B2 or bundle processing. All 17 result fields matched in normal and optimized Python. |
| `outer-simple-valid-schema-invalid` | Frozen vector. The complete outer item is CBOR true (`f5`). This is a top-level bundle-shape test. | `bundle_schema_invalid` (B4). All 17 result fields matched in normal and optimized Python. |
| `bool-distinct-key` | Post-exposure audit probe. The CBOR map `a20001f401` contains the integer key 0 and the simple key false. | The decoder retained two pairs. This is a codec check, separate from closed-schema acceptance and from the frozen 95. |

The coverage remains `PARTIAL_COLD_CASES`. The B1 vectors exercise the typed local input. The B4 vector exercises a simple value in place of the entire outer bundle. The codec probe exercises one potentially colliding key pair. These observations leave Boolean substitution across every integer-typed field, all signed payload and header paths, and other decoder distinctions unestablished. [Published traceability](../../audit/TRACEABILITY.md) · [Frozen vector inputs](../../stage1/own-vectors.json) · [Post-exposure probe](../../audit/probe_worker.py).
