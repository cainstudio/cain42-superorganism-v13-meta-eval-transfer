#!/usr/bin/env bash
set -euo pipefail
echo "=== CAIN-42 Superorganism V13 Clean-Room Verification & Reproduction ==="
sha256sum -c FROZEN.sha256
sha256sum -c MANIFEST.sha256
python3 -I -B verifier/verify_v13_offline.py
python3 -I -B verifier/tamper_test.py
echo ""
echo "To re-execute the full 20-seed confirmatory run (~6 minutes), run:"
echo "  PYTHONHASHSEED=0 python3 -B experiments/run_v13_confirmatory.py"
echo "  python3 -B experiments/analyze_v13.py"
echo "  python3 -B adversarial/run_v13_adversarial_suite.py"
