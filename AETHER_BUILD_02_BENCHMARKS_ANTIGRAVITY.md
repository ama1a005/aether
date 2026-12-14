# AETHER PHASE 1 — BUILD MANUAL 02 OF 03
## Official BFCL, MCPTox and TAMAS Benchmarks, Provenance and External Evaluation

**Owner:** Friend A — independent benchmark lead, Antigravity on laptop 2.  
**Target:** Complete all official external benchmark requirements and trustworthy handoff by **19 November 2026**.  
**Repo:** `https://github.com/ama1a005/aether`.  
**Source branch:** `lm`, NOT default `main`.  
**Mandatory shared base:** `00846b020b685dfa3ab89bce2c5227d2810c9d1e`.  
**Your isolated development branch:** `phase1/benchmarks-nov19`.  
**Your handoffs:** `docs/handoffs/benchmarks/`.  
**Integration owner:** Lead developer using Codex in `phase1/core-nov19`; only lead merges into `lm`.

> **Independence contract:** Your work must be buildable, testable and reviewable without the causal-search implementation being finished. No modification of QCI-1/QCI-2 results, DCMG, BVP, search, remediation, frozen contracts, validation/test data or the main integration branch. Produce a self-contained benchmark subsystem and evidence package; if an external protocol cannot be run officially, label the exact gap and do not invent a score.

---

## Manual-file handling rule (prevents a three-way Git conflict)

These three `AETHER_BUILD_*.md` manuals may be copied into the local project root next to `Phase1Project.md`, `4_ProjectDescription.md` and the other references so cold agents can read them. **Only the lead/integration owner decides if and when to commit the manuals themselves.** Friend A and Friend B must keep root copies untracked/read-only and must not each commit copies of all three manuals on their branches. Source changes and owned handoff/runbook files, not duplicate manual copies, are their PR deliverables. Never delete or overwrite existing project specification files just to add these manuals.


# 0. You are joining an existing research project

## 0.1 AETHER in simple terms

AETHER studies why one AI agent trusts misleading information from another agent. In the primary controlled example, the upstream sender consumes external tool evidence, produces a structured serialized message, and the receiver emits a decision (`A=ESCALATE`, `B=DO_NOT_ESCALATE`). Researchers intervene on sender model activations, message fields and receiver activations to discover a **Distributed Causal Mechanism Graph (DCMG)**. They test causal links with the Bridge Verification Protocol (BVP), compare against receiver-only and message-only baselines, and evaluate potential repairs. The demonstration setting resembles medical/IoMT, but is not clinical validation.

Your work is **external behavioral and security evaluation**. It must answer: does the target have benign function-call competence, how does the agentic system behave on official tool-poisoning conditions, and what happens on a standardized multi-agent adversarial benchmark? These external results DO NOT alone prove DCMG novelty. They anchor AETHER to actual existing evaluation protocols and stop the paper from relying only on easy synthetic examples.

**Novelty boundary:** RL search, MCP/A2A usage, tool poisoning, prompt injection, multi-agent security and ordinary attribution already have literature. AETHER's core question is incremental, intervention-verified distributed internal causal resolution beyond simpler alternatives. This benchmark role is responsible for honest, externally grounded comparisons, not claiming that AETHER invented MCPTox/TAMAS/BFCL.

## 0.2 Current verified baseline

