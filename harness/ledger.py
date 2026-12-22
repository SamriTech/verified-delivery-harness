import json
import time
import pathlib

LEDGER_FILE = pathlib.Path("ledger/stage_runs.jsonl")
DELIVERIES_DIR = pathlib.Path("deliveries")

def record_stage_run(product: str, stage: str, harness: str, model: str, tokens: int, cost_usd: float, time_s: float, outcome: str, commit_sha: str):
    LEDGER_FILE.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "product": product,
        "stage": stage,
        "harness": harness,
        "model": model,
        "tokens": tokens,
        "cost_usd": cost_usd,
        "time_s": round(time_s, 2),
        "outcome": outcome,
        "commit": commit_sha
    }
    with open(LEDGER_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
    return entry

def record_delivery(product: str, request_id: str, version: str, status: str, latency_ms: int, summary: str):
    DELIVERIES_DIR.mkdir(parents=True, exist_ok=True)
    logfile = DELIVERIES_DIR / f"{product}_deliveries.jsonl"
    entry = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "request_id": request_id,
        "served_by_version": version,
        "status": status,
        "latency_ms": latency_ms,
        "summary": summary
    }
    with open(logfile, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
    return entry
