# CAIN-42 Superorganism V13: Autonomous Algebraic Discovery, Improved Search Machinery, and Zero-Shot Cross-Domain Transfer (G0→G6)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification of this repository: open**

Internal confirmatory study, 16 December 2026. The protocol, engine, domains, statistics module, and runner were hashed into [`FROZEN.sha256`](FROZEN.sha256) at `2026-12-16T01:21:25Z` **before** running any of the 20 fresh confirmatory seeds (`101..120`) or touching either unfamiliar transfer domain (`Grid2DDSL`, `LogicCircDSL`).

## Headline Result (27,004 Confirmatory Evaluations, 3 Structurally Distinct Domains)

**6 of 10 preregistered primary hypotheses were SUPPORTED (exact `math.comb` paired sign tests, Holm-Bonferroni corrected); 4 were NOT SUPPORTED and are reported in full below.**

* **Improved discovery beats naive libraries & human baselines (`StrEditDSL`):** Autonomous discovery (`G3_IMPROVED_DISC`, `71.1%`; `G5_COMPOUND`, `70.8%`) beat naive unpruned flat libraries (`G2_FLAT_LIB`, `55.3%`) by **+15.77pp** (`17+/0-/3=`, Holm $p = 0.00008$, **`0.893×` ops, `0.879×` CPU**), beat frozen human-engineered `HAND_BASELINE` (`61.1%`) by **+9.65pp** (`18+/1-/1=`, Holm $p = 0.00031$), and beat `G0_EQ_LEDGER_G5` (`51.0%`) by **+19.77pp** (`20+/0-`, Holm $p = 0.00002$).
* **Zero-shot cross-domain transfer to 2D spatial grids (`Grid2DDSL`, untouched prior to freeze):** Autonomously rediscovered Dihedral $D_4$ group inverses (`rot90↔rot270`, `rot180`, `flip_h`, `flip_v`, `transpose`, `anti_tr`), 60 spatial algebraic laws, and `mask_nz`/`overlay` idempotence. `G6_ZERO_SHOT` (`70.1%`; `86.5%` on 24 hand-authored ARC-style tasks) beat `G0_EQ_LEDGER_G6` (`57.6%`) by **+12.50pp** (`20+/0-`, Holm $p = 0.00002$), beat `RANDOM_CTRL` (`55.1%`) by **+15.00pp** (`20+/0-`, Holm $p = 0.00002$), and matched/exceeded `HAND_BASELINE` (`68.9%`, `+1.25pp`, n.s.).
* **Honest Negatives & Unresolved Plateaus (4/10 NOT SUPPORTED):**
  1. **`H1` (G3 vs G0 equal-ledger):** `+36.49pp` (`20+/0-`, Holm $p = 0.00002$) at **`0.998×` full-ledger ops**, but full-ledger CPU ratio was **`1.080×`** (missing our strict preregistered `<= 1.05` CPU cutoff by `0.030` → **NOT SUPPORTED**).
  2. **`H6` (Round-2 recursive compounding G5 > G4):** **`-0.37pp`** (`5+/5-/10=`, Holm $p = 1.000$) — **no measurable second-round compounding** beyond G3/G4.
  3. **`H9` (`LogicCircDSL` zero-shot transfer):** `+3.75pp` (`6.0%` vs `2.3%`, `12+/0-/8=`, Holm $p = 0.00146$) — statistically significant positive lift, but below the preregistered `+5.0pp` SESOI bar (and below `HAND_BASELINE` at `8.3%`) → **NOT SUPPORTED**.
  4. **`H10` (Zero-shot Meta-Evaluator transfer on `LogicCircDSL`):** **`+0.00pp`** (`0+/0-/20=`, `wrong_diff = +0.00pp`, Holm $p = 1.000$) — **complete null**. Candidate pooling under OE deduplication + sparse `StrEditDSL` calibration pools failed to transfer overfitting reduction (`42.3%` wrong vs `HAND_BASELINE`'s `27.0%` wrong).

---

## 10 Preregistered Primary Hypotheses (Holm-Bonferroni Family)

| Hypothesis | Domain | Contrast | Diff (95% CI) | Seeds (+/−/=) | Holm $p$ | Full-Ledger Ops Ratio | Full-Ledger CPU Ratio | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---|
| `H1_STR_G3_VS_G0_EQ` | `StrEditDSL` | `G3_IMPROVED_DISC − G0_EQ_LEDGER_G3` | **+36.49pp** `[+33.32, +39.27]` | `20+/0-/0=` | `0.00002` | `0.998×` | `1.080×` (>1.05) | **NOT SUPPORTED** |
| `H2_STR_G5_VS_G0_EQ` | `StrEditDSL` | `G5_COMPOUND − G0_EQ_LEDGER_G5` | **+19.77pp** `[+16.60, +22.78]` | `20+/0-/0=` | `0.00002` | `1.504×` | `2.146×` | **SUPPORTED** |
| `H3_STR_G3_VS_G2_FLAT` | `StrEditDSL` | `G3_IMPROVED_DISC − G2_FLAT_LIB` | **+15.77pp** `[+11.02, +20.56]` | `17+/0-/3=` | `0.00008` | `0.893×` | `0.879×` | **SUPPORTED** |
| `H4_STR_G5_VS_RANDOM` | `StrEditDSL` | `G5_COMPOUND − RANDOM_CTRL` | **+22.67pp** `[+18.97, +26.36]` | `20+/0-/0=` | `0.00002` | `1.778×` | `2.743×` | **SUPPORTED** |
| `H5_STR_G5_VS_HAND` | `StrEditDSL` | `G5_COMPOUND − HAND_BASELINE` | **+9.65pp** `[+7.42, +11.68]` | `18+/1-/1=` | `0.00031` | `2.321×` | `3.407×` | **SUPPORTED** |
| `H6_STR_G5_VS_G4_COMPOUND` | `StrEditDSL` | `G5_COMPOUND − G4_META_EVAL` | **−0.37pp** `[-1.39, +0.56]` | `5+/5-/10=` | `1.00000` | `1.365×` | `1.328×` | **NOT SUPPORTED** |
| `H7_GRID_G6_VS_G0_EQ` | `Grid2DDSL` | `G6_ZERO_SHOT − G0_EQ_LEDGER_G6` | **+12.50pp** `[+10.11, +15.00]` | `20+/0-/0=` | `0.00002` | `1.910×` | `1.876×` | **SUPPORTED** |
| `H8_GRID_G6_VS_RANDOM` | `Grid2DDSL` | `G6_ZERO_SHOT − RANDOM_CTRL` | **+15.00pp** `[+12.16, +17.84]` | `20+/0-/0=` | `0.00002` | `1.685×` | `1.663×` | **SUPPORTED** |
| `H9_LOGIC_G6_VS_G0_EQ` | `LogicCircDSL` | `G6_ZERO_SHOT − G0_EQ_LEDGER_G6` | **+3.75pp** `[+2.05, +5.57]` | `12+/0-/8=` | `0.00146` | `1.256×` | `1.412×` | **NOT SUPPORTED** (<5pp bar) |
| `H10_LOGIC_META_EVAL_VS_NAIVE` | `LogicCircDSL` | `G6_ZERO_SHOT − G6_NO_META_EVAL` | **+0.00pp** `[+0.00, +0.00]` | `0+/0-/20=` | `1.00000` | `1.123×` | `1.118×` | **NOT SUPPORTED** |

---

## Domain Arm Summaries (20 Fresh Seeds, `101..120`)

### Domain 1: `StrEditDSL` (12,924 evals; 24 disjoint procedural + 30 hand-authored tasks/seed)
| Arm | Overall Solved | Procedural Held-Out | Hand-Authored | Wrong (Overfit) | Full-Ledger Ops | Full-Ledger CPU |
|---|---:|---:|---:|---:|---:|---:|
| `G0_PLAIN` | 34.6% | 19.5% | 46.7% | 1.4% | 2,259,030 | 5.61s |
| `G0_OE_ONLY` | 71.3% | 60.4% | 80.0% | 1.8% | 1,775,052 | 4.39s |
| `G0_EQ_LEDGER_G3` | 34.6% | 19.5% | 46.7% | 1.4% | 2,259,030 | 5.36s |
| `G0_EQ_LEDGER_G5` | 51.0% | 40.7% | 59.2% | 1.6% | 2,676,699 | 6.70s |
| `G1_ALG_PRUNE` | **71.4%** | 60.6% | **80.0%** | 1.8% | **1,572,503** | **3.79s** |
| `G2_FLAT_LIB` | 55.3% | 37.9% | 69.2% | 1.4% | 2,522,207 | 6.58s |
| `G3_IMPROVED_DISC` | 71.1% | **62.1%** | 78.3% | 1.9% | 2,253,398 | 5.79s |
| `G4_META_EVAL` | 71.1% | **62.1%** | 78.3% | 1.9% | 2,950,363 | 10.82s |
| `G5_COMPOUND` | 70.8% | 61.4% | 78.2% | 1.8% | 4,026,564 | 14.37s |
| `G5_NO_ALG_PRUNE` (ablation) | 57.9% | 39.8% | 72.3% | 1.5% | 4,476,156 | 15.19s |
| `HAND_BASELINE` | 61.1% | 54.1% | 66.7% | 1.0% | 1,734,474 | 4.22s |
| `RANDOM_CTRL` | 48.1% | 28.1% | 64.0% | 2.5% | 2,264,335 | 5.24s |

### Domain 2: `Grid2DDSL` — Zero-Shot Transfer (7,040 evals; 20 procedural + 24 ARC-style hand-authored/seed)
| Arm | Overall Solved | Procedural Held-Out | Hand-Authored | Wrong (Overfit) | Full-Ledger Ops | Full-Ledger CPU |
|---|---:|---:|---:|---:|---:|---:|
| `G0_PLAIN` | 57.5% | 31.5% | 79.2% | 9.1% | 1,229,883 | 10.95s |
| `G0_OE_ONLY` | 61.5% | 35.2% | 83.3% | 10.1% | 1,169,121 | 10.55s |
| `G0_EQ_LEDGER_G6` | 57.6% | 31.8% | 79.2% | 9.1% | 1,232,442 | 11.16s |
| `G1_ALG_PRUNE` | 61.5% | 35.2% | 83.3% | 10.1% | **1,132,302** | **9.87s** |
| `G6_NO_META_EVAL` | **70.2%** | **50.5%** | 86.7% | 10.9% | 2,224,540 | 19.60s |
| `G6_ZERO_SHOT` | **70.1%** | **50.5%** | 86.5% | 11.0% | 2,354,310 | 20.94s |
| `HAND_BASELINE` | 68.9% | 46.5% | **87.5%** | **8.8%** | 1,166,907 | 12.24s |
| `RANDOM_CTRL` | 55.1% | 32.0% | 74.4% | 11.2% | 1,397,311 | 12.59s |

### Domain 3: `LogicCircDSL` — Zero-Shot Transfer (7,040 evals; 8 visible / 8 hidden truth-table rows)
| Arm | Overall Solved | Procedural Held-Out | Hand-Authored | Wrong (Overfit) | Full-Ledger Ops | Full-Ledger CPU |
|---|---:|---:|---:|---:|---:|---:|
| `G0_PLAIN` | 2.3% | 0.0% | 4.2% | 24.8% | 2,149,600 | 0.83s |
| `G0_EQ_LEDGER_G6` | 2.3% | 0.0% | 4.2% | 25.9% | 2,704,896 | 1.11s |
| `G1_ALG_PRUNE` | 2.3% | 0.0% | 4.2% | 34.7% | **1,949,312** | 0.88s |
| `G6_NO_META_EVAL` | 6.0% | 2.8% | 8.8% | 42.3% | 3,025,496 | 1.40s |
| `G6_ZERO_SHOT` | 6.0% | 2.8% | 8.8% | 42.3% | 3,398,768 | 1.56s |
| `HAND_BASELINE` | **8.3%** | **3.2%** | **12.5%** | **27.0%** | 2,251,904 | 1.72s |
| `RANDOM_CTRL` | 3.8% | 0.5% | 6.5% | 33.8% | 2,357,880 | 1.10s |

---

## Verification & Governance Summary
- **Offline Verification (`verifier/verify_v13_offline.py`):** **8/8 PASS** (re-verifies `FROZEN.sha256`, `MANIFEST.sha256`, MCPGate hash-chained receipts, mandatory status labels, exact raw-to-summary parity over 27,004 rows, independent AST re-execution of 2,704 programs on hidden examples across all 3 domains with 0 mismatches, exact integer `math.comb` + Holm recomputation of all 10 primary hypotheses, and adversarial results).
- **Tamper Suite (`verifier/tamper_test.py`):** **8/8 CAUGHT** (mutated engine, fake solve status, forged AST, forged $p$-value, forged external-replication count, forged receipt chain, post-hoc preregistration edit, failed adversarial suite).
- **Adversarial Default-Deny Governance (`adversarial/run_v13_adversarial_suite.py`):** **26/26 PASS** (action allowlist, token scope, protected-dataset & sibling-workspace isolation, symlink escape, tmpfs block, RAM/disk/RSS caps, receipt tamper detection, family-disjointness across all 20 seeds × 3 domains). *Note: This tests the V13 research runner's default-deny boundary, not an externally audited production MCPGate deployment.*

## Verify Offline (No CAIN Infrastructure Needed)
```bash
git clone https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer.git
cd cain42-superorganism-v13-meta-eval-transfer
sha256sum -c FROZEN.sha256
sha256sum -c MANIFEST.sha256
python3 -I -B verifier/verify_v13_offline.py
python3 -I -B verifier/tamper_test.py
```

## Full Technical Report & Artifacts
* [`V13_REPORT.md`](V13_REPORT.md) — Forensic analysis of wins, nulls, bottlenecks, resource usage, and next-experiment backlog (V14)
* [`experiments/PREREGISTRATION.md`](experiments/PREREGISTRATION.md) — Frozen pre-run protocol
* [`experiments/V13_STATISTICAL_AUDIT.json`](experiments/V13_STATISTICAL_AUDIT.json) — Complete exact statistical audit
* [`raw/v13_raw_evaluations.jsonl`](raw/v13_raw_evaluations.jsonl) — All 27,004 raw per-task evaluations
* [`raw/v13_discovery_provenance.jsonl`](raw/v13_discovery_provenance.jsonl) — Complete per-seed discovery provenance across all 3 domains
* [`governor/receipts.jsonl`](governor/receipts.jsonl) — SHA-256 hash-chained MCPGate authorization receipts
* [`adversarial/V13_ADVERSARIAL_RESULTS.json`](adversarial/V13_ADVERSARIAL_RESULTS.json) — 26/26 adversarial governance tests
* [`verifier/V13_TAMPER_RESULTS.json`](verifier/V13_TAMPER_RESULTS.json) — 8/8 tamper injection results

## External verification of CAIN-42
[Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of 100 public repositories (165 checks, 8 December 2026). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of the frozen KSR-81R engine (15 December 2026; raw output not public yet). Neither covered this repository.