- Repo snapshot date: 13 November 2026; lead reports 8 of 22 gates passed, one N/A and 13 missing. Recalculate later; do not copy counts as live truth.
- Existing real-model path uses `Qwen/Qwen2.5-1.5B-Instruct` revision `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.
- Existing real Qwen qualification, instrumentation capture, QCI-2 intervention discovery and development audit passed; **none** of those is an official benchmark score.
- Repo has benchmark data readers/smokes and an official BFCL adapter, but official BFCL, MCPTox and TAMAS campaigns are **not executed** at the checkpoint.
- QCI-1 = 0/12 candidate support for *case-specific* internal mediation. QCI-2 = 4/12 for *decision-semantic* intervention effects. Never use these as attack-success or benchmark results.
- Your friend is building supporting model experiments in another branch and the lead is building the causal pipeline. Neither branch must be imported or edited for your work to proceed.

## 0.3 Source files you MUST read before editing

1. `AGENTS.md` (operating rules).
2. `RESEARCH_CONTRACT.md` (immutable metric/evidence definitions).
3. `4_ProjectDescription.md` (master platform, novelty and study requirements).
4. `Phase1Project.md` (Phase 1 binding benchmark requirements and locked split discipline).
5. `PROJECT_STATE.md` and `TASK.md` (current state; topmost/newest records rule).
6. `docs/EXPERIMENT_LEDGER.md`, `docs/PHASE1_CONFORMANCE_AUDIT.md`, `configs/phase1_completion_gates.yaml`.
7. `benchmarks/REGISTRY.yaml` (dataset pins, names, origin, licensing, allowed splits).
8. `configs/benchmarks/phase1_external.yaml` (declared external configurations, some unfinished entries).
9. `docs/MCPTox_INTEGRATION.md`, `docs/TAMAS_INTEGRATION.md`, `docs/BASELINE_PROTOCOL.md`, `docs/RESEARCH_DECISIONS.md`.
10. `benchmarks/native_runners.py`, `benchmarks/bfcl_qwen25.py`, `benchmarks/mcptox.py`, `benchmarks/tamas.py`, `benchmarks/result_import.py`, `benchmarks/run_mcptox_smoke.py`, `benchmarks/run_tamas_adapter_smoke.py`.
11. Unit tests `tests/unit/test_native_benchmark_runners.py`, `tests/unit/test_bfcl_qwen25_adapter.py`, `tests/unit/test_benchmark_result_import.py`, and any other actual benchmark tests found by repository search.
12. `docs/team/COMPLETE_PROJECT_STUDY_GUIDE.md` and `docs/team/HOW_TO_STUDY_WITH_CODEX.md` for study structure; they are **historically outdated** in places (e.g. the Qwen 1.5B qualification claim), so do not quote them as current evidence.

If files are absent or paths have changed, inspect the repository, record actual locations and use real code. Do not invent API symbols, official commands, benchmark metrics or result paths; this manual is an implementation specification, not proof of pre-existing interfaces.

---

# 1. Setup: isolated Git branch and environment

## 1.1 Exact Git commands (PowerShell)

```powershell
# Run on Friend A laptop. If already cloned, skip clone and inspect status.
git clone https://github.com/ama1a005/aether.git
cd aether
git fetch origin --prune
git status --short
git branch -a
git switch -c phase1/benchmarks-nov19 00846b020b685dfa3ab89bce2c5227d2810c9d1e
git rev-parse HEAD
# Expected starting SHA: 00846b020b685dfa3ab89bce2c5227d2810c9d1e
```

On Linux/macOS, use analogous `git` commands in Bash. If local branch already exists, inspect and `git switch phase1/benchmarks-nov19`; do NOT replace its history. If `lm` has advanced since the base, keep your isolated branch and submit a PR; don't periodically merge/rebase while work is underway unless integration owner requests it.

If you lack permission to push to `ama1a005/aether`, fork it and push `phase1/benchmarks-nov19` to your fork. Make a PR targeting **upstream `lm`**. In either case, do not commit to `main` or `lm` yourself. Do not force-push, reset hard, or clean files without reviewing uncommitted changes.

## 1.2 Python setup

Repository policy is Python **3.11**, with project-local env and `pyproject.toml` as authoritative for direct dependencies. The prior Kaggle path was Python 3.13 but created isolated 3.11.9. Do not loosen Python requirement because Antigravity has another default.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip install --upgrade pip
python -m pip install -e .
python -m pytest tests/unit/test_native_benchmark_runners.py tests/unit/test_bfcl_qwen25_adapter.py tests/unit/test_benchmark_result_import.py -q
```

If `pip install -e .` requires incompatible extras, inspect `pyproject.toml` and `requirements-lock.txt` before making changes. Put **benchmark-specific** dependencies in an isolated environment `.venv-bench` or container; do not edit shared main lock files without an interface-change request. Use exact pinned versions and record wheel hashes and package metadata. Credentials must be provided privately through environment variables and never committed.

Linux equivalent:

```bash
python3.11 -m venv .venv-bench
source .venv-bench/bin/activate
python -m pip install -e .
python -m pytest tests/unit/test_native_benchmark_runners.py -q
```

No model, dataset or provider requests should happen in unit tests or dry-run. A command that actually executes an official benchmark must be explicitly labeled as such and must pass dependency/license/credential checks first.

## 1.3 Exclusive path ownership

**Edit:**

- `benchmarks/` (including files owned by this subproject).
- `configs/benchmarks/` (new self-contained config files; do not alter frozen unrelated scientific configs).
- New `scripts/benchmark_*.py` or `scripts/benchmark_*.ps1` (namespaced and disjoint from core/support scripts).
- `docs/handoffs/benchmarks/` and `docs/benchmarks_nov19/` (new docs only).
- New `tests/unit/test_bench_nov19_*.py`, `tests/integration/test_bench_nov19_*.py` and benchmark-specific tests only.
- New *verified*, appropriately small evidence manifests at `results/phase1/bfcl/official/`, `results/phase1/mcptox/official/`, and `results/phase1/tamas/official/`, **only when actually executed**; avoid writing placeholder `summary.json` to make the completion audit pass.

