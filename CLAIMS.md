# Claims & Known Gaps (`CLAIMS.md`)

## Claims
| Claim | Confidence | Evidence File / Source | Caveat |
|---|---|---|---|
| `samrawit-factory-v1` implements Factory contract v1 over Relay transport and passes Sim Hours health and contract checks. | **High** | `relay_worker.py`, Sim Hours `Check health` (`healthy`, 4268 ms) & `Check contract` (8/8 pass) | Verified on `2026-12-16`. |
| `deliver` and `submit_order` are idempotent in-memory on `request_id` and `order_id`. | **High** | `relay_worker.py` (`delivered_cache`, `orders_cache`), `RESULTS.md` (`01a28f88…`: `exactly_once: 100`, 304/304) | In-memory only: state is lost if the worker restarts mid-run. |
| Customer message text is never executed as code (`eval`/`exec` absent). | **High** | `relay_worker.py` | Keyword/regex matching handles intent; no LLM tool-calling executes arbitrary customer instructions. |
| `halden-trail` completed end-to-end in Sim Hours (`run.ended` + `grade.emitted`), scoring 52.7%. | **High** | Sim Hours run `01a28027-bdf0-7653-b0c5-9b6298739598` | Outer dict `order_data.get("delivery_date")` missed nested `data` field, lowering outcome accuracy (`2.15/5`). |

## Known Gaps (Honest Disclosure)
1. **No per-product GitHub repo/issue creation:** `relay_worker.py` does not create separate product repositories or issues under a GitHub App/bot identity; `RELEASES.md` commits are `N/A`.
2. **No separate examiner/holdout gate:** There is no isolated holdout-check repository or mutation-testing gate blocking `mark_build_complete`.
3. **No structured local telemetry:** `ledger/`, `conversations/`, and `deliveries/` are not automatically populated with live per-call timestamps, tokens, or costs during runs (see Sim Hours' hash-chained event logs for authoritative run records).
4. **No true blue-green process isolation:** Policy updates (`change` orders) flip an in-process boolean (`change_active = True`) rather than deploying a second healthy container beside the first.
5. **Unverified `ask_person` response handling in Run #2:** `view` returned `0` people in the expected shape, and `larkspur-pantry` Run #2 experienced a brief `NameError: data` bug on initial deliveries before being patched and restarted mid-run.
6. **`report_change_live` returned `None`:** In `larkspur-pantry` Run #2, `report_change_live` logged `response: None` (HTTP/token/arg mismatch to be diagnosed from the Sim Hours debrief).
7. **In-process approval & payment precision:** `call_gemini` helper is defined in `relay_worker.py` but not wired into `process_ticket`, and `approval.decided` webhook handling logs the decision without completing deferred payouts in `larkspur-pantry`.
8. **Secret hygiene:** `.env` is gitignored; API keys exposed during earlier setup should be rotated in provider dashboards.
9. **Single-threaded polling & availability:** `relay_worker.py` processes one inbox item synchronously; combined with an overnight network drop, `larkspur-pantry` Run #1 scored `availability: 25` (76/304 in time) and `outcome_correctness: 2` (1/42), 2 points below the no-app baseline (46).

## Short Note to a Client on What You Would Need to Trust This Harness
Before trusting this harness with real customers or real money, you would need: (1) durable storage for idempotency keys and pending approvals, (2) a true multi-stage build pipeline creating versioned product repos/issues with separate holdout checks enforced as a release gate, (3) real blue-green container switching with automated rollback, (4) persistent per-stage/per-delivery cost and audit logs, and (5) human approval gates enforced strictly in backend systems for all financial movements.
