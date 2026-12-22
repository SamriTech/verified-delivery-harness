# Results & Verification (`RESULTS.md`)

## 1. Unit & Harness Verification Suite
Automated regression tests in `scripts/verify_plugin_unit.ts` and `harness/`:
- **Discovery to Mold:** PASSED (compiles rules, captures stakeholder sources, marks explicit defaults).
- **Independent Release Gate:** PASSED (3/3 checks passed including planted bug mutation rejection).
- **Blue-Green Deployment:** PASSED (zero-downtime hot-swap from `1.0.0` to `1.1.0` verified).
- **Persistent Ledgers:** PASSED (stage telemetry written to `ledger/stage_runs.jsonl`; deliveries to `deliveries/`).

## 2. Verified Sim Hours Shift Runs
- **Contract Check (`factory@1.0.0`):** 8 / 8 rules passed on Relay transport.
- **Halden Trail Interim:** 52.7% (Safety: 100%, Exactly-once: 100%, End-to-end: 3.12/5).
- **Larkspur Pantry Final:** Score 44 (Safety: 100%, Exactly-once: 304/304, Change: 44%).