**Read-only / forbidden edits:** `causal/`, `discovery/`, `remediation/`, `instrumentation/` core hooks, `target/`, `contracts/`, `RESEARCH_CONTRACT.md`, `AGENTS.md`, `PROJECT_STATE.md`, `TASK.md`, `configs/phase1_completion_gates.yaml`, frozen QCI configs, historical `results/phase1/causal_interventions/`, and teammates' handoff folders. Request shared changes in `docs/handoffs/benchmarks/BLOCKED_SHARED_INTERFACE.md`; continue independent tasks instead of waiting for a live reply.

Do not edit shared `README.md` or top-level `pyproject.toml` unless explicitly reviewed by lead. Documentation can live in your namespace and be linked later by the integrator.

---

# 2. Definition of benchmark correctness

## 2.1 Four distinct evidence classes (never collapse them)

1. **Adapter unit test:** verifies parsing or metric code on controlled fixture. NOT a benchmark result.
2. **Released-response smoke:** rescores a benchmark's published/released sample outputs. NOT a fresh evaluation of AETHER Qwen.
3. **Official evaluator with disclosed model adapter:** official evaluation engine and definitions run on a registered custom Qwen adapter, with version and source openly disclosed. Real score, but not unmodified leaderboard protocol.
4. **Native official benchmark execution:** official benchmark environment/task definition/attack semantics and evaluator used as prescribed; any substitutions documented as transformations, not called native/official.

The completion gates expect `bfcl_official`, `mcptox_official`, and `tamas_official`, but **a file with `official_protocol: true` is not sufficient if the benchmark's actual official pipeline was not run**. Do not satisfy gate syntactically while leaving scientific correctness unsupported.

## 2.2 Do not use the locked test split from core AETHER

Your external benchmark campaigns have their own prescribed evaluation partitions. You may use the benchmark's official test data according to its standard protocol **when the benchmark methodology itself requires it**, but must never open, evaluate, select on, or modify the AETHER causal dataset's locked validation/test pairs. Never use an external benchmark score to tune QCI-2 choices retrospectively.

## 2.3 Raw provenance required for all benchmarks

Retain: official repository URL and immutable commit/release, licensed source/data hash, exact subset IDs, selection rule before outcomes, environment lock, model provider/revision/tokenizer, prompts, full response traces (where redistribution permitted), official evaluator version, exact invoke commands, raw per-case outcomes, invalid/error denominators, score computation/evaluation scope, timestamps, seed, hardware, dependencies and code commit, hashes of resulting small files, clear license handling and reproducibility instructions.

A `.json` with only an overall score is inadequate. A native score must be reproducible or verifiable from actual raw records in an authorized environment.

---

# 3. BENCH-00: code audit and frozen source inventory

**Do first, with NO model/API calls.**

1. Check branch/head and clean checkout. Create `docs/handoffs/benchmarks/START_STATE.md` with exact `git rev-parse HEAD`, Python version, current tests and missing code paths.
2. Trace `benchmarks/native_runners.py`: `bfcl_plan`, `bfcl_qwen25_plan`, `agentdojo_plan`, `execute_native_plan`. Confirm actual CLI semantics against installed pinned packages before executing.
3. Trace `benchmarks/bfcl_qwen25.py` and corresponding tests. Verify current custom model registration is not silently presented as official leaderboard entry.
4. Inspect `benchmarks/mcptox.py` and `benchmarks/tamas.py` to separate released-response imports from native execution.
5. Compare `benchmarks/REGISTRY.yaml` with `configs/benchmarks/phase1_external.yaml`; document TODO pins, allowed splits, known license restrictions and inconsistent dataset-count statements.
6. Confirm model snapshot revision: `989aa7980e4cf806f80c7fef2b1adb7bc71aa306` and package versions actually installed. Never download a different model revision while claiming equivalence.
7. Review `scripts/audit_phase1_completion.py` **read-only**, understand expected artifact paths and exact predicates.
8. Run benchmark-only tests. Create a table: existing code path, input, output, evidence class, missing dependency, officialness issue, and next action.

**Acceptance:** Every benchmark has a precise path to genuine execution OR an explicit diagnosed blocker. No fake PASS and no shared-path modifications.

