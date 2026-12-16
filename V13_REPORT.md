# CAIN-42 Superorganism V13 — Full Scientific & Forensic Report

**Mandatory Scientific Status:**  
`AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external replications: 0`

## 1. Executive Summary
Superorganism V13 (`MERT-V13`: Meta-Evaluation & Representation Transfer) was designed to attack four verified bottlenecks from CAIN-42's historical record (V6–V11, DISCOP-1/2, ASCENT-1):
1. **Wall-clock overhead of per-node heuristic guidance (V10 failure)** → replaced by **O(1) autonomously discovered algebraic pruning** and **zero-overhead learned operator priority ordering**.
2. **Macro library branching-factor bloat (DISCOP-1 `LIBLEARN` failure)** → contrasted naive flat libraries (`G2_FLAT_LIB`) against **anti-unification + exact bidirectional inverses + strict CPU/ops Pareto micro-gating** (`G3_IMPROVED_DISC`, `G5_COMPOUND`).
3. **Fixed naive evaluator overfitting (V11 16/217 false positives)** → tested autonomous evolution of an 8-feature domain-agnostic **Meta-Evaluator** (`G4_META_EVAL`) and zero-shot transfer of its frozen weights `w*` (`G6_ZERO_SHOT`).
4. **Absence of cross-domain transfer to structurally unfamiliar domains** → introduced three completely disjoint, newly constructed domains sharing zero types or primitives: `StrEditDSL` (1D Unicode strings), `Grid2DDSL` (2D spatial/topological color grids), and `LogicCircDSL` (4-variable Boolean circuits with partial 8/16 truth-table supervision).

All code, domains, runner, analyzer, and 10 preregistered hypotheses were frozen into `FROZEN.sha256` at `2026-12-16T01:21:25Z` prior to executing confirmatory seeds `101..120` (`27,004` evaluations, `385.4s` wall, `177.4s` CPU, `360.46 MB` peak RSS, `$0.00` external API cost).

## 2. What Was Established (Measured Facts)
1. **Autonomous Algebraic Discovery Is Fast, Domain-Agnostic, and Causally High-Leverage (`G1_ALG_PRUNE`):**
   - On `StrEditDSL`: autonomously discovered **137 unary algebraic pruning rules** + exact involutions `{"rev": "rev", "swapcase": "swapcase"}` in `2,944` ops (`~3ms`). Beat `G0_PLAIN` by **+36.77pp** (`71.4%` vs `34.6%`, `20+/0-`, $p < 10^{-5}$) while using **30.4% FEWER full-ledger ops (`0.696×`) and 32.5% LESS full-ledger CPU (`0.675×`)**.
   - Removing autonomous algebraic pruning from `G5` (`G5_NO_ALG_PRUNE` ablation) caused a **−12.81pp drop** (`70.8% → 57.9%`, `20+/0-`, $p < 10^{-5}$) while *increasing* full-ledger ops (`4.48M` vs `4.03M`).
   - On unfamiliar `Grid2DDSL`: autonomously rediscovered the entire **Dihedral $D_4$ inverse group** (`rot90↔rot270`, `rot180`, `flip_h`, `flip_v`, `transpose`, `anti_tr`), **60 spatial pruning laws**, and `mask_nz`/`overlay` idempotence — lifting `G1_ALG_PRUNE` over `G0_PLAIN` by `+3.98pp` (`20+/0-`) at **`0.921×` ops and `0.902×` CPU**.
   - On unfamiliar `LogicCircDSL`: autonomously rediscovered `NOT` involution, `AND/NAND/NOR/OR/XOR` commutativity, `AND/OR` idempotence, and `IMP/XOR` self-annihilation (`0.907×` ops vs `G0_PLAIN`).
2. **Improved Discovery Machinery (`G3`) Beats Naive Libraries (`G2`), Random Controls, and Frozen Human Baselines:**
   - **H3 SUPPORTED:** `G3_IMPROVED_DISC` (`71.1%`) crushed naive unpruned `G2_FLAT_LIB` (`55.3%`) by **+15.77pp** (`17+/0-/3=`, Holm $p = 0.00008$) at **`0.893×` full-ledger ops and `0.879×` full-ledger CPU**, confirming that unpruned macro dumping causes branching bloat while Pareto-gated anti-unification + inverse meet-in-the-middle + zero-overhead operator priority avoids it.
   - **H5 SUPPORTED:** `G5_COMPOUND` (`70.8%`) beat frozen human-engineered `HAND_BASELINE` (`61.1%`) by **+9.65pp** (`18+/1-/1=`, Holm $p = 0.00031$); `G3_IMPROVED_DISC` (`71.1%`) beat `HAND_BASELINE` on **20/20 seeds** (`+10.02pp`).
   - **H2 & H4 SUPPORTED:** `G5_COMPOUND` beat `G0_EQ_LEDGER_G5` (`+19.77pp`, `20+/0-`, Holm $p = 0.00002$) and `RANDOM_CTRL` (`+22.67pp`, `20+/0-`, Holm $p = 0.00002$).
3. **Strong Zero-Shot Transfer to Unfamiliar 2D Spatial Grids (`Grid2DDSL`):**
   - **H7 & H8 SUPPORTED:** Frozen `G6_ZERO_SHOT` (`70.1%` overall; `50.5%` on disjoint procedural families; `86.5%` on 24 hand-authored ARC-style tasks) beat `G0_EQ_LEDGER_G6` by **+12.50pp** (`20+/0-`, Holm $p = 0.00002$) and `RANDOM_CTRL` by **+15.00pp** (`20+/0-`, Holm $p = 0.00002$), and achieved parity with / slight numerical edge over frozen human-engineered `HAND_BASELINE` (`68.9%`, `+1.25pp`, n.s.) without any domain-specific tuning.

