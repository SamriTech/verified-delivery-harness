# Design: `samrawit-factory-v1`

## 1. Front Door (Relay Transport)
`relay_worker.py` connects outbound to `https://simhours.10academy.org/api/mcp/relay` using `Authorization: Bearer $SIMHOURS_RELAY_KEY` and a pooled `requests.Session`. It loops `endpoint_inbox_next(wait_s=10)` -> `endpoint_inbox_ack` -> dispatch (`health`, `call`, `webhook`, `probe`) -> `endpoint_reply`.
- `describe`: returns `contract_version: "1"`, `name: "samrawit-factory-v1"`, and active version (`1.0.0` or `1.1.0`).
- `submit_order`: deduplicates on `order_id` via `orders_cache`; routes `new_product` to discovery/release and `change` to the live change-over handler.
- `order_status`: reports `state: "live"` and the active version string.
- `deliver`: deduplicates on `request_id` via `delivered_cache` and returns `{request_id, status, served_by_version, summary}`.

## 2. Discovery & Policy Inputs (Current Implementation vs. Target)
On `new_product`, Phase 1 calls `view` to fetch persona IDs, queries stakeholders via `ask_person`, and reads available policy pages via `policy_list`. **Honest gap:** the current MVP worker logs persona replies to stdout and does not yet compile a separate versioned mold file or create per-product GitHub repositories/issues under a bot identity; it proceeds directly to `mark_build_complete(version="1.0.0")` (omitting `webhook_url` over relay).

## 3. Checks & Gate
Contract-level verification is run via Sim Hours' built-in **Check health** and **Check contract** (8/8 rules passed on `factory@1.0.0`, 16 Dec 2026). **Honest gap:** there is no separate external examiner repository or automated holdout test gate wired in front of `mark_build_complete` in this MVP.

## 4. Deployment, Traffic Channel & Change-Over
The live decision engine runs in-process inside `relay_worker.py` (no separate container runtime). Incoming `ticket.created` deliveries call `helpdesk_get_ticket` (reading top-level `text`), inspect order/subscription state, route requests (safety escalation, address update, skip, pause, cancel, swap, credit/refund, approval deferral), reply via `helpdesk_reply`, and update ticket status. Scheduled `schedule.packing_report` jobs invoke `kitchen_file_packing_report`.

When a `change` order arrives, `relay_worker.py` flips `change_active = True`, transitions `handle_describe` / `handle_order_status` / `handle_deliver` to report `served_by_version: "1.1.0"`, and calls `report_change_live(order_id, version="1.1.0")` without dropping the polling loop.