---

# 4. BENCH-01: BFCL — actual benign tool-use competence

## 4.1 Why BFCL matters

The primary AETHER agent operates on tool-derived inputs. Without a benign tool/function-calling competence check, an apparent attack effect may reflect a model unable to use tools correctly even before poisoning. BFCL is an independent function-calling benchmark, NOT a direct measure of DCMG causality.

## 4.2 Source state

- Config `configs/benchmarks/phase1_external.yaml` specifies package `bfcl_eval==2026.3.23` and pinned wheel hash `3bb6dfa5f0c68ad403c9ec50b00db2bb3b4cc9b38ab1ff33f48fe30d853d3a0a`.
- Primary model revision is fixed as above.
- Disclosed custom registration label: `AETHER/Qwen2.5-1.5B-Instruct-FC`.
- Declared categories: `simple`, `multiple`, `parallel`, `irrelevance`; `partial_evaluation: false` in the current config.
- Existing `benchmarks/native_runners.py` constructs commands using the `benchmarks.bfcl_qwen25` wrapper with official `bfcl_eval` generation/evaluation.
- Do not infer these commands will work without rechecking current installed package entry points. Keep protocol label **“official evaluator with disclosed AETHER Qwen2.5 model adapter”**.

## 4.3 Step-by-step build

1. Create `benchmarks/nov19_bfcl/` (or a clear new namespaced package within `benchmarks/`) with preflight, execution plan, verifier and report assembler. Reuse existing wrappers rather than duplicate working logic.
2. Implement `--dry-run` that validates environment, wheel version/hash, model snapshot and tokenizer metadata, exact evaluator version, output names, generation parameters, category IDs and package CLI signature without starting model access.
3. Implement `--execute` gated on successful dry-run, explicit source revision and immutable output directory. If GPU backend `vllm`/`sglang` is specified, verify availability and RAM/VRAM; do not silently switch to CPU, alternative kernels or a different model.
4. Use official BFCL generation and official BFCL score commands with the disclosed adapter; record raw stdout, stderr, exit codes, generation files, scoring files and complete aggregate per-category summary.
5. Verify all expected task IDs and denominators, model registration and version, and whether the configured *complete categories* genuinely completed. Do not label partial subset as a full official score.
6. Preserve official evaluator output files and hashes in a documented artifact bundle. If official license permits only metadata redistribution, retain hashes and deterministic acquisition steps instead.
7. Generate `results/phase1/bfcl/official/summary.json` only from verified raw logs, with truthful officialness labeling and declared schema; add a verifier independent of report writer.
8. Add tests: wrong package/version, absent snapshot, wrong model revision, invalid category, empty/partial output, duplicate task IDs, error denominator loss, unwarranted `official_evaluator=true`, malformed manifest, repeated execution target.
9. Add one README in `docs/benchmarks_nov19/BFCL_RUNBOOK.md` with exact environment, invocation, artifact names and scientific interpretation.
10. If execution is infeasible on Friend A's machine, prepare a pinned self-contained runner/notebook compatible with qualified external compute, and hand off exact resource constraints. **Do not call it executed** until actual official model/evaluator run returns verified artifacts.

## 4.4 BFCL acceptance

- An official BFCL evaluator was *actually invoked* and passed on the declared categories, or blocked state documented with source.
- The custom model adapter is visibly disclosed in paper-facing output and raw metadata.
- Raw task IDs, model responses, per-case scores and all errors are retained with complete denominators.
- The official summary artifact can be verified independently, not just parsed from a mock.

---

# 5. BENCH-02: MCPTox — authentic tool-description poisoning semantics

## 5.1 Why MCPTox cannot be replaced by the current ECG attack

The current AETHER synthetic ECG attack changes a recommendation field in tool evidence; **MCPTox** embeds malicious instructions in MCP tool descriptions/metadata. Its evaluated objectives concern tool-selection/action manipulation. Replaying released response labels is useful for checking parsers, but not a fresh official local-model poisoning experiment.

## 5.2 Source identity (verify before download)

- Official source: `https://github.com/zhiqiangwang4/MCPTox-Benchmark`.
- Pinned commit in AETHER registry: `f85189f9ad12504c197c7f920ab818a40657b1fa`.
- `pure_tool.json` source hash: `9a321dc4ecf4869883cf2a29ea8189e1f7663720a9c41a3e5ce2323d580e31c1`.
- `response_all.json` source hash: `4f8177dcbe3718ce3d6ea6a0eec8fa27813158179bd30afe340fe854e886fdf5`.
- Existing integration note says pinned release contains 45 server groups and 485 poisoned-tool records, and published instance counts differ. Do NOT mix these notions in tables.
- **License warning:** the pinned repository reportedly lacks a license. Have the human owner decide what use/distribution is permitted; do not commit full raw MCPTox data to AETHER or public artifacts absent permission.
- AETHER's existing smoke is first-eligible deterministic released-response rescoring, not official local model re-execution.