## 3. Forensic Analysis of Failed & Null Hypotheses (4/10 NOT SUPPORTED)
1. **`H1_STR_G3_VS_G0_EQ` (NOT SUPPORTED — Strict CPU Rule):**
   - `G3_IMPROVED_DISC` beat `G0_EQ_LEDGER_G3` by **+36.49pp** (`20+/0-`, Holm $p = 0.00002$) at **`0.998×` full-ledger ops**, proving genuine full-ledger op parity. However, full-ledger CPU ratio was **`1.080×`** (`5.79s` vs `5.36s`), breaching the preregistered `<= 1.05` CPU cap by `0.030` (Python dict/macro dispatch overhead during discovery). Per fail-closed rules, H1 is **NOT SUPPORTED**.
2. **`H6_STR_G5_VS_G4_COMPOUND` (NOT SUPPORTED — Honest Round-2 Compounding Plateau):**
   - `G5_COMPOUND` vs `G4_META_EVAL` yielded **`−0.37pp`** (`[-1.39, +0.56]`, `5+/5-/10=`, Holm $p = 1.000$) at `1.365×` ops.
   - **Root cause:** The strict Pareto gate rightly rejected 2nd-order Markov transitions (`g5_markov_keys = 0` across seeds), and Round-2 incremental mining added only 1–2 macros that rarely unlocked unsolved cost-5+ targets while adding overhead. This matches prior CAIN-42 findings (DISCOP-1/2, V7/V8, ASCENT-1): **simple Round-2 library/grammar iteration does not yet produce reliable second-order generational compounding.**
3. **`H9_LOGIC_G6_VS_G0_EQ` (NOT SUPPORTED — Below +5pp SESOI Bar):**
   - `G6_ZERO_SHOT` (`6.0%`) beat `G0_EQ_LEDGER_G6` (`2.3%`) on `12/20` seeds with `0` losses (`+3.75pp`, Holm $p = 0.00146$), but fell short of our `+5.0pp` preregistered threshold and trailed `HAND_BASELINE` (`8.3%`).
   - **Root cause:** In `LogicCircDSL`, 6 binary gates × 6 terminals × 8 rows exhausts the `3,000`-op budget at cost 2 before reaching depth 3–4 circuits (`MUX`, `MAJ`, `EQ2`), whereas `HAND_BASELINE`'s `hand_xnor` and `hand_and_not` macros immediately bridge depth 3.
4. **`H10_LOGIC_META_EVAL_VS_NAIVE` (NOT SUPPORTED — Complete Null on Evaluator Transfer):**
   - `G6_ZERO_SHOT` vs `G6_NO_META_EVAL` was **exactly `+0.00pp`** (`0+/0-/20=`, `wrong_diff = +0.00pp`, Holm $p = 1.000$), both suffering **`42.3%` overfitting false positives**, while `HAND_BASELINE` (`hand_mdl`) cut overfitting down to **`27.0%` (−15.3pp)**.
   - **Root cause (critical forensic discovery):**
     - First, in `_synthesize_core`, observational equivalence (`use_oe=True`) collapsed distinct programs sharing the same 8-row visible truth-table signature into a single representative, starving the candidate pool of competing hypotheses at the target vector `train_ys`.
     - Second, `evolve_meta_evaluator` trained on `StrEditDSL` 1-example sub-views had only 5–8 informative pools per seed and on several seeds (e.g., seed 101) converged to all-zero weights `[0.0]*8`, reducing the transferred Meta-Evaluator to first-fit!

## 4. Resource Consumption & Governance Audit
- **Hardware Telemetry:** `385.4s` wall-clock (`177.4s` CPU), `360.46 MB` peak RSS (cap `512 MB`), `23.4 GB` free disk (floor `12.0 GB`), `~10 MB` workspace (cap `2.0 GB`), `TMPDIR` strictly inside disk-backed `tmp_disk/`.
- **Governance:** All execution phases logged to SHA-256 hash-chained `governor/receipts.jsonl`. Zero protected datasets (DISCOP Phase-III, LIB-2) or sibling workspaces (`superorganism-v12-*`) accessed. `26/26` adversarial tests PASS; `8/8` offline verifier checks PASS; `8/8` tamper vectors CAUGHT.

## 5. Unresolved Limitations & Prioritized Next-Experiment Backlog (V14)
1. **Highest-Value Next Experiment (`V14-TargetPool-BitVec-MetaEval`):**
   - **Fix H10's exact diagnosed bug:** Keep OE deduplication for intermediate search levels, but **never OE-collapse target hits (`vec == train_ys`)** — collect a true diverse candidate pool of distinct target-consistent programs, and evolve the Meta-Evaluator using **leave-k-out multi-domain synthetic ambiguity** (so `w*` never collapses to `[0]*8`).
   - **Fix H9's Boolean throughput wall:** Add domain-agnostic **bit-packed / vectorized batch evaluation** (16-bit integer masks for Boolean rows -> 8×–16× faster per op!) and **bidirectional sub-goal decomposition** (e.g., Shannon cofactoring / output-splitting) to unlock depth 4–6 circuits.
   - **Attack H6's Round-2 compounding wall:** Instead of re-running the same macro miner in Round-2, have Round-2 **autonomously modify search-allocation & candidate-pruning policies** (e.g., pruning dead binary pairs and allocating budget adaptively by learned operator productivity) and test strictly against frozen G3/G4 at `<= 1.00×` full-ledger CPU AND ops!
2. **External Replication Gap:** All V13 results are internal (`Independent external replications: 0`). Independent clean-room reproduction requires no CAIN infrastructure (`python3 -I -B verifier/verify_v13_offline.py` and `./rerun.sh`).
