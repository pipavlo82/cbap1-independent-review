# Ed25519 six-step boundary review

Authority: Section5.2. Order is (1) canonical decode A, (2) canonical decode R, (3) S in [0,L), (4) nonidentity prime-order A, (5) nonidentity prime-order R, (6) uncofactored equation. Wrong signature length belongs to the earlier COSE shape predicate, not these six subconditions. No point/scalar normalization is permitted.

All V3 Ed25519 cases reproduce under the unchanged independent edwards.py. Additional13 fixtures include valid cryptography-generated signature, malformed A and R together, malformed R with S=L, S=L with identity A, both identities, mixed-order A/R, S=0, S=L−1, equation failure, and equation-valid forbidden identities. Python tracing observes actual function calls/line execution in the unchanged verifier; expected ordered stage lists were independently specified from Section5.2. All13 observations match.

Mixed-order points are constructed as B+T for the order-two point T=(0,−1). Since L is odd, [L](B+T)=T, not identity. The A-identity witness uses R=B,S=1; its equation is valid for A=identity but the A restriction forbids it. The R-identity witness uses A=B and S=k, so its equation holds but the R identity is forbidden. These fixtures distinguish profile restrictions from merely failing a random invalid signature. They are public mathematical test data, not operational keys.

## Detection strength

Removing the complete A/R subgroup guards changes observable verification booleans on equation-valid forbidden identities. Removing only R's prime-order check preserves external rejection under the retained prime-order A and uncofactored equation: an accepted equation implies R=[S]B−[k]A is prime-order. This is the historical conditional external equivalence argument, not permission to omit the explicit normative check.

New tracing detects that removal: mixed-order R proceeds to the equation instead of stopping at the fifth subcondition. It is **trace-only detection**, not a semantic output kill. Similarly, moving S checking after A subgroup checking retains all observed external outcomes but violates the required order on combined faults: trace-only detection. The historical survivor results remain frozen and are not rewritten.

Trace evidence is Python-internal execution evidence for this specific implementation, not a standardized diagnostic result member and not constant-time analysis. No private-key code was implemented. Scalar/point controls do not prove resistance to all side channels or cryptographic implementation defects.
