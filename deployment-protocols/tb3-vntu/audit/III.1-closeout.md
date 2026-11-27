# III.1 retrospective evidence collection closeout

Date: 27 November 2026 (UTC). Independent archive checks performed during III.2.

| Action | Archive status | Result |
|---|---|---|
| III.1-A | SHA256 and ZIP CRC verified; ZIP comment matches baseline | 119 files, historical documentation |
| III.1-B | SHA256, ZIP CRC and 245/245 manifest entries verified | 243 included source files; 243/243 Git blob SHA1 and SHA256 match; 21 screened and 2 sensitive-name omissions; 0/192 evidence |
| III.1-C | SHA256, ZIP CRC and 2/2 manifest entries verified | 192 selections, 0 recovered, 192 unresolved |

III.1-B reported both remote hosts unavailable (`CalledProcessError`), without preserving a diagnostic category. III.1-C reported local response (192 requested), coll and tb3 SSH authentication failures (return code 255). This does not prove file loss, nor independently establish failure of the second SSH hop: the nested path may fail at the first hop. No further recovery cycle or active test is authorised in this checkpoint.

`CLOSED_WITH_LIMITATIONS` is the analytical collection status. Original collector statuses and archive identifiers appear in the common evidence register. The selected-file register contains expected historical hashes, not newly verified primary bytes. Source inventory omissions are not evidence of a defect. Git source identity was checked against the reported blob identifiers; installation also checks these identifiers against the actual historical Git tree.

No original binary archives or raw report contents are committed. The source and document inventories preserve provenance without duplicating existing source trees. Later scientific results (including native DRB1 queue and PI) require separate documentary/primary evidence adjudication, not automatic acceptance from prior conversation. The full deployment protocol is not yet complete.
