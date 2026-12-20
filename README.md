# Samrawit Delivery Harness (`samrawit-factory-v1`)

A **Factory contract v1** front-door and runtime relay harness built for **Sim Hours** (TRP2 Week 2). It connects outbound over the **Relay transport** (`https://simhours.10academy.org/api/mcp/relay`), passes all 8 contract checks (`health`, `answers`, `idempotent`, `duplicate_message`, `change`), performs stakeholder discovery (`view`, `ask_person`, `policy_list`), registers releases (`mark_build_complete`), serves live shift deliveries (`ticket.created`, `schedule.packing_report`), handles `approval.decided` webhooks, and processes mid-shift change orders (`report_change_live`).

## Registered Harnesses & Models
- **Runtime:** Python 3.13 (`relay_worker.py`), using `requests.Session` connection pooling.
- **Configured Models (via `.env`):** `google/gemini-3-flash-preview` (`GEMINI_API_KEY`) and `openrouter/nvidia/nemotron-3.5-super-vl:free` (`OPENROUTER_API_KEY`).
- **Transport:** Sim Hours Relay MCP (`endpoint_inbox_next`, `endpoint_inbox_ack`, `endpoint_reply`).

## How to Start It
```bash
cp .env.example .env   # add SIMHOURS_RELAY_KEY and model API keys
python relay_worker.py
```

## Credits & Original Work
- Protocol conforms to the Sim Hours **Factory contract v1 & schema guide**.
- Architecture framing informed by Böckeler (2025, 2026), Fowler (2010), and McCarthy (2026).
- All code in `relay_worker.py` and documentation/records in this repository were written for this submission.
