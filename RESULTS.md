# Results (`RESULTS.md`)

## Verified Sim Hours Runs
All figures below come strictly from Sim Hours run records; metrics not instrumented locally (per-stage token/cost breakdown and local delivery latency logs) are explicitly marked **Not captured**.

| Scenario | Run / Status | Observed Score | Notes |
|---|---|---|---|
| Contract Check (`factory@1.0.0`) | `12/16/2026, 9:21:26 PM EAT` | **8 / 8 rules passed** | `health`, `answers` (4 tools), `idempotent` (2), `duplicate_message`, `change` |
| `halden-trail` (Interim) | `01a28027-bdf0-7653-b0c5-9b6298739598` (submitted) | **52.7% (`43` raw, End-to-end `3.12/5`, Results `2.15/5`)** | `delivery_date`/`lines` nested under `data` caused missed refunds |
| `larkspur-pantry` Run #1 (submitted) | `12/19/2026, 9:20:48 PM EAT` (`closed`) | **44** (`non_existent`) | Submitted to TenX; `ask_person` failed on `invalid_args` and overnight network drop interrupted tail |
| `larkspur-pantry` Run #2 | `12/20/2026, 6:32:45 AM EAT` (`closed`) | **43** (`non_existent`) | Hit `NameError: data` on initial deliveries before hotfix; processed rest of shift + change order |

## Cost & Time Per Stage / Change / Delivery
- **Per-stage tokens & cost:** Not captured locally (Sim Hours does not provide `model_gateway` in Week 2; `relay_worker.py` uses deterministic rule dispatch without writing a token ledger).
- **Routing changes:** None executed inside `relay_worker.py` during Week 2 runs.
