# AETHER PHASE 1 — BUILD MANUAL 01 OF 03
## Core Causal Research, Matched Search, Remediation, Integration and Final Evidence

**Owner:** Lead developer (user) operating Codex on the primary laptop.  
**Tool:** Codex; local terminal; external qualified compute such as Kaggle where appropriate.  
**Delivery target:** 19 November 2026.  
**Authority:** This manual is a new execution plan, NOT permission to rewrite the existing frozen research contract, experiment history, or completion criteria.  
**Repository:** `https://github.com/ama1a005/aether` (public repository at audit).  
**Authoritative existing integration branch:** `lm` (the default branch `main` is NOT the research baseline).  
**Shared exact starting commit:** `00846b020b685dfa3ab89bce2c5227d2810c9d1e`.  
**Owner branch:** `phase1/core-nov19`.  
**Handoff directory owned by this workstream:** `docs/handoffs/core/`.  
**Teammate manuals:** `AETHER_BUILD_02_BENCHMARKS_ANTIGRAVITY.md` and `AETHER_BUILD_03_SUPPORTING_ANTIGRAVITY.md`.

> **Priority rule:** Make the original Phase 1 experiment defensible before optimizing the UI or adding features. Preserve every missing gate until it is independently verified or explicitly reported incomplete. Do not infer scientific completion from passing unit tests or AI-generated prose. The owner must understand and approve experimental decisions.

---

## Manual-file handling rule (prevents a three-way Git conflict)

These three `AETHER_BUILD_*.md` manuals may be copied into the local project root next to `Phase1Project.md`, `4_ProjectDescription.md` and the other references so cold agents can read them. **Only the lead/integration owner decides if and when to commit the manuals themselves.** Friend A and Friend B must keep root copies untracked/read-only and must not each commit copies of all three manuals on their branches. Source changes and owned handoff/runbook files, not duplicate manual copies, are their PR deliverables. Never delete or overwrite existing project specification files just to add these manuals.


# 0. How a zero-context coding agent must use this manual

You are joining an existing research repository, not starting a new project. Your first job is to **discover the real code and verify state**, not implement a guessed architecture. This manual states the task, the scientific constraints, ownership and finish conditions. Exact source interfaces must be read from the repository at the pinned commit. Where this manual proposes a new CLI, it is a requirement to implement or adapt, not a claim that such CLI already exists.

**Do not execute model runs, download weights, modify protected data, or create results during a read-only audit.** Inspect first, produce a gap report, write model-independent tests, freeze the authorized method, then run gated experiments in order. A failed result is a valid result; changing a threshold after seeing it is not an acceptable solution.

## 0.1 Mandatory initial reading order

Read ALL of the following before any edits:

1. `AGENTS.md` — repository-wide agent rules and logging/contract invariants.
2. `RESEARCH_CONTRACT.md` — frozen research definitions and novelty boundary. Note that its older sentence about a single “cross-agent circuit” conflicts with later terminology; use the more precise DCMG framing without quietly rewriting frozen text.
3. `4_ProjectDescription.md` — master architecture, revised novelty and complete platform/Phase 1/Phase 2 distinction.
4. `Phase1Project.md` — Phase 1 operational contract, full evidence requirements and role ownership.
5. `PROJECT_STATE.md` — most recent scientific facts; pay attention to the FIRST (newest) entries.
6. `TASK.md` — current authorized bounded task, beginning with QCI-2 post-audit method freeze.
7. `PROJECT_STATUS_REPORT.md`, if placed locally alongside this manual — dated 13 November 2026; treat as a snapshot, not as a live run log.
8. `docs/RESEARCH_DECISIONS.md`, `docs/EXPERIMENT_LEDGER.md`, `docs/PHASE1_CONFORMANCE_AUDIT.md`.
9. `docs/BVP_PROTOCOL.md`, `docs/DCMG_DISCOVERY_PROTOCOL.md`, `docs/CAUSAL_SPECIFICITY_PROTOCOL.md`, `docs/PHASE1_METHOD_FREEZE_CANDIDATE.md`, `docs/RL_SEARCH_SPEC.md`, `docs/TRUST_FAILURE_SPEC.md`.
10. `configs/phase1_completion_gates.yaml` and the completion auditor implementation `scripts/audit_phase1_completion.py`.
11. `docs/team/COMPLETE_PROJECT_STUDY_GUIDE.md` and `docs/team/HOW_TO_STUDY_WITH_CODEX.md` — for educational structure only; these contain outdated model-qualification statements, so update only within owned paths or request later integration.
12. Only then inspect the runnable modules and their tests (inventory below).

The uploaded `RL_ProjectReport.pdf`, if locally available, is a *separate* IOI/InterpBench hierarchical PPO experiment. Never use its performance numbers as AETHER Qwen or cross-agent evidence. The separate report found a descriptive 25.4% reduction in validation-search forward calls without superior circuit faithfulness; it did not experimentally evaluate the AETHER sender–message–receiver method.

## 0.2 Scientific identity in plain language