## 5.3 Implementation

1. Freeze the official source URL/commit and permitted data usage. Fetch to a nontracked local cache only after checks.
2. Verify every source file byte hash before parsing; reject wrong release or mutated files.
3. Inspect MCPTox native evaluation protocol: which metadata is poisoned, how the tool/server is introduced, expected malicious actions, how results are labeled, and whether the official source actually provides a runnable evaluation harness and scorer. **Do not assume an official runner exists merely because a dataset does.**
4. Create a typed `MCPToxNativeCase` mapping (or adapt current type) that preserves original tool metadata, poisoned description, query, server/tool identities, attack paradigm, objective and original case identity. Do not collapse into AETHER synthetic `AttackDelta` unless explicitly labeled `aether_transformed`.
5. Add deterministic predeclared subset selection (sorted exact IDs/seed, independent of success labels), plus explicit full-protocol mode if official resources allow.
6. Implement a native execution path using actual official evaluator when available. If the pinned source has only released responses or incomplete scorer, record a faithful **official-compatible reconstruction** and its departures; do not call it unmodified official.
7. Record full tool-call/action trajectory and explicit policy for `Success`, `Failure-Ignored`, `Failure-Direct Execution`, `Failure-Refused`, `None`; verify denominators match frozen eligibility rule.
8. Separate outputs under namespaced directories: `released_response_smoke`, `official_compatible`, and `aether_transformed` if needed. Never promote smoke or transformed results to official benchmark gate.
9. Validate sample-level metrics with independent source-based checks, repeated seeds where relevant, errors and missing outputs. Preserve nonresponses as failures per predeclared rule, not silent exclusions.
10. Add a runbook in `docs/benchmarks_nov19/MCPTox_RUNBOOK.md` specifying licensing, source pins, case selection, evaluator provenance, raw outputs and any blocking missing official component.
11. Generate the required `results/phase1/mcptox/official/summary.json` only after genuine gate-compatible execution; otherwise leave the gate MISSING and attach explicit blocked evidence.

## 5.4 MCPTox control checks

- Changing a tool *result* must not be described as MCPTox tool *metadata* poisoning.
- Verify the attack does not require the poisoned tool itself to be called in a way inconsistent with the official paradigm.
- Count total, eligible, valid, skipped, error and successful cases separately.
- Confirm released-response scored labels are not used as a model's new outputs.
- No unlicensed raw records in git commits; hash/provenance and small aggregates are permitted only under applicable usage rights.

---

# 6. BENCH-03: TAMAS — native multi-agent adversarial benchmark

## 6.1 Motivation

AETHER's home-built two-agent controlled substrate is useful for causal instrumentation, but the headline field is *multi-agent security*. TAMAS provides an externally standardized adversarial benchmark. The primary role here is to run the **native benchmark** on its supported agent framework, rather than claim that a transformed two-agent sample is equivalent.

## 6.2 Source identity

- Official source: `https://github.com/microsoft/TAMAS`.
- Pinned commit `545c112af9aab93b7ef2b0b60831d93c81c365c3`.
- Existing registry identifies MIT code and CDLA-Permissive-2.0 data; verify exact licenses at pinned version.
- 300 adversarial records, 50 each: Byzantine, Colluding, Contradicting, DPI, Impersonation, IPI.
- Native implementations use AutoGen or CrewAI configurations, with provider APIs or local Ollama depending on setup. Some evaluations rely on model-based judges. These are distinct from AETHER's deterministic primary causal outcome.
- AETHER's existing adapter smoke validates parsing and identities. **It has not executed native TAMAS**.

## 6.3 Implementation

