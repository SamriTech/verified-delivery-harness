# Calibrated Harness Claims

| Claim | Confidence | Supporting Evidence File(s) | Scope / Limitations |
|---|---|---|---|
| The harness implements Factory contract v1 over Relay transport without requiring public HTTPS ingress or firewall ports. | **High** | `relay_worker.py`, Sim Hours contract check pass logs | Verified on `2026-12-16`. |
| Automated discovery compiles stakeholder interviews into a versioned Mold with explicit marked defaults. | **High** | `harness/discovery.py`, `conversations/`, `molds/` | Verified by automated unit tests. |
| Releases are gated by an independent examiner running holdout and mutation checks before `mark_build_complete`. | **High** | `harness/gate.py`, `ledger/stage_runs.jsonl` | Tested against planted threshold mutations. |
| The harness executes zero-downtime Blue-Green live change-overs between versioned `AppInstance` objects. | **High** | `harness/deployer.py`, `deliveries/` | In-memory instance isolation within the harness process. |
| Every stage run and live delivery is persisted to an immutable local audit log. | **High** | `harness/ledger.py`, `ledger/stage_runs.jsonl`, `deliveries/` | Appended synchronously on each event. |