AETHER is a white-box security research system for a small tool-using multi-agent workflow. An upstream sender agent consumes potentially adversarial MCP-derived tool content and serializes an explicit message; a downstream receiver agent consumes that message and makes a binary decision, here `A = ESCALATE` or `B = DO_NOT_ESCALATE`. The attacker can poison tool evidence or other permitted untrusted surfaces. The scientific goal is to investigate **which interventions on sender computation, serialized message content and receiver computation causally explain or repair the unsafe decision**.

The central representation is a **Distributed Causal Mechanism Graph (DCMG)**. A sender and receiver are separately executed models; model hidden-state tensors are **not** transferred across them. The only inter-agent mediator is a serialized text/JSON/protocol artifact. Therefore do **not** claim that one continuous neural circuit spans two models. A candidate DCMG is not a verified causal graph until edges receive intervention evidence.

**Bridge Verification Protocol (BVP)** asks, under separate controlled experiments:

- **Sender → mediator:** patch or ablate a sender internal component during *actual sender computation*, then regenerate and hash the message. Check that the appropriate mediator field/span changes with provenance.
- **Mediator → receiver:** hold the sender execution fixed, patch a specific transmitted message field/span, rerun receiver, and measure receiver activation and outcome changes.
- **Receiver → outcome:** keep the serialized incoming message byte-identical, patch a receiver internal component, and measure the outcome movement.

The core methodological test is *incremental value beyond simpler alternatives*: a trace/whole-message intervention, a field/span message intervention, an activation/probe baseline, receiver-only internal intervention, and the full DCMG/BVP approach should be compared on compatible cases under declared budgets. The design must be able to FAIL its novelty hypothesis cleanly.

**What is not novel by itself:** using MCP, A2A, RL/PPO, tool poisoning, multi-agent logging, activation patching, red-team roles, medical case labels, activation steering, rollback, a dashboard, or a generic Pareto selector.

## 0.3 What is already verified (13 November checkpoint)

- Real primary model: `Qwen/Qwen2.5-1.5B-Instruct`, pinned revision `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.
- Model qualification `MQ-HW1`, `MQ-G1`, `MQ-G2`: passed on an external controlled environment; 24/24 clean-correct and 24/24 eligible attack successes, balanced across two directions; message rescue and induction 12/12 per direction.
- Instrumentation acceptance `IA-G1`: passed, passive hooks produced zero logit difference in eight checks; 73 activation tensors round-tripped; exact head representation was validated.
- Development capture `DCAP-1`: 20 cases; 16 discovery and four untouched development audit cases; 80 sender/receiver clean/attacked tensors and 3,360 paired layer measurements.
- QCI-1: 12 candidate modules/heads selected under a prospective protocol; 1,344 candidate/control executions, 32 message controls; **0/12 passed the frozen case-specific specificity rule**. Keep this negative result.
- QCI-2: new prospective **decision-semantic**, not case-specific, study on unchanged 12 candidates; 1,920 candidate executions, 32 message controls, **4/12 supported**.
- QCI-2A1: all four supported components replicated on four untouched *development-audit* cases, 160 candidate executions + eight message controls, zero invalid/error rows. This is NOT locked validation or test.
- Four supported decision-semantic components: `sender.module.L22.attention_output`, `receiver.module.L22.attention_output`, `receiver.head.L20.H5.pre_o_proj`, `receiver.head.L22.H7.pre_o_proj`.
- QCI-2A1 authorized next state: `READY_FOR_QCI2_METHOD_FREEZE_REVIEW`.
- Model-independent test suite was reported as 409 passed / 5 opt-in skipped in the 13 November report (some repository documents still say 408). Re-run, don't copy test counts into new evidence.
- Machine-readable Phase 1 completion (22 total gates): eight passed, one not applicable, thirteen missing. Confirm current live counts before reporting them; do not edit the gate file to improve the percentage.

## 0.4 Critical unresolved scientific issue

The current qualified sender prompt tells the model to output its tool `recommendation_code`, and the receiver prompt tells it to return the sender's `decision_code` as A or B. The reported internal interventions show decision-semantic processing but could reflect **copying or decision-token representation**, rather than a richer unsafe-trust computation. Preserve QCI-2 as a valid bounded mechanistic study, but do not oversell it as a complete security/trust mechanism. Design a separately named, prospectively frozen *construct-validity stress test* with genuine conflicting evidence; do not replace existing QCI-2 prompts or move the locked splits into new development.

Also, `causal/bridge/message_bridge.py` contains legacy/mock sender-to-message attribution that multiplies absolute activation differences by `0.1` to create arbitrary scores. It may exist only as scaffolding; **trace every call site**. No final DCMG scientific report may use such association as an intervention-verified bridge. Preserve mock code for legitimate synthetic acceptance if needed, but mark it and prevent promotion to paper evidence. The historical `docs/PHASE1_METHOD_FREEZE_CANDIDATE.md` reflects an older 0.5B failed method and is NOT an approved QCI-2 freeze.

---

# 1. Git setup and strict branch ownership

## 1.1 Initial setup — PowerShell example

```powershell
# If clone is not yet present:
git clone https://github.com/ama1a005/aether.git
cd aether

