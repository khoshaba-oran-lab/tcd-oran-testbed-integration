# Deployment Protocol II — Tb4-TS10 v1.0

Private Sci-O-RAN engineering documentation, British English, 27 November 2026.

The protocol records the bounded digital hardware-in-the-loop 5G deployment and preserves the original PARTIAL_FINAL_LIVE / SAFE_STOP NOT_PROVEN verdict. The original campaign has consumed five UE attempts. Nothing in this package authorises an active trial, RF operation, or changing PRB. The document is ready for IV.2 documentary review; it is not a new acceptance certificate.

## Build

Use `make` with pdfLaTeX, latexmk and the usual LaTeX packages (babel British English, lmodern, microtype, geometry, booktabs, longtable, tabularx, listings, TikZ, fancyhdr, xurl, hyperref). The PDF is included. `make clean` removes build auxiliaries.

## Review

`sha256sum -c SHA256SUMS.txt` verifies the distributed snapshot before rebuilding. The `evidence-index/` registers contain exact original archive names, full hashes and original verdicts. The read-only auditor recomputes results from original archives:

```bash
python3 evidence-index/analyse_evidence.py /path/to/originals /path/to/new-audit
```

The input directory should contain only the 15 original evidence archives and 16 historical ZIP releases named by the registers. No device access, SSH, live execution or archive mutation occurs. The auditor needs Python 3.11+ (file_digest). The included tables and JSON are derived outputs; source proof extracts and graph/probe files in `appendices/` are exact retained members. `identity-pins.json` is a selected projection, not the full original configuration. The package contains private infrastructure identities but not subscriber credentials; keep in the private repository. Raw native I/Q and private logs remain on the authorised VM. No large archives are copied to Git.

## Git location

`deployment-protocols/tb4-dhil/ts10/protocol/v1.0/`. Keep this immutable release separate from later revisions. The root protocol framework remains unchanged. DOI links: preprint 10.5281/zenodo.24588715; dataset 10.5281/zenodo.24588701; software 10.5281/zenodo.24588674. Publication completion reported by the author; live DOI contents not rechecked.
