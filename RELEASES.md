# Releases (`RELEASES.md`)

Only releases actually recorded by Sim Hours are listed. `commit_sha` is `N/A` because this MVP runs in-process rather than deploying from per-product git repositories.

| Product | Version | Sim Hours Run ID | Observed Timestamp | `commit_sha` | Evidence |
|---|---|---|---|---|---|
| `halden-trail` | `1.0.0` | `01a28027-bdf0-7653-b0c5-9b6298739598` | `2026-12-16` (seq 15) | N/A (in-process MVP) | Sim Hours run event log & `mark_build_complete` stdout |
| `larkspur-pantry` | `1.0.0` | `01a28f88…` (**submitted**) | `2026-12-19, 9:20:48 PM EAT` | N/A (in-process MVP) | Sim Hours debrief timeline (`Recorded artifact 1.0.0`) |
| `larkspur-pantry` | `1.0.0` | Run #2 (`12/20/2026, 6:32:45 AM EAT`) | `2026-12-20T03:32:45Z` (seq 13) | N/A (in-process MVP) | `relay_worker.py` stdout (`mark_build_complete` ok=True) |
| `larkspur-pantry` | `1.1.0` | Run #2 (`12/20/2026, 6:32:45 AM EAT`) | `2026-12-20` (mid-shift change) | N/A (in-process MVP) | `relay_worker.py` stdout (`change` order received; `report_change_live` returned `None`) |