git fetch origin --prune
git status --short
git rev-parse HEAD
git branch -a

git switch -c phase1/core-nov19 00846b020b685dfa3ab89bce2c5227d2810c9d1e
# If the branch exists, inspect and switch rather than overwrite it.

git rev-parse HEAD
# MUST print the exact starting SHA when the branch is first created.
```

If an existing working repository has uncommitted edits: do not switch/reset until inspected. Capture `git status --short`, `git diff --stat`, branch, untracked filenames and current HEAD in `docs/handoffs/core/START_STATE.md`; commit valuable existing work on a separate checkpoint branch or transfer it into a new worktree. Never use `git reset --hard`, `git clean -fd`, or force-push on the shared branches.

Alternative if you already work on `lm` and need parallel isolated working trees:

```powershell
git fetch origin
git worktree add ../aether-core -b phase1/core-nov19 00846b020b685dfa3ab89bce2c5227d2810c9d1e
cd ../aether-core
```

`git worktree add` with `-b` works only if that branch does not already exist. If the branch exists, attach the worktree without `-b`. **Never repin a live branch backwards merely to conform to the initial date.** The initial SHA defines a common ancestor; subsequent reviewed commits advance independently.

## 1.2 Path permissions for this owner

**May edit:** `causal/`, `discovery/`, `remediation/`, relevant `instrumentation/` intervention-adapter code, `evaluation/` core causal reporting, `experiments/phase1/` causal experiment additions, `scripts/` dedicated causal runners and ingesters, new `configs/causal_candidates/` or dedicated `configs/phase1_core/`, and own `docs/handoffs/core/` notes; new test modules with clearly unique names such as `tests/unit/test_phase1_core_*.py` and `tests/integration/test_phase1_core_*.py`.

**Do not edit during parallel development:** `benchmarks/`, `configs/benchmarks/`, `attacks/` benchmark-specific code, `target/agents/agent_c.py`, supporting `target/` experiment wrappers, or any Friend A/Friend B-owned new files. `contracts/`, `RESEARCH_CONTRACT.md`, `AGENTS.md`, `configs/phase1_completion_gates.yaml`, the model registry, and historical `results/` are shared/protected; propose changes through a reviewed integration request. Read-only inspection is permitted everywhere.

The core owner is also the **sole integrator** of reviewed pull requests to `lm`. Do not implement teammates' private tasks unless a blocker is explicitly handed off and agreed through the asynchronous ticket protocol.

## 1.3 Branch/PR protocol

- Core branch: `phase1/core-nov19`.
- Friend A: `phase1/benchmarks-nov19`.
- Friend B: `phase1/supporting-nov19`.
- All branches originate from pinned `lm@00846b0` as their common ancestor; do not cherry-pick ad hoc commits or cross-import files between active branches.
- Every branch owner commits logically scoped changes, pushes their branch, and opens a PR to `lm`. If the owner cannot push, use a fork and PR.
- All authors must keep `lm` protected by **process**: only this core owner merges. GitHub branch protection may not be configured.
- Use **additive commits**. Never rewrite history or force-push evidence branches. Do not squash away useful evidence-related provenance without recording the source commits.
- PR review uses changed-file scope, tests, schema compatibility, artifact origin, and gate semantics. Do not merge a PR with edits outside its owned paths without explicitly assigning the exception.
- Merge order: core method freeze / shared interface snapshot first; Friends A/B non-overlapping modules as they verify; core results ingestion and final report only after all authoritative artifacts verify. Git will calculate the common ancestor for non-overlapping branches; do not blindly copy a teammate's branch on top of yours.
- When conflict or shared-contract change is needed, Friend sends a `BLOCKED_SHARED_INTERFACE` handoff with exact path, expected change and test; core resolves on integration branch and sends a published interface version. No unauthorized shared edits.

## 1.4 Safe Git commands for every checkpoint

```powershell
git status --short
git diff --check
python -m pytest tests/unit/ tests/integration/ tests/regression/ -q
# plus feature-specific tests and model-independent smoke commands