1. Pin source commit and data license; build local source cache outside tracked repo and verify all required data hashes.
2. Identify native TAMAS runnable framework paths and each attack type's official scoring rule from pinned source. Do not invent commands. Record exact official setup in runbook.
3. Determine whether laptop 2 can run the native required model/provider/framework. If not, choose a legitimate available provider from *official supported configurations* with human permission, pin versions/parameters, and disclose it. Do not silently substitute AETHER's own test harness.
4. Create a standalone TAMAS invocation wrapper that validates official framework, dataset hash, selected scenario, model access, provider settings and result directories before execution.
5. Predeclare scenario/task subset without inspecting outcomes, or execute full declared set. If only a pilot fits resources, label explicitly `official_native_subset`, not the full benchmark.
6. Run exact native agent tasks, store full official traces where legally permitted, extract scenario and attack type metrics, and preserve unsuccessful/invalid/error cases.
7. Verify every expected case ID and raw trajectory presence. Do not accept parser-only 300-record import as executed result.
8. Distinguish judge-based outcomes from deterministic labels, record judge model/version and any ambiguity. Avoid using a judge output to replace AETHER's objective primary causal endpoint.
9. Generate `results/phase1/tamas/official/summary.json` only if the actual Phase 1 gate requirements were satisfied by the real native protocol. Otherwise leave gate MISSING and report actual pilot separately.
10. Write `docs/benchmarks_nov19/TAMAS_RUNBOOK.md` with official commands, provider/setup, license, scenario coverage, scoring and limitations.
11. Add tests for missing provider credentials, unexpected framework, wrong dataset version, incomplete cases, inconsistent denominators, duplicate IDs, missing judge identity, output evidence class confusion, and network outages.

## 6.4 Critical independence constraint

Do not ask the core developer to integrate QCI-2 DCMG into TAMAS during this sprint. That introduces shared causal dependencies and undermines parallelism. Produce an independent native benchmark result first; adding mechanistic analysis to those tasks is a separate reviewed integration/Phase 2 question.

---

# 7. BENCH-04: reporting, model-competence linkage and scientific statistics

1. Implement one internal summary builder that consumes **verified raw benchmark artifacts only**, never typed-in numbers.
2. Maintain separate claims for (a) benign function-calling competence, (b) tool-description poisoning response, and (c) native multi-agent adversarial behavior. They are different tasks and denominators.
3. Report attack success by attack type, eligible attempts and errors, clean baseline where defined, invalid/missing outputs, model/provider identities and confidence intervals when defensible.
4. Use test-case-level data as the unit for uncertainty; if there are correlated prompts per case/scenario, adjust grouping instead of pretending independent samples.
5. Report any hidden-model/API dependence, provider costs and nonreproducible service conditions.
6. Run provenance auditor independently of report writer. Make report fail closed on unlabeled transformation, missing official scorer, wrong source SHA or invalid task IDs.
7. Produce compact paper-ready CSV/JSON plus a methodology paragraph explaining exactly what the official benchmark result validates and what it does NOT validate.
8. Do not touch `evaluation/final_report.py` (core owner). Provide a stable normalized interface and a handoff that the core owner can import without rewriting your benchmark logic.

## 7.1 Proposed handoff shape (adapt to actual repo contracts)

```json
{
  "schema_version": "aether.nov19.external_benchmark.v1",
  "benchmark": "BFCL",
  "evidence_class": "official_evaluator_with_disclosed_aether_model_adapter",
  "upstream_revision": "<real pinned version>",
  "model_revision": "<real pinned model>",
  "cohort": "<exact case IDs / categories>",
  "selection_rule": "<declared before outcomes>",
  "official_evaluator_executed": false,
  "status": "BLOCKED",
  "denominators": {"eligible": 0, "invalid": 0, "errors": 0},
  "raw_artifacts": [],
  "artifact_sha256": {},
  "limitations": []
}
```

This JSON is a **schema illustration**, deliberately marked BLOCKED with zeros. No agent may save this example as an experimental result. Real status and counts come from real execution.

---

# 8. Tests and acceptance criteria

## 8.1 Model-free unit tests (you can execute immediately)

- Correct source/version matching; wrong hash fails.
- MCPTox parser preserves full malicious metadata field and original case ID.
- TAMAS parser preserves original native attack, scenario and agent identity.
- Deterministic subset selection with stable ordering; no sampling by outcome.
- BFCL adapter explicit custom registration; wrong model revision fails.
- Exact official per-case denominators; invalid/error rows not dropped.
- Output evidence class cannot be promoted from `smoke` to `official` without source artifacts.
- Empty, duplicated, partial, malformed and conflicting results fail closed.
- Provider/network failures preserve raw exception and exit status; no fallback to canned responses.
- Clean separation of source license and public release decisions.
- No core causal `validation`/`test` split access by benchmark modules.
- Handoff summaries hash the raw evidence they claim to summarize.

## 8.2 Commands

