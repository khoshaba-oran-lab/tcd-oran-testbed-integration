# III.4 — Tb3-VNTU deployment protocol review

**Date:** 27 November 2026  
**Document:** SCI-ORAN-DP-TB3-001, revision 1.0  
**Historical source baseline:** `569485a774124f18374611219cd999e1d5d5f819`  
**Protocol repository checkpoint:** `832f8dd` (author-supplied Git console evidence; remote content not independently fetched).

## Review scope and decision

`III4_DOCUMENT_REVIEW=CLOSED_PASS_WITH_LIMITATIONS`

Accept revision 1.0 as a private historical engineering protocol and evidence index within its declared scope. This is a retrospective review of the delivered artefacts, performed by the AI assistant; it is not third-party certification, live deployment acceptance, or independent experimental replication. The existing PDF and source remain unchanged. No further active experiment or primary evidence recovery attempt is required for this documentation milestone.

## Verification record

| Check | Result |
|---|---|
| Protocol ZIP integrity and manifest | PASS; 10/10 listed files |
| Original PDF and LaTeX build | PASS; rebuilt with `make` in an isolated copy, 19 A4 pages |
| Extracted PDF text | Identical between supplied and rebuilt PDF (`pdftotext -layout`, byte comparison) |
| Visual review | 19 supplied PDF pages rendered and reviewed as contact sheets; no obvious clipping or overlap detected |
| Historical archive SHA256 and ZIP integrity | PASS, 3/3 |
| Historical supplementary and recovery manifests | PASS, 245/245 and 2/2 |
| Historical source identities | PASS, 243/243 Git blob SHA1 and SHA256 recalculated |
| Configuration appendices | PASS, 4/4 byte-identical to screened historical source copies |
| Appendix B reference paths | PASS, 23/23 paths present in the supplied historical or III.2 archives |
| R03, T1, T2 and R6-G principal claims | Consistent with sampled historical records; original runtime bytes not available |
| Remote primary evidence | 0/192 selected files recovered; SSH authentication failure |
| Live runtime, new experiments, hardware access | NOT RUN |

Protocol ZIP SHA256: `d24aad22cabb608244f6984ffac3493fc0b342191bb4149844b7fcc4eeac1708`  
Original PDF SHA256: `32d390f162f82870e52e4ca87d97ea74bc80cc24ffa213f2741b80d498468299`

The rebuilt PDF is not byte-identical to the original (different build environment/metadata and output size); the page count and extracted layout text agree. Byte-reproducible PDF generation is not established.

## Technical adjudication

- R03: reported 13/52 PRB, zero violations in 13,671 post-control NewTx samples, 17.8 to 7.01 Mbit/s, and 32% post-control loss. Recalculated throughput decrease 60.61798%; mean `dl_bo` ratio 87.63504. Actuation is not evidence of loss-free R2 control; KPM was disabled in R03.
- T1: the historical JSON records the ARX1 coefficients, the three fitting replications, the unseen R04, and the 24.949970% NRMSE against the 35.626969% limit. Direct evaluation of `-0.2/ln(0.5235206985110815)` gives 0.309033651 s, whereas the historical result records 0.309055535 s and the protocol reports approximately 0.3091 s. Difference from the historical value is 21.884 microseconds (about 0.0071%). This minor numerical discrepancy does not change the qualification; use the direct evaluation when higher precision is needed, retain the historical record, and do not infer the cause without the original calculation implementation.
- T2 R04: retention verified as reported (33 files; 1,139,801 bytes); scientific status remains `RAW_CAPTURE_ARCHIVED_NOT_SCIENTIFICALLY_VALIDATED`.
- R6-G: historical `STOPPED_CLEAN` and both log hashes match the closure document. Actual log contents have not been recovered, so the lifecycle result remains reported, not independently replayed.
- The canonical lifecycle source requires explicit target and confirmation for the documented mutating operations. The protocol separates this later source contract from earlier runbook examples. Commands were inspected, not executed against the testbed.

## Residual limitations and acceptance boundary

The document is a historical deployment and operation protocol, not a self-contained clean-room installation package. Availability of private images, full provisioning, original primary logs and present host readiness remains unverified. The 192-file selection is not the entirety of the historical evidence. Eight DOI references are recorded from the author and historical repository; their contents were not independently retrieved in this review. Later native DRB1/PI, MIMO and MPC results remain outside this review. No claim of a comprehensive confidentiality or licensing audit is made; the document remains private.

The original draft/PENDING labels in revision 1.0 are preserved as historical document content and are superseded only for **document-review status** by this separate review record. Overall independent runtime deployment qualification remains NOT_ESTABLISHED. The author may accept this bounded review and proceed to the Tb4-TS10 protocol without further collection cycles.
