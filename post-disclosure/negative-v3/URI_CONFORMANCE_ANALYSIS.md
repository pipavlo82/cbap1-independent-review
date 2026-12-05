# URI conformance

Authority: Section5.1 URI grammar and normative Table1, applied in Section7.1 step14. No ERC-8404 canonicalizer or normalization policy is imported.

All new V3 Table1 negative and positive controls and uppercase IPvFuture `V` reproduce. The scheme must be literal lowercase `https`, while IPvFuture's RFC3986 ABNF literal `v` is case-insensitive. Thus `https://[V1.a]/cases` is valid; uppercase HTTPS is not. The cold implementation had already fixed uppercase V before its historical seal; that initial cold error and correction remain archived.

Independent controls exercise each Table1 spelling and additional lexical edges in both other-required-URI and affected-party-discovery-URI positions: empty path, ports1/443/65535, leading-zero and empty ports, 65536, IPv6, IPvFuture, percent triplets, bracket placement, userinfo, fragments, zone identifiers, newline, Unicode digits/non-ASCII, incomplete percent escapes and query grammar.

Both invalid categories return profile_binding_mismatch, but an affected-party-discovery failure additionally sets access_binding=invalid. An earlier invalid other-required URI prevents that later check, leaving access_binding indeterminate. The independently signed combined vector confirms this first-failure projection. The V3 corpus has only one affected-party-discovery negative among24 B14.P06 cases; our controls exercise both positions across the expanded syntax set. That is additional coverage, not evidence of a V3 expected-result defect.

No normalization: uppercase reg-name and valid percent-escape case variants remain distinct bytes. A correctly signed alternative forum URI using explicit :443 still fails the exact local forum-id-authorization comparison when the local authorized spelling omits the port. Both spellings are syntactically valid; network equivalence does not authorize rewriting signed identity values.

Result: scoped agreement. No network resolution or availability checks were performed; retrievability and forum operational status remain not_checked as specified. Source data: results/INDEPENDENT_CONTROLS.json, ADDITIONAL_BOUNDARIES.json and the full reproduction matrix.