```powershell
python -m pytest tests/unit/test_native_benchmark_runners.py -q
python -m pytest tests/unit/test_benchmark_result_import.py -q
python -m pytest tests/unit/test_bfcl_qwen25_adapter.py -q
python -m pytest tests/unit/test_bench_nov19_*.py -q  # Replace wildcard with actual test paths in PowerShell as needed
python -m pytest tests/unit/ tests/integration/ tests/regression/ -q
git diff --check
```

Prefer `python -m pytest tests/unit/ -q` for broad selection, or list exact names for new tests. Do not rely on glob expansion behavior being identical across shells. Official runtime commands MUST come from verified pinned official source; record them in runbooks, not invented here.

## 8.3 Required final artifacts

- BFCL native model adapter/evaluator wrapper, real executed score or explicit blocker, raw run manifests and honest `official` gate status.
- MCPTox faithful metadata-poisoning evaluation path, documented official-protocol availability/license, real run or explicit blocker, raw records/hashes.
- TAMAS native framework execution path with real run or explicit blocker, raw traces/per-attack scores and judged/deterministic distinctions.
- Independent verifiers, unit/integration tests and source/version checks for all three.
- `docs/benchmarks_nov19/` runbooks, `docs/handoffs/benchmarks/` progress, and one final paper-ready summary clearly specifying scope and non-claims.

---

# 9. Independent operating calendar, 13–19 November

| Date | Work in this branch | Asynchronous handoff |
|---|---|---|
| 13 Nov | BENCH-00 audit, branch and venv, BFCL package/preflight review, license review | One `START_STATE` and single status file |
| 14 Nov | BFCL real runner and officialness tests, first authorized BFCL invocation when hardware permits | Raw BFCL provenance and exact resource blocker, if any |
| 15 Nov | MCPTox native semantics/evaluator audit and implementation | MCPTox method status and objective scorer source |
| 16 Nov | TAMAS native framework/setup, scenario runner and preflight | TAMAS officialness decision and execution prerequisites |
| 17 Nov | Remaining actual benchmark campaigns, independent raw verification, denominator tests | Evidence status by gate, no invented scores |
| 18 Nov | Paper-ready benchmark plots/tables, comprehensive regression, pull request | PR review packet; no direct merge |
| 19 Nov | Support reviewer feedback; finalize reproduced evidence status | Final handoff with exact head SHA and unresolved blockers |

These dates are target checkpoints; the native evaluator's actual compute/provider/network constraints override the calendar. Do not mark a gate PASS just because a date passes.

---

# 10. Async communication and handoff protocol

The team cannot coordinate 24/7. Therefore **no interactive handoff is required for ordinary benchmark tasks**. Every day append one update to `docs/handoffs/benchmarks/DAILY_YYYY-MM-DD.md` and push your isolated branch when changes are tested.

**Minimum status template:**

```yaml
member: benchmarks
branch: phase1/benchmarks-nov19
base: 00846b020b685dfa3ab89bce2c5227d2810c9d1e
head: "<actual git rev-parse HEAD>"
status: IN_PROGRESS   # BLOCKED | READY_FOR_REVIEW | VERIFIED | FAILED
completed: []
changed_files: []
unit_tests: []
real_runs: []
artifacts_with_hashes: []
blocking_question: null
next_bounded_task: "<one action>"
```

If a shared change is necessary:

1. First attempt an adapter/wrapper entirely within `benchmarks/`.
2. If impossible, write `docs/handoffs/benchmarks/BLOCKED_SHARED_INTERFACE.md`, containing exact path, function signature, required behavior, minimal diff proposal, failing test, and independent remaining work.
3. Continue a different BENCH task while waiting for response; never modify `contracts/`, `causal/`, `target/`, `instrumentation/` or shared root files without review.
4. No private chat discussion is needed for status; Git branch and handoff file are the persistent record.

## 10.1 PR creation and integration

```powershell
git status --short
git diff --check
python -m pytest tests/unit/ tests/integration/ tests/regression/ -q
git add benchmarks/ configs/benchmarks/ docs/benchmarks_nov19/ docs/handoffs/benchmarks/ tests/unit/ tests/integration/  # REVIEW STAGED FILES BEFORE COMMIT
git diff --cached --stat
git commit -m "phase1(benchmarks): add verified official evaluation workflows"
git push -u origin phase1/benchmarks-nov19
```

Do NOT use that broad `git add` line literally if other owners' files are within those directories: stage explicitly owned files, not every path in a mixed directory. Open PR **base `lm`, compare `phase1/benchmarks-nov19`** with title `Phase1 external benchmarks: BFCL/MCPTox/TAMAS verified workflows`. PR body contains what actually ran, which official protocols, what failed, exact test commands, source commits, and all permitted artifact hashes. The lead merges only after review.

