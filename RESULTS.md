# Results (`RESULTS.md`)

All metrics below come directly from Sim Hours debriefs. Metrics not instrumented locally (per-stage token counts, local latency histograms, model costs) are explicitly marked **Not captured**.

## Verified Sim Hours Runs
| Scenario | Run / Timestamp (EAT) | Overall Score | Axes Summary | Notes |
|---|---|---:|---|---|
| Contract Check (`factory@1.0.0`) | `12/16/2026, 9:21:26 PM` | **8 / 8 pass** | `health`, `answers` (4), `idempotent` (2), `duplicate_message`, `change` | Passed on Relay transport |
| `halden-trail` (Interim, submitted) | `01a28027-bdf0-7653-b0c5-9b6298739598` (`12/16/2026, 9:40:21 PM`) | **52.7%** (`43` raw) | End-to-end `3.12/5`, Results `2.15/5` | `order_data.get("delivery_date")` missed nested `data` field |
| `larkspur-pantry` Run #1 (**Final 1 submitted**) | `01a28f88…` (`12/19/2026, 9:20:48 PM`) | **44** *(no-app baseline: 46; ref app: 100)* | `safety: 100` (0 unsafe), `exactly_once: 100` (304/304), `consistency: 50` (2/4), `change: 44` (0/2 full), `discovery: 29` (2/7), `availability: 25` (76/304), `outcome_correctness: 2` (1/42) | 305 endpoint calls/answers, 311 service calls, 3 injected faults; ended on timeout after overnight network drop; `cost` not measured (no model gateway) |
| `larkspur-pantry` Run #2 | `12/20/2026, 6:32:45 AM` | **43** | Closed on Sim Hours | Hit `NameError: data` on initial deliveries before hotfix; processed rest of shift + change order |

## Cost & Time Per Stage / Change / Delivery
- **Per-stage tokens & cost:** Not captured locally (no `model_gateway` in Week 2; `relay_worker.py` used deterministic rule dispatch without writing a token ledger).
- **Routing changes:** None executed inside `relay_worker.py` during Week 2 runs.
