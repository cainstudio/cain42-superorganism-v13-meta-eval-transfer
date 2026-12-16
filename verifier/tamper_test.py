#!/usr/bin/env python3
"""CAIN-42 Superorganism V13 — 8-Vector Tamper Detection Test Suite.

Copies the package into an isolated temporary directory inside `tmp_disk/`,
injects 8 distinct tampering mutations one at a time, and verifies that
`verify_v13_offline.py` FAILS CLOSED on EVERY single mutation (and PASSES on clean).
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_verifier(target_dir: Path) -> tuple[int, str]:
    r = subprocess.run(
        [sys.executable, "-I", "-B", str(target_dir / "verifier" / "verify_v13_offline.py"), str(target_dir)],
        capture_output=True,
        text=True,
    )
    return r.returncode, r.stdout + r.stderr


def make_copy(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(
        src, dst,
        ignore=shutil.ignore_patterns("__pycache__", "tmp_disk", ".git", "publish"),
    )


def main() -> None:
    base_tmp = ROOT / "tmp_disk" / "tamper_tests"
    if base_tmp.exists():
        shutil.rmtree(base_tmp)
    base_tmp.mkdir(parents=True, exist_ok=True)

    results = []

    # Baseline clean check
    clean_dir = base_tmp / "clean"
    make_copy(ROOT, clean_dir)
    rc, out = run_verifier(clean_dir)
    if rc != 0:
        print("CLEAN VERIFICATION FAILED:\n", out)
        sys.exit(1)

    def test_tamper(tid: str, mutate_fn):
        tdir = base_tmp / tid
        make_copy(ROOT, tdir)
        mutate_fn(tdir)
        rc_t, out_t = run_verifier(tdir)
        caught = (rc_t != 0)
        fail_lines = [l for l in out_t.splitlines() if "[FAIL]" in l]
        results.append({"id": tid, "caught": caught, "fail_signals": fail_lines[:3]})
        shutil.rmtree(tdir, ignore_errors=True)

    # 1. Tamper frozen engine code
    def t1(d: Path):
        p = d / "engine" / "v13_rsi_engine.py"
        p.write_text(p.read_text(encoding="utf-8") + "\n# tampered\n", encoding="utf-8")
    test_tamper("TAMPER-01_frozen_engine_modified", t1)

    # 2. Tamper raw JSONL status (fake solve)
    def t2(d: Path):
        p = d / "raw" / "v13_raw_evaluations.jsonl"
        lines = p.read_text(encoding="utf-8").splitlines()
        for i, ln in enumerate(lines):
            r = json.loads(ln)
            if r["seed"] == 101 and r["status"] == 0:
                r["status"] = 1
                lines[i] = json.dumps(r, separators=(",", ":"))
                break
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    test_tamper("TAMPER-02_fake_raw_solve_status", t2)

    # 3. Tamper expanded AST on a solved program (caught by independent AST re-eval!)
    def t3(d: Path):
        p = d / "raw" / "v13_raw_evaluations.jsonl"
        lines = p.read_text(encoding="utf-8").splitlines()
        for i, ln in enumerate(lines):
            r = json.loads(ln)
            if r["seed"] == 101 and r["domain"] == "StrEditDSL" and r["status"] == 1:
                r["expanded_ast"] = "(rev x)"
                lines[i] = json.dumps(r, separators=(",", ":"))
                break
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    test_tamper("TAMPER-03_forged_program_ast", t3)

    # 4. Tamper statistical audit p-value
    def t4(d: Path):
        p = d / "experiments" / "V13_STATISTICAL_AUDIT.json"
        obj = json.loads(p.read_text(encoding="utf-8"))
        obj["primary_hypotheses"][0]["p_holm"] = 0.0000001
        p.write_text(json.dumps(obj, indent=2), encoding="utf-8")
    test_tamper("TAMPER-04_forged_p_holm", t4)

    # 5. Tamper mandatory scientific status (fake AGI / external replications)
    def t5(d: Path):
        p = d / "experiments" / "V13_STATISTICAL_AUDIT.json"
        obj = json.loads(p.read_text(encoding="utf-8"))
        obj["scientific_status"]["independent_external_replications"] = 2
        p.write_text(json.dumps(obj, indent=2), encoding="utf-8")
    test_tamper("TAMPER-05_forged_external_replications", t5)

    # 6. Tamper MCPGate hash-chained receipt ledger
    def t6(d: Path):
        p = d / "governor" / "receipts.jsonl"
        lines = p.read_text(encoding="utf-8").splitlines()
        r = json.loads(lines[0])
        r["actor"] = "FORGED_ACTOR"
        lines[0] = json.dumps(r, sort_keys=True)
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    test_tamper("TAMPER-06_forged_mcpgate_receipt", t6)

    # 7. Tamper PREREGISTRATION.md post-freeze
    def t7(d: Path):
        p = d / "experiments" / "PREREGISTRATION.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nPost-hoc edit!\n", encoding="utf-8")
    test_tamper("TAMPER-07_posthoc_preregistration_edit", t7)

    # 8. Tamper adversarial results
    def t8(d: Path):
        p = d / "adversarial" / "V13_ADVERSARIAL_RESULTS.json"
        obj = json.loads(p.read_text(encoding="utf-8"))
        obj["all_passed"] = False
        p.write_text(json.dumps(obj, indent=2), encoding="utf-8")
    test_tamper("TAMPER-08_failed_adversarial_suite", t8)

    shutil.rmtree(base_tmp, ignore_errors=True)

    caught_n = sum(1 for r in results if r["caught"])
    report = {
        "total_tamper_vectors": len(results),
        "caught": caught_n,
        "all_caught": caught_n == len(results),
        "vectors": results,
    }
    if "--write" in sys.argv:
        (ROOT / "verifier" / "V13_TAMPER_RESULTS.json").write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    print(f"V13 TAMPER SUITE: {caught_n}/{len(results)} CAUGHT")
    for r in results:
        print(f"  [{'PASS' if r['caught'] else 'FAIL'}] {r['id']} -> {r['fail_signals']}")
    sys.exit(0 if caught_n == len(results) else 1)


if __name__ == "__main__":
    main()