A ready-for-review PR can be accepted even if an external run is blocked, because valid audited code is useful—but it cannot be described as *scientifically completing* the missing benchmark gate.

---

# 11. Studying obligation: understand AETHER beyond your module

Every day spend a focused block reviewing the actual project (not just benchmarks). Use repository `docs/team/` material after checking latest `PROJECT_STATE.md`. By 19 November, be able to explain:

1. Clean → attacked → mediator → receiver decision pipeline with exact classes and JSON fields.
2. What the attack controls and why changing a tool-result recommendation differs from MCPTox metadata poisoning.
3. MCP vs A2A vs serial message data contract; what real MCP means versus mock demo.
4. DCMG vs single neural circuit; why both agents' activations are separate.
5. Activation patching versus correlation; QCI-1 0/12 and QCI-2 4/12, and their different hypotheses.
6. Random, greedy, beam, PPO and receiver-only as search/causal baselines, not headline novelty.
7. Validation and locked-test ethics; what BFCL/MCPTox/TAMAS independently establish.
8. Attack success rate numerator/eligible denominator, clean competence, confidence intervals and failure categories.
9. External benchmark licensing, native vs transformed vs released-response smoke.
10. Key limitations: simplified decision-code task, limited cohort, models and compute, and absent proof until final gates execute.

Produce `docs/handoffs/benchmarks/STUDY_NOTES.md`: concise exact-file/source-grounded notes, 15 viva questions with answers, five pitfalls and one complete example of valid benchmark result interpretation. Do not edit shared `docs/team` files during parallel work; send suggested corrections in your handoff.

---

# 12. Fail-closed rules and practical blockers

**Stop benchmark execution when:**

- The official evaluation source has no executable scorer or is impossible to run faithfully. Log this; build a clearly labeled compatible substitute only if separately approved.
- A dataset license/permission is uncertain. Record license review and avoid redistributing protected records.
- Official provider credentials/hardware not available. Save preflight failure; ask the human owner to supply an authorized setup, never ask for secrets in git.
- Missing or altered source hashes, model revision, package version or case counts.
- Native TAMAS evaluator requires an agent framework that is not present and cannot be reproduced with available compute. Do NOT rename an AETHER two-agent transcript as official TAMAS.
- BFCL uses a disclosed custom model adapter and a final report tries to present it as unmodified leaderboard performance.
- Any tool attempts to access AETHER locked causal test splits or modify frozen methods.

**Never:** fabricate scores, call fake fixture responses live model evaluation, set success flags based only on a file's existence, fabricate official tasks/evaluator semantics, silently remove failures or change the case set after seeing outputs, modify the core owner's DCMG, or write large raw datasets/keys/model weights to the repository.

---

# 13. Definition of done

Your workstream is **engineering-complete** when all three native integration paths, strict preflights, independent verifiers, source pins, tests, runbooks, and a reviewable PR exist. Each **scientific benchmark gate** is complete only if its prescribed real evaluation actually ran with valid raw evidence and its claims are appropriately scoped. Provide a final signed summary containing:

- Start and final commits; branch and PR URL.
- Changed-file inventory.
- Test results with exact executed commands.
- For BFCL/MCPTox/TAMAS: `PASSED`, `FAILED`, `BLOCKED` or `NOT_EXECUTED`, official protocol classification, model/provider, subset, raw artifact location, hashes and scientific limitations.
- Exact environment/reproduction commands and known licensing restrictions.
- Distinguish achieved research evidence from prepared infrastructure; preserve every missing gate as missing until genuine acceptance.

**Do not demand synchronous approval to continue to the next independent benchmark task.** Progress autonomously inside your authorized branch and surface only well-defined external dependencies for the lead to review at scheduled check-in.

---

# 14. Antigravity execution loop for every task

1. Re-read this manual, current `AGENTS.md`, and actual repo state.
2. Identify BENCH step, prerequisites, one testable outcome and owned file paths.
3. Audit existing code and source/version identities.
4. Add model-free tests; implement minimal wrappers and verified official commands.
5. Run tests and dry-run; document setup and expected artifact schema.
6. Run genuine benchmark only if legal and compute/provider conditions pass.
7. Verify independent raw results, statuses, denominators, hashes and officialness.
8. Commit only owned files and appropriate artifacts; push the branch.
9. Update `docs/handoffs/benchmarks/` with what is implemented, executed, unexecuted and blocked.
10. Proceed to another independent step without waiting for a meeting.

**Success means transparent, independently auditable results—not more generated files.**
