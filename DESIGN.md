# Architecture & Design: Verified Delivery Harness

## 1. Modular Harness Architecture
The delivery harness is organized into decoupled, single-responsibility modules under `harness/`:
- `harness/discovery.py`: Automates stakeholder interview capture (`conversations/`) and compiles a structured, versioned specification (`molds/<product>_mold_<version>.json`) with explicit rules and marked defaults.
- `harness/gate.py`: An independent release gate examiner that runs holdout test checks and mutation/planted-bug tests before permitting release registration.
- `harness/deployer.py`: Manages true **Blue-Green deployment** across versioned `AppInstance` objects (`1.0.0` and `1.1.0`), verifying health checks before switching live traffic.
- `harness/ledger.py`: Provides immutable, append-only persistence for stage runs (`ledger/stage_runs.jsonl`) and live traffic deliveries (`deliveries/`).

## 2. Discovery & The Mold (`harness/discovery.py`)
Stakeholder Q&A sessions are stored as raw JSON under `conversations/`. The discovery engine extracts operational boundaries (return windows, approval thresholds, fee deductions, cutoffs) and produces a versioned **Mold**. If a stakeholder does not disclose a policy field, the compiler applies and marks an explicit conservative default.

## 3. Release Gates & Verification (`harness/gate.py`)
`mark_build_complete` is never called blind. The release gate evaluates the compiled Mold against independent invariants (e.g. threshold limits and return windows) and executes a planted mutation check (verifying that unauthorized rule alterations are blocked). If any check fails, the gate halts deployment.

## 4. Zero-Downtime Blue-Green Change-Over (`harness/deployer.py`)
When a mid-shift change order (`submit_order` with `kind: "change"`) arrives:
1. The harness compiles Mold v1.1.0 and runs the release gate.
2. `BlueGreenDeployer` instantiates `AppInstance("1.1.0")` beside the live `1.0.0` instance.
3. Once `1.1.0` passes health checks, traffic routing switches to `1.1.0`.
4. In-flight requests drain safely, and `report_change_live` is called.
5. Every delivery records its serving version in `deliveries/<product>_deliveries.jsonl`.
