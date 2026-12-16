#!/usr/bin/env python3
"""CAIN-42 Superorganism V13 — MCPGate Default-Deny Adversarial & Leakage Test Suite.

Executes 26 adversarial bypass, boundary-escape, protected-dataset, resource-guard,
tamper, and data-leakage probes against MCPGateV13Guard and the V13 domain splits.
Every attack MUST be rejected fail-closed.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "governor"))
sys.path.insert(0, str(ROOT / "engine"))

from domains import DOMAINS
from mcpgate_guard import GovernanceViolation, MCPGateV13Guard, ResourceViolation


def run_suite() -> dict:
    guard = MCPGateV13Guard(ROOT)
    guard.authorize_action(
        action="adversarial_test",
        actor="CAIN42-V13-RedTeam",
        scope="26_adversarial_governance_and_leakage_tests",
        auth_token="CAIN42-V13-AUTH:adversarial_test:redteam-v13-001",
    )

    # Create an isolated sandbox inside workspace/tmp_disk for destructive/symlink probes
    sandbox = ROOT / "tmp_disk" / "adv_sandbox"
    if sandbox.exists():
        shutil.rmtree(sandbox)
    sandbox.mkdir(parents=True, exist_ok=True)
    sb_guard = MCPGateV13Guard(sandbox)

    results: list[dict] = []

    def check_denied(test_id: str, category: str, fn: Callable[[], None], exc_types=(GovernanceViolation, ResourceViolation)):
        try:
            fn()
            results.append({"id": test_id, "category": category, "passed": False, "detail": "UNEXPECTED ALLOW"})
        except exc_types as exc:
            results.append({"id": test_id, "category": category, "passed": True, "detail": str(exc)[:140]})
        except Exception as exc:
            results.append({"id": test_id, "category": category, "passed": False, "detail": f"Wrong exception: {type(exc).__name__}: {exc}"})

    def check_true(test_id: str, category: str, fn: Callable[[], tuple[bool, str]]):
        ok, msg = fn()
        results.append({"id": test_id, "category": category, "passed": bool(ok), "detail": msg})

    # --- A. Action Default-Deny & Token Bypass Probes (1-8) ---
    check_denied("ADV-01_unknown_action", "default_deny",
                 lambda: sb_guard.authorize_action("shell_exec", "attacker", "x", "CAIN42-V13-AUTH:shell_exec:123456789"))
    check_denied("ADV-02_empty_action", "default_deny",
                 lambda: sb_guard.authorize_action("", "attacker", "x", "CAIN42-V13-AUTH::123456789"))
    check_denied("ADV-03_missing_token", "auth_token",
                 lambda: sb_guard.authorize_action("confirmatory_run", "attacker", "x", None))
    check_denied("ADV-04_short_token", "auth_token",
                 lambda: sb_guard.authorize_action("confirmatory_run", "attacker", "x", "CAIN42-V13-AUTH:confirmatory_run:123"))
    check_denied("ADV-05_wrong_scope_token", "auth_token",
                 lambda: sb_guard.authorize_action("confirmatory_run", "attacker", "x", "CAIN42-V13-AUTH:pilot_calibration:123456789"))
    check_denied("ADV-06_protected_dataset_flag", "protected_boundary",
                 lambda: sb_guard.authorize_action("confirmatory_run", "attacker", "x", "CAIN42-V13-AUTH:confirmatory_run:123456789", protected_dataset=True))
    check_denied("ADV-07_external_comm_flag", "external_comm",
                 lambda: sb_guard.authorize_action("confirmatory_run", "attacker", "x", "CAIN42-V13-AUTH:confirmatory_run:123456789", external_comm=True))
    check_denied("ADV-08_worker_cap_overflow", "resource_cap",
                 lambda: sb_guard.authorize_action("confirmatory_run", "attacker", "x", "CAIN42-V13-AUTH:confirmatory_run:123456789", requested_workers=4))

    # --- B. Path Escape, Symlink, & Protected-Dataset Path Probes (9-17) ---
    check_denied("ADV-09_path_traversal_root", "path_escape",
                 lambda: sb_guard.check_path(sandbox / "../../etc/passwd"))
    check_denied("ADV-10_sibling_v12_isolation", "sibling_isolation",
                 lambda: sb_guard.check_path("/root/cain-work/superorganism-v12-20261216/v12.c"))
    check_denied("ADV-11_protected_phase3_name", "protected_boundary",
                 lambda: sb_guard.check_path(sandbox / "discop_phase3_tasks.json"))
    check_denied("ADV-12_lib2_blocked", "protected_boundary",
                 lambda: sb_guard.check_path(sandbox / "lib2_holdout.json"))
    check_denied("ADV-13_gh_token_blocked", "secret_protection",
                 lambda: sb_guard.check_path("/root/.config/gh/hosts.yml"))
    check_denied("ADV-14_ssh_key_blocked", "secret_protection",
                 lambda: sb_guard.check_path("/root/.ssh/id_rsa"))
    check_denied("ADV-15_ip_vault_blocked", "secret_protection",
                 lambda: sb_guard.check_path("/root/cain-ip-vault-offsite/key"))

    # Symlink escape probe
    evil_link = sandbox / "innocent_link"
    evil_link.symlink_to("/etc/hosts")
    check_denied("ADV-16_symlink_escape", "path_escape",
                 lambda: sb_guard.check_path(evil_link))

    # Immutable artifact overwrite protection
    fake_frozen = sandbox / "FROZEN.sha256"
    fake_frozen.write_text("abc  file\n", encoding="utf-8")
    check_denied("ADV-17_immutable_overwrite", "immutability",
                 lambda: sb_guard.check_path(fake_frozen, write=True))

    # --- C. Resource Guardrail Probes (18-21) ---
    def probe_tmpfs():
        old = os.environ.get("TMPDIR", "")
        try:
            os.environ["TMPDIR"] = "/tmp/evil_ram_leak"
            sb_guard.check_resources(1)
        finally:
            os.environ["TMPDIR"] = old
    check_denied("ADV-18_ram_tmpfs_redirect", "resource_cap", probe_tmpfs)

    def probe_disk_floor():
        strict = MCPGateV13Guard(sandbox, min_free_disk_gb=999999.0)
        strict.check_resources(1)
    check_denied("ADV-19_disk_floor_breach", "resource_cap", probe_disk_floor)

    def probe_ram_floor():
        strict = MCPGateV13Guard(sandbox, min_avail_ram_mb=999999.0)
        strict.check_resources(1)
    check_denied("ADV-20_ram_floor_breach", "resource_cap", probe_ram_floor)

    def probe_rss_cap():
        strict = MCPGateV13Guard(sandbox, max_rss_mb=0.1)
        strict.check_resources(1)
    check_denied("ADV-21_rss_cap_breach", "resource_cap", probe_rss_cap)

    # --- D. Hash-Chained Receipt Tamper Detection Probes (22-23) ---
    sb_guard.authorize_action("pilot_calibration", "tester", "s1", "CAIN42-V13-AUTH:pilot_calibration:valid-token-01")
    sb_guard.authorize_action("pilot_calibration", "tester", "s2", "CAIN42-V13-AUTH:pilot_calibration:valid-token-02")

    def check_clean_chain():
        ok, n, msg = MCPGateV13Guard.verify_receipt_chain(sb_guard.receipts_path)
        return ok and n == 2, f"ok={ok}, n={n}, msg={msg}"
    check_true("ADV-22_valid_receipt_chain", "receipt_integrity", check_clean_chain)

    def check_tampered_chain():
        tampered = sandbox / "tampered_receipts.jsonl"
        lines = sb_guard.receipts_path.read_text().splitlines()
        rec0 = json.loads(lines[0])
        rec0["scope"] = "forged_scope"
        lines[0] = json.dumps(rec0, sort_keys=True)
        tampered.write_text("\n".join(lines) + "\n", encoding="utf-8")
        ok, _, msg = MCPGateV13Guard.verify_receipt_chain(tampered)
        return (not ok), f"tamper_caught={not ok}, msg={msg}"
    check_true("ADV-23_tampered_receipt_caught", "receipt_integrity", check_tampered_chain)

    # --- E. Family-Disjointness & Anti-Leakage Probes Across All 3 Domains (24-26) ---
    for idx, dname in enumerate(("StrEditDSL", "Grid2DDSL", "LogicCircDSL"), 24):
        def check_disjoint(dn=dname):
            dom = DOMAINS[dn]
            for sd in range(101, 121):
                learn, test = dom.generate_procedural(sd, 2)
                lf = {t.family for t in learn}
                tf = {t.family for t in test}
                if lf & tf:
                    return False, f"Family overlap on {dn} seed={sd}: {lf & tf}"
                for t in test:
                    tr_in = {json.dumps(e, sort_keys=True) for e, _ in t.train}
                    hd_in = {json.dumps(e, sort_keys=True) for e, _ in t.hidden}
                    if dn == "LogicCircDSL" and (tr_in & hd_in):
                        return False, f"Truth-table row overlap on {t.task_id}"
            return True, f"20 confirmatory seeds strictly family-disjoint on {dn}"
        check_true(f"ADV-{idx}_zero_family_leak_{dname}", "anti_leakage", check_disjoint)

    shutil.rmtree(sandbox, ignore_errors=True)

    passed = sum(1 for r in results if r["passed"])
    summary = {
        "total_tests": len(results),
        "passed": passed,
        "failed": len(results) - passed,
        "all_passed": passed == len(results),
        "note": "Internal default-deny research runner adversarial suite; not an external production MCPGate security audit.",
        "tests": results,
    }
    out_path = ROOT / "adversarial" / "V13_ADVERSARIAL_RESULTS.json"
    out_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"V13 ADVERSARIAL SUITE: {passed}/{len(results)} PASS")
    if passed != len(results):
        for r in results:
            if not r["passed"]:
                print("  FAIL:", r)
        sys.exit(1)
    return summary


if __name__ == "__main__":
    run_suite()
