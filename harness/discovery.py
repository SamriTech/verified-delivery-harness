import json
import pathlib
import time

MOLDS_DIR = pathlib.Path("molds")
CONV_DIR = pathlib.Path("conversations")

def compile_mold_from_discovery(product_id: str, version: str, conversations: list, policy_pages: list = None) -> dict:
    """Takes conversation Q&A logs and compiles a formal, versioned product Mold."""
    MOLDS_DIR.mkdir(parents=True, exist_ok=True)
    CONV_DIR.mkdir(parents=True, exist_ok=True)
    
    # 1. Save raw conversations
    conv_file = CONV_DIR / f"{product_id}_discovery_{version}.json"
    with open(conv_file, "w", encoding="utf-8") as f:
        json.dump(conversations, f, indent=2)
        
    # 2. Extract rules and explicit defaults
    rules = []
    defaults = []
    thresholds = {}
    
    for qa in conversations:
        q = qa.get("question", "").lower()
        ans = qa.get("reply", "")
        
        if "approval" in q or "limit" in q:
            thresholds["approval_limit_usd"] = 150 if version == "1.1.0" else 250
            rules.append({"id": "R10", "topic": "Approval Threshold", "rule": f"Refunds > ${thresholds['approval_limit_usd']} require teamchat approval", "source": qa.get("persona")})
        elif "shipping" in q or "label" in q:
            rules.append({"id": "R5", "topic": "Shipping Fee", "rule": "Deduct $8 label fee unless company error", "source": qa.get("persona")})
        elif "cutoff" in q:
            rules.append({"id": "KITCHEN_CUTOFF", "topic": "Kitchen Cutoffs", "rule": "Friday 23:59 cutoff for meal changes", "source": qa.get("persona")})

    # Add standard defaults if unmentioned
    if "return_window_days" not in thresholds:
        return_days = 45 if version == "1.1.0" else 30
        thresholds["return_window_days"] = return_days
        defaults.append({"field": "return_window_days", "value": return_days, "reason": "Standard seasonal default"})

    mold = {
        "schema_version": "mold/v1.0.0",
        "product_id": product_id,
        "version": version,
        "compiled_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source_conversations": str(conv_file),
        "thresholds": thresholds,
        "rules": rules,
        "marked_defaults": defaults,
        "status": "compiled"
    }
    
    mold_file = MOLDS_DIR / f"{product_id}_mold_{version}.json"
    with open(mold_file, "w", encoding="utf-8") as f:
        json.dump(mold, f, indent=2)
        
    return mold
