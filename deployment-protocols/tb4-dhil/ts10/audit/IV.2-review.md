# IV.2 — Tb4-TS10 deployment protocol review

**Date:** 28 November 2026  
**Document:** SCI-ORAN-DP-TB4-TS10-001, revision 1.0  
**Protocol repository checkpoint:** `a6eb8ca` (author-supplied Git console evidence; remote content was not independently fetched).  
**Protocol ZIP:** `Tb4_TS10_Deployment_Protocol_v1.0.zip`  
**SHA256:** `b1e383262cf180c8ee4af583ba4d1ccb3842d3d4715fd2a32631b8c10c6ded1e`

## Review scope and decision

`IV2_DOCUMENT_REVIEW=CLOSED_PASS_WITH_LIMITATIONS`

Accept revision 1.0 as a private historical engineering protocol and evidence index for the bounded native uplink deployment. This retrospective documentary and computational review was performed by the AI assistant; it is not third-party certification, a new deployment acceptance test, or independent experimental replication. The original document and historical verdicts remain unchanged. The review closes the documentary milestone, not the outstanding scientific qualification of Tb4. No sixth UE attempt is authorised or required for this closeout.

## Verification record

| Check | Result |
|---|---|
| Protocol ZIP and distributed manifest | PASS; SHA256 matches, 27/27 listed files verified |
| LaTeX build | PASS; `make` from a clean PDF state in a temporary extracted copy, 24 A4 pages |
| Extracted PDF text | Identical (`pdftotext -layout`) |
| Visual rendering | 24/24 page raster pairs identical at scale 1.2; rebuilt contact sheets reviewed, no obvious layout defect |
| PDF binary reproducibility | NOT_ESTABLISHED; PDF bytes differ |
| Original evidence archives | 15/15; exact registered inputs, all manifest checks passed (309/309) |
| Historical software ZIP releases | 16/16; ZIP integrity and SHA256 reproduced |
| Recomputed output files | 6/6 byte-identical to the protocol's retained derived CSV/JSON files |
| Corrective release manifest | PASS; 33/33 source members; manifest hash matches the retained pin |
| Final evidence manifest | PASS; identical to the original 14-member manifest |
| Exact retained proof appendices | PASS; 8/8 byte-identical to original members |
| Historical source map (Appendix C) | PASS; 16/16 named source/test paths present in the corrective release |
| Active experiments / RF / device access | 0 / 0 / 0 in this review |

The six reproduced files are `evidence_inventory.csv`, `software_inventory.csv`, `direction_statistics.csv`, `run_statistics.json`, `udp_verification.json` and `shutdown_hash_verification.json`. The supplied auditor was rerun in normal Python mode on a directory containing only the 31 registered originals. Its assertions must not be disabled using Python optimisation flags. This is a repeat computation from original evidence, not an independently implemented second auditor.

## Scientific and operational consistency

- Final corrective archive: `TB4_M2S2B_FINAL_CORRECTIVE_V1_20261126T195938Z_1aa68994_EVIDENCE.tar.gz`, SHA256 `f77890b6210252101fef9b390780db2266310c02b3656d50ff12b2d7ccdee886`.
- Native registration, PDU and UDP are PASS in the original report; `PARTIAL_FINAL_LIVE` and `SAFE_STOP=NOT_PROVEN` remain unchanged. The audit decodes 100 application payloads and 100 captured N3 GTP-U packets, with zero deficit, zero duplicates and 25,600 payload bytes. It does not qualify DL user-plane service or load capacity.
- The final run accounts for 5,558 replies, 5,790 finite Replay cycles and 66,286,392 useful complex samples. Directional effective factors are 10.522823 (DL) and 10.629751 (UL). The UL clipping fraction is 0.0668678159 (6.686782% of scalar components). The protocol correctly separates transport RTT, logical sample-count skew and wall-clock measurements.
- The four active streamer/Replay edges and ten quiet observations (five per port) are retained. Matching native SC16 digests are reported; full private native streams have not been byte-compared independently in this review.
- The original final report confirms UE return code -9, process and group absence, and a SIGINT-to-exit interval of 5.175553968 s. All eleven Core roles exited with code zero; both anchors exited with 137, network cleanup passed and the hardware backend returned zero. These observations do not establish graceful UE or anchor shutdown.
- The retrospective auditor reproduces both watchdog-message hash matches in both historical runs. The source mechanism and historical messages strongly corroborate the internal watchdog as the cause of the forced exit, not the cause of the underlying shutdown delay. There is no direct signal-sender trace or fully proven source-to-binary identity.
- The clock contract is local to the VM. NTP synchronisation is not established; this does not contradict the approved LOCAL_MONOTONIC scope. Cross-host absolute timing and RF synchronisation are not qualified.

## Limitations and disposition

No substantive inconsistency requiring a new protocol revision was identified in the checked material. The private native I/Q streams, complete native logs and full original antecedent Action 16/17/CQ3.3 archives were not available in the reviewed corpus. The cited public DOI contents and the actual remote Git tree were not re-fetched. The document remains a historical protocol requiring authorised private artefacts for complete reconstruction, not a turnkey independently qualified installation package. The title-page draft-for-IV.2 wording describes the immutable v1.0 release before this review; this separate closeout records its subsequent disposition.

## Final status and hand-off

```text
IV2_DOCUMENT_REVIEW=CLOSED_PASS_WITH_LIMITATIONS
TB4_TS10_FUNCTIONAL_DEPLOYMENT=CLOSED_PASS_BOUNDED_UL
TB4_TS10_OPERATIONAL_SHUTDOWN=PASS_WITH_LIMITATIONS
ORIGINAL_EXPERIMENTAL_SERIES=CLOSED_PARTIAL
UE_GRACEFUL_SHUTDOWN=NOT_QUALIFIED
UE_ATTEMPTS_USED=5
NATIVE_ADMISSION=CLOSED_NO_AUTO_RETRY
ADDITIONAL_ATTEMPTS_ALLOWED=0
M3_PREPARATION=RECOMMENDED
M3_ACTIVE_ADMISSION=SEPARATE_AUTHOR_DECISION
```

Recommend closing the deployment documentation programme (Tb3-VNTU and Tb4-TS10) upon repository retention of this review. The next programme is M3 preparation: native DRB1 RLC-byte semantics, PRB actuation/readback, timing-domain and clipping qualification, and an appropriate stop contract, before any separately authorised active Action 18. Actions 19–21 remain future scientific work. No new active operation is implied by this review.