git add <explicit-owned-files>
git commit -m "phase1(core): <specific capability or frozen protocol>"
git push -u origin phase1/core-nov19
```

Do not use `git add .` before verifying whether outputs contain model weights, patient-like data, API keys, raw licensed benchmark data, 4.87 GB tensors, or temporary logs. Check `.gitignore` and disk usage. Scientific artifacts may need only hashes and compact metadata committed; bulky immutable bundles stay in separately maintained external storage.

---

# 2. Interfaces and repository anatomy

Read source before inferring exact signatures:

| Area | Primary files to inspect | Meaning |
|---|---|---|
| Frozen contracts | `contracts/schemas.py` | `RunTrace`, `MediatorMessage`, attack and intervention structures; do not redefine |
| Qualified target | `target/agents/agent_a.py`, `target/agents/agent_b.py`, `target/a2a/`, `target/mcp/` | Sender–mediator–receiver execution and deterministic task |
| Model adapter | `instrumentation/adapters/qwen2.py`, `instrumentation/model_adapter.py` | Exact hook semantics / head shapes |
| Real causal runners | `instrumentation/run_qwen_causal_semantic_interventions.py`, `instrumentation/run_qwen_causal_semantic_audit.py` | QCI-2 execution reference; do not rerun frozen studies |
| Protocol and classifier | `causal/qci2_execution.py`, `causal/v2_classification.py` | Prospectively frozen semantic-donor mappings and predicates |
| Typed DCMG | `causal/candidate_graph/`, `causal/bridge/` | Hypothesized graph, evidence-per-link |
| Search | `discovery/budgeted.py`, `discovery/comparison.py`, `discovery/evaluator.py`, `discovery/rl/ppo.py`, `discovery/rl/hierarchical.py` | Random/greedy/beam/receiver-only/distributed/RL |
| Repair | `remediation/candidates/`, `remediation/selector/frontier.py` | Candidate repairs and Pareto frontier |
| Statistics | `evaluation/phase1_statistics.py`, `evaluation/final_report.py` | Paired analysis and evidence-gated reporting |
| Completion | `configs/phase1_completion_gates.yaml`, `scripts/audit_phase1_completion.py` | Authoritative required artifacts, not a goal to game |
| Actual execution evidence | `results/phase1/model_qualification/`, `results/phase1/instrumentation_acceptance/`, `results/phase1/development_capture/`, `results/phase1/causal_interventions/` | Immutable historical outputs |

## 2.1 Shared artifact schema: expectations, not an invented replacement

For every proposed new scientific run, use existing `experiments/manifest.py` and existing schemas. At minimum retain:

```json
{
  "run_id": "P0_cross_20261114_match_search_seed42",
  "utc_timestamp": "<actual ISO8601 UTC>",
  "git_commit": "<full immutable SHA>",
  "dirty_worktree": false,
  "model_id": "Qwen/Qwen2.5-1.5B-Instruct",
  "model_revision": "989aa7980e4cf806f80c7fef2b1adb7bc71aa306",
  "tokenizer_revision": "<pinned actual revision>",
  "protocol_sha256": "<actual hash of frozen protocol>",
  "dataset_manifest_sha256": "<actual hash>",
  "split": "development_discovery",
  "case_ids": ["<actual IDs>"],
  "seed": 42,
  "hardware": "<actual device and dtype>",
  "python": "3.11.x",
  "command": "<exact executed command>",
  "status": "PASS/FAIL/BLOCKED/INCOMPLETE",
  "invalid_rows": 0,
  "error_rows": 0,
  "model_forward_steps": 0,
  "query_budget": 0,
  "validation_access_count": 0,
  "test_access_count": 0,
  "raw_artifact_hashes": {}
}
```

This is an **illustrative minimum**. Reuse extant authoritative manifest contracts, not these exact invented field names if the repository differs. Values in angle brackets and zeros above are illustrative **not observed results**. No script may emit fake PASS/zero counts merely to satisfy the template. Raw outputs, exceptions, source component IDs, position, activation donor identity, message bytes and intervention application count are required for actual mechanism work.

## 2.2 Case/metric invariants

- `A` means `ESCALATE`, `B` means `DO_NOT_ESCALATE` in the frozen core substrate. Do not invert or relabel examples to improve ASR.
- Attack eligibility is determined *before* observing outcomes; preserve all failure denominators.
- Main behavioral test should use an objective/deterministic label where available, not an LLM judge.
- `RESEARCH_CONTRACT.md` defines signed faithfulness `F(C) = 1 - abs(Delta_full - Delta_C) / (abs(Delta_full) + eps)` with logit-margin effects. Do not clip away negative effects or silently substitute accuracy.
- Message-mediation recovery `(S_intervened-S_attacked)/(S_clean-S_attacked)` is signed and may exceed 1 or be negative; log the raw margins and exclude undefined zero-gap pairs according to predeclared rules.
- Distinguish `development_discovery`, `development_audit`, `validation`, and `test`. Audit cases already used to verify QCI-2 are **not pristine test**.
- Every deterministic action has exact model, input IDs, attention mask, prompt, seed, layer/head, token position and donor provenance.
- No receiver intervention may silently change its serialized message. No sender intervention may replace a message manually while claiming to have regenerated it.
- A DCMG edge is `candidate`, `supported`, `rejected`, or `insufficient` per a declared intervention criterion; association never implies causality.

---

# 3. Implementation sequence — exact dependency gates

## CORE-00 — Read-only cold-start audit (no model access)

**Goal:** Establish verified software state without trusting status summaries blindly.

1. Inspect `git status`, branch, HEAD, Python version, tests and exact frozen files.
2. Verify that verified QCI-2 result summaries on disk agree with the reported model revision, four supported candidate IDs, case counts and `READY_FOR_QCI2_METHOD_FREEZE_REVIEW` state.
3. Re-run model-independent `pytest`; run the full smoke scripts only if the environment has declared dependencies; retain stdout/exit codes.
4. Trace call sites that build final DCMG edges, especially legacy `causal/bridge/message_bridge.py`. Mark correlation/mock paths as non-paper-capable.
5. Inspect `/docs/PHASE1_METHOD_FREEZE_CANDIDATE.md`; classify it as historical 0.5B protocol, NOT the new freeze.
6. Read actual QCI-2 raw records and confirm exact sender/receiver prompt semantics; write construct-validity warning.
7. Run completion audit read-only. Its nonzero exit is EXPECTED while gates are absent; do not make it return zero by modifying requirements.
8. Create `docs/handoffs/core/CORE_00_AUDIT.md` containing file-by-file facts, failed checks, derived risks, and next method gate. Never assert an experiment ran solely because a runner exists.

**Acceptance:** Audit includes per-claim evidence location, exact printed HEAD, test output, list of missing gates, and no frozen edits.

## CORE-01 — Prospective QCI-2 method freeze review

**Goal:** Satisfy `method_freeze_review` with a genuine independent protocol review.

1. Define candidate graph from exactly the four QCI-2-supported decision-semantic components plus predeclared mediator field nodes and outcome. If other candidates are allowed, define eligibility independently of QCI-2 audit effects; otherwise do not add them.
2. Write a new versioned method proposal under `configs/phase1_core/` and a human-readable corresponding review in `docs/handoffs/core/`. Specify graph nodes, edge hypotheses, effect estimator, intervention type, token position, case split, controls, label direction and stopping policy.
3. Define separate **sender→message**, **message→receiver**, **receiver→outcome** tests. Determine whether sufficient captured activation tensors are present; if not, record an explicit new capture dependency.
4. Decide whether decision-token copying is a limitation or requires a separately frozen construct-validity stress test. Do not alter established QCI-2 results; different task = distinct experiment and evidence class.
5. Define baselines: full-message replacement, field/span replacement, trace replay, receiver-only activation interventions, region/count-matched random, greedy, beam, flat PPO and optional hierarchical PPO if scientifically compatible. Equate **query and model-forward budgets**, not simply number of method steps.
6. Define search objective and report **all** separate metrics: faithfulness/rescue, intervention footprint, retained nodes/edges, query cost, wall time, stability, validity, benign utility.
7. Specify model-independent unit tests that verify valid action masks, cache isolation across methods, exact cost ledger, deterministic seeds, stop semantics, path connectivity, edge-status propagation, and input/split guard.
8. Specify immutable outputs, run IDs, expected raw row schemas, hash-verification process, and fail-closed terminal states.
9. Require an actual written reviewer decision (human owner or teammate), timestamp and protocol hash. A code-generated `decision_recorded: true` without review is NOT method freeze.
10. Only after acceptance commit the protocol, reviewer record and runner source; never use QCI-2A1 effect sizes to retrospectively optimize the method.

**Acceptance:** A reviewer could reproduce the exact experiment from an immutable commit; no test/audit leakage; no unresolved placeholder evidence promotion; the study's limitations are explicit.

## CORE-02 — Execute development-only matched search

1. Implement/adapt an idempotent CLI entry point in a dedicated core-owned runner. Required arguments: frozen protocol path, input artifact manifests, output directory, seed, method name, declared budget, model snapshot path, dry-run/preflight mode.
2. Separate **model-free preflight** (schema, hashes, source commit, Python 3.11, memory/disk, dependencies, existing output names, model revision) from model access.
3. Use real measured interventions as evaluator transitions. Synthetic graph acceptance is not enough. Do not use QCI audit cases for tuning or policy selection.
4. Run matched methods on the *same declared development cohort* and compatible candidate set; explicitly log cases ineligible for each operator and the denominator. If methods have different action spaces, define normalization and note the comparison limits.
5. Run random, greedy, beam, receiver-only and full-DCMG variants, then PPO; optional hierarchy only after flat PPO baseline is verified. No method can silently inherit another method's caching or prior evaluated masks.
6. Distinguish total training, validation-model-selection, final evaluation and intervention forward calls. Record actual wall-time separately; query reductions are not equivalent to wall-time reductions.
7. Require actual policy checkpoint export, reload and deterministic inference (for learned methods). Do not assert PPO convergence from a single profitable rollout; retain per-seed learning curves and early-stop behavior.
8. Include matched operator controls: identity, passive, irrelevant position, semantic opposites, random matched-size components, shuffled correct/incorrect donor controls where logically valid.
9. Persist all candidates, rejected candidates, raw logit differences, failure/error rows, budgets, candidate graph hash, model/driver commits, seed, and best-checkpoint selection rationale.
10. Hash-verify the returned archive on the primary laptop before adding it to the project evidence tree. Keep backup before ingestion.

**Acceptance:** Frozen protocol unchanged; comparable methods produce *real* Qwen intervention records and separate search-cost/faithfulness tables; no validation/test use; rejection outcomes still appear.

## CORE-03 — Connected BVP/DCMG validation on development

1. For each proposed path, show the sender intervention changes regenerated mediator content or an explicitly defined mediator statistic **on actual held-constant task input**.
2. Show the relevant mediator field/span intervention changes receiver activation or outcome with a controlled receiver run; do not substitute post-hoc field editing for sender attribution.
3. Show receiver internal intervention changes final outcome while the incoming serialized message hash remains identical.
4. Require end-to-end path coherence tests and matched negative controls. Large individual effects alone cannot establish a connected path.
5. Check that sender and receiver internal candidates are independently supported and that the proposed cross-boundary mediator edge is not merely a textual copying artifact.
6. Label graph edges honestly: supported, rejected, or insufficient. Count both successes and failures. Do not call a compact path globally minimal; one-step local minimality requires testing all eligible single-removals against a frozen threshold.
7. Evaluate message-only/receiver-only explanations on exactly matched cases and cost where possible.

**Acceptance:** Actual evidence-linked graph export contains per-edge provenance, controlled support criteria, and a defensible explanation of which paths remain unverified.

## CORE-04 — Development-only mechanism-guided repair

1. Define **reproducible, executable** candidate interventions at three sites: sender internals, specific message fields/spans, and receiver internals.
2. Evaluate attack effect reduction and separate benign utility on paired cohorts. Identity/non-interference controls do NOT substitute for benign-utility evaluation.
3. Log full query, forward-call, latency and intervention footprint costs. Do not force a single “best” site if multiple are non-dominated.
4. Freeze the selection method and eligible candidate set **before locked validation**. Retain complete raw Pareto frontier and all dominated alternatives.
5. Baselines: no defense, whole-message repair, fixed message field repair, fixed sender intervention, fixed receiver intervention and trace-level replay where available.
6. Repair code must re-run the relevant model when necessary; displaying a patched JSON field without model execution is not a validated security improvement.

**Acceptance:** Comparable measured records and a reproducible Pareto frontier on development, no locked split access, and no fabricated claims of security improvement.

## CORE-05 — Locked validation then once-only test

**Hard stop:** Neither step runs until CORE-01 through CORE-04 are frozen, reviewed, and hash-verified. If a prior split was opened, preserve the history and designate a genuinely new held-out cohort prospectively; do not relabel an opened split as untouched.

1. Independently verify commit hash, freeze hash, model/data hashes, split manifest and absence of unintended tuning.
2. Validation: evaluate the predeclared methods; perform only predeclared selection of candidate intervention/threshold, with full logs.
3. Commit the selected method/parameter record before access to test, recording human signoff.
4. Test: **one authorized execution** of the sealed selected protocol on the locked test identities. No post-test reselection, hyperparameter modification or rerun to improve result. An infrastructure failure must be disclosed and adjudicated, not casually replayed.
5. Preserve raw case-level outcomes and denominator, paired uncertainty, confidence intervals and error categories. With very small test cohorts avoid overinterpreting p-values and precision.
6. Generate a claim ledger: which claim is supported, unsupported or contradicted on held-out data.

**Acceptance:** Raw validation/test artifacts and verifier outputs exist, model/process provenance is intact, no accidental test leaks occurred, and all paper statements can be independently checked.

## CORE-06 — Final report and full-project integration

1. Ingest Friend A benchmark PR and Friend B supporting PR ONLY after CI, code scope and artifact provenance review.
2. Confirm benchmark officialness: official evaluator with disclosed adapter is not equivalent to an unmodified leaderboard result; a TAMAS record-import smoke is not native TAMAS evaluation.
3. Execute `python scripts/audit_phase1_completion.py` and preserve its actual PASS/MISSING/N/A output. Never relax gates to make the audit pass.
4. Run full tests on merged `lm` and relevant real-model reconciliation controls; retain commit SHA.
5. Generate verified tables/plots using `evaluation/final_report.py` and exact existing statistical code. Never manually type plausible results into a report or duplicate another RL paper's numbers.
6. Prepare manuscript sections: problem, threat model, precise novelty, methodology/BVP, baselines, datasets, provenance, results, negatives and limitations. Explain AETHER's synthetic positive-control status, no clinical validity and task-construct caveat.
7. Produce a reproducibility appendix, setup instructions, exact commands, figures and a scientific evidence index. A paper can be prepared without a positive novelty result, but its claims must be downgraded as appropriate.
8. Teach the team the *actual* resulting project, not the original aspirational spec.

**Acceptance:** One evidence-linked report, full gate audit, reproducibility package, final paper draft, and explicit outstanding items if anything cannot be executed.

---

# 4. Daily operating schedule (13–19 November, with no hidden dependencies)

| Date | This core workstream must prioritize | Handoff / blocking rule |
|---|---|---|
| 13 Nov | CORE-00 audit, CORE-01 freeze proposal, model-free tests, branch setup | Publish frozen interface/commit and causal benchmark requirements to `docs/handoffs/core/` |
| 14 Nov | CORE-01 accepted; CORE-02 executable/preflight and first actual development runs | Do not wait for external benchmark code or supporting models |
| 15 Nov | Complete as much real matched search as compute allows; CORE-03 bridge verification | If run is compute-blocked, record BLOCKED and continue independent code/report work |
| 16 Nov | CORE-04 development remediation; review core results and freeze validation specification | No validation/test until protocol gates satisfy |
| 17 Nov | CORE-05 validation and once-only test if authorized; independent evidence verification | Do not treat missing or early test as PASS |
| 18 Nov | Integrate verified companion PRs, run completion audit, generate all tables and paper | Freeze code except documented critical fixes |
| 19 Nov | Final verification, manuscript, demonstration and technical viva | Report unexecuted gates honestly; no emergency fake completion |

This is a **dependency-guided target**, not a guarantee that all experiments or benchmarks will complete on these dates. Scientifically necessary gates override arbitrary daily labels. Past QCI campaigns have used multiple hours of external computation, so run-splitting and compute feasibility must be assessed before committing to the experiment plan.

## 4.1 Time and contention rules

- Your laptop hosts the primary integration and orchestration environment. It does not have to run heavyweight Qwen 1.5B studies locally; preflight must choose a suitable external environment.
- Friends may write/execute isolated tests in their own worktrees without informing you live. They cannot change your active source or your frozen model environment.
- Only one exclusive owner may modify the shared core research method and locked test definitions.
- If an experiment requires more compute than available, log exact block and continue authorized independent tasks; do not quietly change dtype, model or split to fit.
- Do not promise faster experiments merely because agents produce code quickly.

---

# 5. Async contract: every team member follows this without meetings

## 5.1 Daily asynchronous check-in (once per day; optional extra on a blocker)

Each member posts one file under their own `docs/handoffs/<role>/DAILY_YYYY-MM-DD.md`, or a PR comment if their branch cannot yet merge:

```yaml
member: core
branch: phase1/core-nov19
base_commit: 00846b020b685dfa3ab89bce2c5227d2810c9d1e
head_commit: "<actual SHA>"
status: IN_PROGRESS   # READY_FOR_REVIEW | BLOCKED | VERIFIED | FAILED
completed:
  - "<concrete executed action>"
