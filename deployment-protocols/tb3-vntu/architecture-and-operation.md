# Tb3-VNTU architecture and operational contract — III.2

**Status:** documentation contract, v1.0, 27 November 2026. Historical qualification is reported, not freshly reproduced. All repository-relative references below refer to commit `569485a774124f18374611219cd999e1d5d5f819` unless a distinct historical revision is explicitly stated.

## 1. Configuration boundaries

BASE-05-ZMQ-001 is software-only 5G SA on tb3-dell, with separate Docker services Open5GS 5GC, srsRAN Project gNB and srsUE. BASE-05 excludes RIC, active E2/KPM, xApps, USRP and RF. Phase 2 is a separate FlexRIC integration and native telemetry profile; later lifecycle and Prompt 12 configurations must retain their own identities. The baseline document itself notes a dirty working tree at the recorded runtime provenance point; no claim of bit-reproducible reconstruction follows from the commit alone.

## 2. Historical architecture

```mermaid
flowchart LR
  Core[Open5GS 5GC] <-->|N2 NGAP / N3 user plane| GNB[srsRAN gNB]
  GNB <-->|ZMQ IQ 11.52 Msamples/s| UE[srsUE]
  UE --- Tun[tun_srsue IPv4 PDU]
  Tun -. logical user-plane path .-> Core
  RIC[FlexRIC / xApp, later phase] -. E2SM-RC .-> GNB
```

The dashed RIC link is not part of BASE-05. Historical Docker subnet 10.53.1.0/24: 5GC .2, gNB .3, UE .4; separate PDU subnet 10.45.1.0/24, UE .2 and UPF gateway .1. gNB TX 2000/RX UE 2001; UE TX 2001/RX gNB 2000. NR band 3, 10 MHz; R03 physical bandwidth 52 PRBs. N2 AMF port 38412. These are historical values, not new site allocation instructions.

## 3. Platform and version identity

Recorded host Ubuntu 24.04.4 LTS, kernel 6.8.0-137-generic, x86_64; Docker 29.7.2, Compose 5.4.0. Sandy Bridge target, SSE4.1/SSE4.2/AVX required; no AVX2/FMA/AVX-512F. BASE-05 Open5GS v2.7.0, gNB 24.10.0, srsUE 23.11. Effective runtime combines `compose.runtime.yml` and `compose.sandybridge.yml`. Original runtime pull policy never; Tb3 override missing with immutable digest references in the architecture document. Private registry access is required if images are missing. Never include credentials in Git. Original native build not fully pinned or bit-reproducible.

Sources: `docs/architecture/TB3-BASE-05-ARCHITECTURE.md`, `deploy/phase-1-baseline/base-05-zmq/`, `deploy/phase-2-flexric/`. Verify effective configuration and image digests for each future operation, not simply image tags.

## 4. Lifecycle and deployment authority

The BASE-05 historical wrappers `scripts/tb3-sandybridge-up.sh` and `scripts/tb3-sandybridge-down.sh` document the original staged sequence: 5GC health (TCP 7777 on 127.0.0.20 inside container), gNB running, srsUE running, then IPv4 on tun_srsue and functional user plane. Container running alone is insufficient. Historical reverse stop UE -> gNB -> Core; no volume removal.

For the later R6-managed platform the canonical mutation authority is `sci-oran/ansible/lifecycle/bin/tb3-lifecycle.sh` on the controller; `scripts/tb3-lifecycle.sh` is a compatibility proxy. Do not mix manual Compose commands with the canonical lifecycle. R6-G at historical commit `a25bd24972b26fa8c31950127cd83c587d25d0e7` reports day-start and day-stop PASS with final STOPPED_CLEAN (containers, network, TUN absent). R6-A records Ansible ok=143, changed=21, failed=0, unreachable=0. These are historical reports; the selected controller logs were not recovered in III.1.

R6-J variable contract binds external inventory for connection/membership, repository group_vars followed by host_vars, with explicit expected branch and host identity. R6-H generic preflight authority `scripts/experiment-harness/lib/preflight.sh`; entrypoint `scripts/experiment-harness/run-experiment.sh`; platform provider `scripts/sci-oran-doctor.sh`, then portable-runtime binding/admission, then final gate. Prompt12-specific admission remains separate. R6-J source repair is not evidence of a live day-start PASS. Refer to corresponding R6-A/G/H/J closure documents in `sci-oran/ansible/lifecycle/docs/`.

## 5. Future operational contract (not execution authorisation)

Before any separately authorised deployment: verify ownership, access, free space/inodes, host identity, repository convergence, immutable image references, inventory and group/host bindings, network non-overlap and evidence destination. Review current canonical wrapper help/source and the exact operation contract. Require fresh operation identity and fail-closed read-only admission before mutation. Preserve existing data, never prune Docker, never replay consumed operation IDs or scientific triggers. Run only the canonical authorised lifecycle. Validate core health, UE tunnel and user-plane readiness, and, for Phase 2, E2 association and actuator readback. On stop, retain evidence before teardown; require clean-state gate, zero failed/unreachable tasks and verify only owned resources were removed. Do not substitute manual stop/down for ordinary managed shutdown. No SSH repair or runtime test is initiated by III.2.

## 6. Scientific qualification boundaries

R03 (17 August 2026) reports one E2SM-RC request, U_CMD/U_ACK/U_APPLIED_READBACK PASS, 25% of 52 PRBs = 13 PRBs, zero NewTx violations, throughput 17.8 -> 7.01 Mbit/s and loss 0 -> 32%. Mean dl_bo 45,396.31 -> 3,978,307.50; native gNB telemetry, KPM disabled. This is a reported R3 overload outcome, not a successful R2 queue controller. Do not equate dl_bo to a measured native DRB1 queue without source-level semantics. Prior negative actuation result remains historical.

T1: local 13-to-26 PRB open-loop SISO at 18 Mbit/s DL. Three estimation replications R01/R02/R03V2; no outlier rejection. Frozen ARX1 a=0.5235206985, b=0.4826205808, equivalent pole time constant 0.309055535 s. Mean LORO NRMSE 27.268449%; independent R04 reported gain APE 5.600389% <=23.765052%, NRMSE 24.949970% <=35.626969%. Original status VALIDATED_ON_TRUE_R04_HOLDOUT. No global linearity, reverse transition equivalence, or controller synthesis authorised by T1 alone. T2 R04 raw capture retained but scientific validation not established. Do not conflate archive retention with a successful transition.

Sources: `docs/11r-runtime-prb-actuation-handoff.md`, `docs/12-t1-13to26-identification-closeout.md`, `datasets/records/DS-20261013-001-prompt12-t2-26to39-r04/dataset-metadata-v1.0.0.json`.

## 7. Evidence and acceptance

See `audit/qualification-matrix.csv`, `evidence-index/` and `../common/evidence-register.csv`. Source identity and collection integrity are independently checked, but none of the 192 selected primary files was recovered. Full protocol III.3 must incorporate configuration/command detail, scope-specific evidence, and explicit gaps. Later published Tb3 data can be reviewed separately without repeating historical experiments. This document does not declare full deployment acceptance, KPM, native DRB1 queue measurement, PI, MIMO or MPC qualified on its own.
