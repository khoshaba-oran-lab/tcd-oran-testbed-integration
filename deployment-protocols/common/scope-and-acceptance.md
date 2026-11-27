# Scope and acceptance

Separate design/configuration, historical reported observations, independently verified archive bytes, independently reproduced measurements, and fresh live qualification. Preserve original verdicts verbatim; label analytical statuses separately. No promotion from a checksum or source-code review to a runtime PASS.

Scientific scope: native queue occupancy Q_bytes in bytes; datagram equivalents are derived, not measured. R1: no measurable persistent queue; R2: measurable queue within loss/QoS requirements; R3: observed loss or violation of predefined QoS. Zero UDP deficit is a control constraint, alongside minimisation of PRB-time and queue size within the operating region. Record logical versus wall-clock time separately. No RF operation or active experiment is authorised by a documentation commit.

Use READ_ONLY_PRECONDITIONS -> PASS -> MUTATION for future authorised operations. Record exact source revisions, runtime identities, scope, measurement units, UTC, clocks, safety gates, original evidence hashes and limitations. Do not replay consumed scientific triggers or lifecycle operation IDs.