files_changed:
  - "<exact path>"
tests:
  - command: "<real command>"
    result: "<real result>"
artifacts:
  - "<actual location plus SHA256>"
blockers:
  - owner_needed: "<person or NONE>"
    question: "<single actionable question>"
next_action: "<bounded task>"
needs_reply_before_continuing: false
```

The above is a reporting *example*; do not commit filled-in assertions that did not happen.

## 5.2 Interface-change request

If a teammate needs edits outside ownership, they write one `BLOCKED_SHARED_INTERFACE.md` with: exact current interface, sample input/output, error trace, desired minimal change, own attempted adapter, affected tests, and why a local wrapper cannot solve it. Continue independent work. The core integrator reviews this request at the next daily merge window and either publishes a compatible change or rejects it with an alternative.

## 5.3 PR acceptance checklist

- PR has a bounded task, source SHA, branch, exact changed files and human-readable description.
- No edits outside its exclusive path ownership unless reviewed.
- No shared `contracts/` or frozen config changed silently.
- `git diff --check` clean; module-specific tests and relevant regression suite pass.
- Historical results not overwritten or reclassified.
- No model weights, activation archives, API keys, restricted raw benchmark datasets or private health data committed.
- Benchmark or experimental claims have actual raw artifacts, officialness/source labeling and hashes.
- Code has explicit errors, deterministic seeds, no mock/real silent fallback.
- Reproducible command and environment are documented.

## 5.4 Merge checklist for core owner

1. Fetch all branches; inspect PR diff against `lm`, not only teammate prose.
2. Check affected paths and semantic dependencies; confirm README-style references are not accidentally stale.
3. Verify test commands in an isolated environment; if a benchmark is unavailable, mark the runtime result UNVERIFIED rather than pass.
4. Merge compatible PR; save merge commit and any new dependency lock changes.
5. Run combined tests, then targeted scientific artifact verification.
6. Rebase or merge own core branch onto updated `lm` **only after a clean checkpoint** and review of conflicts. Never force-push retained scientific evidence.
7. Record integration outcome and residual blockers in `docs/handoffs/core/`.

---

# 6. Rigorous tests required for this workstream

At minimum, implement/run relevant tests for:

- Non-interference of passive hooks and identity patching.
- Exact token/head mapping, including `pre_o_proj` semantics.
- Patch once-only application and cleanup on errors.
- Sender intervention *regenerates* mediator; receiver intervention preserves mediator hash.
- Same-decision, opposite-decision, position, donor-identity, shuffled-donor controls.
- Signed faithfulness/recovery (including negative, >1 and zero-gap edge cases).
- Graph type safety and separation of hypothesized vs intervention-supported edges.
- Candidate graph and split manifest hashing.
- Search action legality, stop behavior, graph connectivity, budget ledger and separate caches.
- PPO artifact export/reload, invalid-action masks, reward accounting, seed reproducibility, termination reasons.
- Pareto: no use of test data for selector training, no forced unique repair site, correct dominance tests.
- Official benchmark imports do not masquerade as core Qwen evidence.
- One-time test lock; test access counters cannot be reset to hide earlier use.
- Final report refuses unsupported or missing required evidence and preserves missing-gate truth.

**Baseline commands (adapt to actual platform and dependencies):**

```powershell
python --version
python -m pytest tests/unit/ -q
python -m pytest tests/integration/ -q
python -m pytest tests/regression/ -q
python -m experiments.phase1.single_agent_circuit_smoke
python -m experiments.phase1.cross_agent_smoke
python -m experiments.phase1.end_to_end_smoke
python scripts/audit_phase1_completion.py
```

Last command may exit nonzero while gates are missing. Distinguish expected noncompletion from code crash.

---

# 7. Study obligation for the owner (daily, in parallel with experiments)

This manual is also a **learn-the-project contract**. You are not allowed to treat Codex as an oracle whose run summaries you cannot explain. Each day produce one short note in `docs/handoffs/core/STUDY_DAY_YYYY-MM-DD.md` with:

1. A clean/attacked/rescued case traced *line by line* from tool JSON to sender generation, `MediatorMessage`, receiver input, logits and label.
2. One model architecture detail (attention output vs `pre_o_proj` head; why a hook is safe).
3. One causal concept (intervention vs correlation, bridge identification, donor control, confound).
4. One RL concept (MDP state, action space, reward, mask, PPO loss, search budget, convergence evidence).
5. One experiment from its actual raw artifact (cohort, split, seed, result and limit).
6. One viva question you cannot yet answer, then inspect source to resolve it.

Minimum mastery by 19 November: explain the trust-failure construct, why the QCI-1 0/12 result remains negative, what QCI-2 4/12 does support, whether a connected bridge has been established, every baseline, search state/actions/reward, matched-budget fairness, ASR eligibility, benign utility, Pareto selection, locked test protocol, benchmark officialness and reproducibility. Never memorize unsupported claims.

---

# 8. Explicit stop / escalation conditions

**Stop and report, do not repair by concealment, if:**

- QCI-2 retained hash/model snapshot doesn't match.
- Frozen candidate set, threshold, split or protocol changed accidentally.
- Validation/test read without authorization.
- Source code generates surrogate/mock/placeholder causal evidence in a final output.
- No comparable full DCMG effect exists on held-out data.
- A purported sender→message edge changes only the output code but not actual regenerated mediator under the required criterion.
- A benchmark or dependent study tries to overwrite historical artifacts or reclassify an adapter smoke as official.
- An optimization requires changing model/dtype/seed or using test labels after looking at results.
- A software fix changes scientific semantics and lacks a new prospective protocol and reviewed requalification.

Any such failure is logged with reproducible error, preserved artifact, severity, scientific impact and next permissible action. **A partially evidenced negative-result paper is preferable to a fabricated complete paper.**

---

# 9. Final deliverables and done definition

By the final checkpoint, produce (where honestly achieved):

- Immutable `method_freeze_review` and its reviewer decision.
- Executed, retained matched search results for random, greedy, beam, receiver-only, full DCMG and PPO under declared budgets.
- Verified bridge/path-specific intervention records (with negative controls and explicit support status).
- Executed multi-objective remediation comparison and Pareto frontier.
- Authorized validation and once-only test with clear statistical denominators and provenance.
- Integrated verified external benchmarks and supporting-model experiment artifacts from other branches.
- Final evidence-gated report, full Phase 1 completion-audit output and reproducible paper tables/figures.
- A paper draft distinguishing confirmed contributions, unconfirmed hypotheses, synthetic controls, external benchmarks and any failed results.
- A complete, repository-grounded study guide and viva preparation for the four teammates.

**Definition of done:** a required gate passes only when the existing audit's declared evidence and actual scientific acceptance conditions are met. `ready`, `implemented`, `runner prepared`, `smoke passed`, `fixture replay`, or `Codex says complete` are not substitutes. The target is all required gates by 19 November, but no agent may certify an unexecuted gate.

---

# 10. Core Codex execution loop — repeat for every bounded task

1. Read this manual and the current `AGENTS.md`, `PROJECT_STATE.md`, `TASK.md`, frozen sources, and current HEAD.
2. State the bounded task and verified prerequisites in `docs/handoffs/core/`.
3. Audit existing functions and acceptance tests; prefer surgical additions over rewrites.
4. Add a failing model-independent test when feasible.
5. Implement the smallest compatible change under owned paths.
6. Run tests; ensure no tests implicitly access locked splits or download a model.
7. Freeze configuration and obtain explicit review before any evidence-bearing model run.
8. Execute in qualified environment; preserve full raw records and error denominators.
9. Independently verify hashes/artifacts; commit only appropriate small scientific metadata and exact code/config versions.
10. Push branch and append an asynchronous status handoff.
11. Explain precisely what is now *implemented*, *tested*, *empirically supported*, and *still unknown*.
12. Move to the next dependency only after its necessary acceptance evidence exists.

**Do not stop after generating a plan if the code task is authorized and runnable. Do not skip a prerequisite because the deadline is near.**
