# Audit of all 79 grouped requirement rows

{'rows': 79, 'counts': {'PARTIAL_COLD_CASES': 57, 'NO_DIRECT_COLD_VECTOR': 15, 'SCOPE_REVIEW_ONLY': 2, 'DEPLOYMENT_NOT_EXECUTED': 5}, 'all_rows_accounted_for': True, 'all79_independently_tested': False, 'coverage_claim': 'TRACEABILITY_AUDITED_WITH_GAPS', 'timing': 'New audit probes are post-exposure, not additions to the frozen95 cold set'}

The original matrix is not an atomic/exhaustive specification inventory. A row reference is not proof that every clause was tested. No final independence classification is assigned.

|ID|Cold evidence|Post-exposure audit evidence|Status|
|---|---|---|---|
|B01|bad-time-True, bad-time-False, bad-time-None, bad-time-'5', bad-time--1, bad-time-18446744073709551616, bad-time-1.5|B1-before-parse|PARTIAL_COLD_CASES|
|B02|bad-atp, nonforum-auth-member|B2-before-parse, trust-over64-positive, trust-over64-last-duplicate|PARTIAL_COLD_CASES|
|B03|outer-trailing, nonshortest, duplicate-keys, truncated-length|bundle-max-before-parse, outer-tag|PARTIAL_COLD_CASES|
|B04|outer-simple-valid-schema-invalid, outer-array-key, unknown-member, empty-policy|none|PARTIAL_COLD_CASES|
|B05|policy-unsorted, policy-integrity|none|PARTIAL_COLD_CASES|
|B06|15 exact IDs/hashes listed in TRACEABILITY.json|none|PARTIAL_COLD_CASES|
|B07|bad-signature-3|none|PARTIAL_COLD_CASES|
|B08|bad-signature-4, utf8-limit-4097|none|PARTIAL_COLD_CASES|
|B09|bad-signature-5|none|PARTIAL_COLD_CASES|
|B10|bad-signature-6|none|PARTIAL_COLD_CASES|
|B11|cpo-digest|none|PARTIAL_COLD_CASES|
|B12|acceptance-digest|none|PARTIAL_COLD_CASES|
|B13|action-bytes, ev-action|none|PARTIAL_COLD_CASES|
|B14|21 exact IDs/hashes listed in TRACEABILITY.json|none|PARTIAL_COLD_CASES|
|B15|auth-projection|none|PARTIAL_COLD_CASES|
|B16|forum-projection, forum-no-authorization, forum-wildcard|none|PARTIAL_COLD_CASES|
|B17|authorization-digest|none|PARTIAL_COLD_CASES|
|B18|ev-cpo-binding|none|PARTIAL_COLD_CASES|
|B19|execution-binding|none|PARTIAL_COLD_CASES|
|B20|time-order|none|PARTIAL_COLD_CASES|
|B21|deadline-overflow|none|PARTIAL_COLD_CASES|
|B22|forum-horizon, cpo-horizon, access-horizon|none|PARTIAL_COLD_CASES|
|P01|none|tag18, tag18-long, missing-tag, nested-tag, wrong-tag, signed-depth-31, signed-depth-32|NO_DIRECT_COLD_VECTOR|
|P02|short-signature-before-trust|none|PARTIAL_COLD_CASES|
|P03|deprecated-alg, cpo-protected-trailing|none|PARTIAL_COLD_CASES|
|P04|cpo-payload-trailing|none|PARTIAL_COLD_CASES|
|P05|effect-vocabulary|none|PARTIAL_COLD_CASES|
|P06|wrong-protected-kid|none|PARTIAL_COLD_CASES|
|P07|empty-trust, duplicate-malformed-key-entry, local-null-key-present|none|PARTIAL_COLD_CASES|
|P08|bad-signature-2, S-equals-L, R-identity, R-noncanonical, bad-key-point-edffffff, bad-key-point-01000000|A-identity, A-order2, R-identity-equation-valid|PARTIAL_COLD_CASES|
|E01|nonshortest|integer-short, integer-long, bstr-long-length, tstr-long-length, tag18-long|PARTIAL_COLD_CASES|
|E02|none|array64, array65, indefinite-array, indefinite-map|NO_DIRECT_COLD_VECTOR|
|E03|bad-time-True, bad-time-False, outer-simple-valid-schema-invalid|bool-distinct-key|PARTIAL_COLD_CASES|
|E04|none|core-map-order, key-permutation-0, key-permutation-1, key-permutation-2, key-permutation-3, key-permutation-4, key-permutation-5, key-permutation-6, key-permutation-7, key-permutation-8, key-permutation-9, key-permutation-10, key-permutation-11, key-permutation-12, key-permutation-13, key-permutation-14, key-permutation-15, key-permutation-16, key-permutation-17, key-permutation-18, key-permutation-19, key-permutation-20, key-permutation-21, key-permutation-22, key-permutation-23|NO_DIRECT_COLD_VECTOR|
|E05|duplicate-keys|duplicate-map|PARTIAL_COLD_CASES|
|E06|outer-simple-valid-schema-invalid|false, null, float, undefined|PARTIAL_COLD_CASES|
|E07|none|bad-UTF8, unicode-not-normalized|NO_DIRECT_COLD_VECTOR|
|E08|none|outer-tag, tag18, missing-tag, nested-tag, wrong-tag|NO_DIRECT_COLD_VECTOR|
|E09|none|array-depth-32, array-depth-33, signed-depth-31, signed-depth-32|NO_DIRECT_COLD_VECTOR|
|E10|utf8-limit-4096, utf8-limit-4097|max-bstr, over-bstr, max-utf8-bytes, over-utf8-bytes|PARTIAL_COLD_CASES|
|E11|none|bundle-max-before-parse|NO_DIRECT_COLD_VECTOR|
|E12|truncated-length|huge-array-count, huge-string-length|PARTIAL_COLD_CASES|
|E13|none|trailing|NO_DIRECT_COLD_VECTOR|
|E14|cpo-digest, acceptance-digest, action-bytes, forum-projection, authorization-digest, execution-binding|none|PARTIAL_COLD_CASES|
|S01|effect-vocabulary|none|PARTIAL_COLD_CASES|
|S02|none|none|NO_DIRECT_COLD_VECTOR|
|S03|none|none|NO_DIRECT_COLD_VECTOR|
|S04|none|none|NO_DIRECT_COLD_VECTOR|
|S05|none|none|NO_DIRECT_COLD_VECTOR|
|S06|none|none|NO_DIRECT_COLD_VECTOR|
|S07|unknown-member, empty-policy|none|PARTIAL_COLD_CASES|
|S08|effect-vocabulary, zero-duration|none|PARTIAL_COLD_CASES|
|S09|positive, different-nonces|none|PARTIAL_COLD_CASES|
|U01|uri-0, uri-7, uri-8|none|PARTIAL_COLD_CASES|
|U02|uri-9, uri-17, uri-20|none|PARTIAL_COLD_CASES|
|U03|uri-1, uri-2, uri-3, uri-10, uri-11, uri-12, uri-13, uri-14, uri-15|none|PARTIAL_COLD_CASES|
|U04|uri-6, uri-16, uri-21, uri-22|none|PARTIAL_COLD_CASES|
|U05|uri-4, uri-5, uri-18, uri-19, uri-20, IPvFuture-uppercase-V|none|PARTIAL_COLD_CASES|
|U06|none|forum-default-port-distinct, forum-case-distinct|NO_DIRECT_COLD_VECTOR|
|T01|abp, opaque-atp, bad-atp|none|PARTIAL_COLD_CASES|
|T02|empty-trust, unknown-local-role|none|PARTIAL_COLD_CASES|
|T03|local-null-key-present, duplicate-malformed-key-entry|none|PARTIAL_COLD_CASES|
|T04|duplicate-key-metadata-ignored|none|PARTIAL_COLD_CASES|
|T05|forum-no-authorization, forum-wildcard|forum-default-port-distinct, forum-case-distinct|PARTIAL_COLD_CASES|
|T06|different-executors, same-key-all-roles-placeholder|none|PARTIAL_COLD_CASES|
|T07|none|trust-over64-positive, trust-over64-last-duplicate|NO_DIRECT_COLD_VECTOR|
|R01|95 exact IDs/hashes listed in TRACEABILITY.json|none|PARTIAL_COLD_CASES|
|R02|bad-time-True, bad-atp, short-signature-before-trust|B1-before-parse, B2-before-parse|PARTIAL_COLD_CASES|
|R03|bad-signature-2, cpo-protected-trailing, ev-action|none|PARTIAL_COLD_CASES|
|R04|forum-projection, authorization-digest, ev-cpo-binding, execution-binding, time-order|none|PARTIAL_COLD_CASES|
|R05|forum-horizon, cpo-horizon, access-horizon|none|PARTIAL_COLD_CASES|
|R06|95 exact IDs/hashes listed in TRACEABILITY.json|none|PARTIAL_COLD_CASES|
|R07|same-key-all-roles-placeholder, different-executors, not-open|none|SCOPE_REVIEW_ONLY|
|R08|none|none|SCOPE_REVIEW_ONLY|
|D01|none|none|DEPLOYMENT_NOT_EXECUTED|
|D02|none|none|DEPLOYMENT_NOT_EXECUTED|
|D03|none|none|DEPLOYMENT_NOT_EXECUTED|
|D04|none|none|DEPLOYMENT_NOT_EXECUTED|
|D05|none|none|DEPLOYMENT_NOT_EXECUTED|
