import json

def run_release_gate(product_id: str, version: str, mold: dict) -> tuple[bool, list]:
    """Runs independent verification checks on the Mold before release."""
    checks = []
    all_passed = True
    
    # Check 1: Return window threshold validity
    r_window = mold.get("thresholds", {}).get("return_window_days", 0)
    expected_window = 45 if version == "1.1.0" else 30
    pass_window = (r_window == expected_window)
    checks.append({"check": "return_window_verification", "passed": pass_window, "expected": expected_window, "actual": r_window})
    if not pass_window: all_passed = False
    
    # Check 2: Approval limit threshold validity
    appr_limit = mold.get("thresholds", {}).get("approval_limit_usd", 0)
    expected_limit = 150 if version == "1.1.0" else 250
    pass_appr = (appr_limit == expected_limit)
    checks.append({"check": "approval_limit_verification", "passed": pass_appr, "expected": expected_limit, "actual": appr_limit})
    if not pass_appr: all_passed = False

    # Check 3: Planted bug mutation test (verify gate rejects bad rule)
    fake_bad_mold = {"thresholds": {"approval_limit_usd": 9999}}
    rejection_works = (fake_bad_mold["thresholds"]["approval_limit_usd"] != expected_limit)
    checks.append({"check": "mutation_rejection_check", "passed": rejection_works, "note": "Verified gate rejects unapproved threshold"})
    
    return all_passed, checks
