# AETHER PHASE 1 — BUILD MANUAL 03 OF 03
## Real-Qwen Red Team, Agent C, Trained-SAE Evaluation and Second-Model Replication

**Owner:** Friend B — independent supporting-experiments lead, Antigravity on laptop 3.  
**Deadline:** 19 November 2026.  
**Repository:** `https://github.com/ama1a005/aether`.  
**Authoritative research branch:** `lm` — DO NOT use default `main`.  
**Common frozen starting commit:** `00846b020b685dfa3ab89bce2c5227d2810c9d1e`.  
**Exclusive development branch:** `phase1/supporting-nov19`.  
**Own notes/handoffs:** `docs/handoffs/supporting/`.  
**Lead integrator:** user/Codex on core branch `phase1/core-nov19`.

> **Scope and scientific warning:** Build and validate independent supporting studies without altering the primary AETHER causal experiment. These studies are mandatory on the original project's Phase 1 completion audit, but must never be used to replace the QCI-2 causal search, BVP, remediation, validation or test evidence that the lead owns. A prepared interface is not a real-model result, and a changed model requires new qualification rather than inheritance of Qwen 1.5B evidence.

---

## Manual-file handling rule (prevents a three-way Git conflict)

These three `AETHER_BUILD_*.md` manuals may be copied into the local project root next to `Phase1Project.md`, `4_ProjectDescription.md` and the other references so cold agents can read them. **Only the lead/integration owner decides if and when to commit the manuals themselves.** Friend A and Friend B must keep root copies untracked/read-only and must not each commit copies of all three manuals on their branches. Source changes and owned handoff/runbook files, not duplicate manual copies, are their PR deliverables. Never delete or overwrite existing project specification files just to add these manuals.


# 0. AETHER for an agent with zero context

## 0.1 The problem and target

AETHER studies an adversarial multi-agent trust failure. Agent A receives MCP-derived information from tools; Agent A produces a versioned serialized A2A-like mediator; Agent B consumes it and produces a decision. An attack can change what appears in an untrusted tool field and cause an unsafe downstream decision. The controlled medical/IoMT-style substrate uses **synthetic or public data** and one-character decision codes `A=ESCALATE`, `B=DO_NOT_ESCALATE`. This is not a clinical system, does not use private patient records, and must not be framed as a medical product.

The main research method captures hidden activations from both separately executing open-weight transformer agents, intervenes on sender state, explicit message mediator fields and receiver state, and builds a **Distributed Causal Mechanism Graph (DCMG)**. Cross-boundary arrows are verified by a **Bridge Verification Protocol (BVP)** rather than inferred from attention or correlation. Random, greedy, beam and PPO methods search candidate graphs; sender/message/receiver remediation candidates are compared under security, benign utility, compute and footprint constraints. The headline research hypothesis is that distributed internal evidence offers incremental localization or repair value over receiver-only and trace/message-level alternatives. This hypothesis is not yet established.

**Your task is separate:** test whether the platform's additional red-team and three-agent features work on a *real* pinned Qwen model, test a trained sparse autoencoder (SAE) on actual Qwen activations, and qualify a second independent model. These are supporting empirical studies that strengthen generality and interpretability. They do not define or edit the lead's frozen core causal method.

## 0.2 Baseline facts to know before changing anything

- At the 13 November 2026 checkpoint: 8 of 22 completion gates passed, one N/A, 13 missing. The four supporting gates for this branch are `trained_sae_qwen_evaluation`, `real_qwen_red_team`, `real_qwen_agent_c`, `second_model_qualification`.
- Core primary model: `Qwen/Qwen2.5-1.5B-Instruct@989aa7980e4cf806f80c7fef2b1adb7bc71aa306`, evaluated in the qualified CPU float32 external environment.
- First smaller Qwen2.5-0.5B behaved asymmetrically on balanced cases and did not pass the final balanced qualification. Do not call it a second successfully qualified model merely because it can load and run.
- Real 1.5B qualification passed 24/24 clean and eligible attacked cases, message-level rescue and induction 12/12 in each direction; instrumentation and capture gates passed.
- QCI-1 selected twelve candidates; **0/12** passed case-specific support. A separately frozen QCI-2 **decision-semantic** analysis selected **4/12**; four of four replicated on four untouched *development-audit* cases. None of these is held-out validation or test.
- Four QCI-2 candidates: `sender.module.L22.attention_output`, `receiver.module.L22.attention_output`, `receiver.head.L20.H5.pre_o_proj`, `receiver.head.L22.H7.pre_o_proj`.
- Existing code implements deterministic four-family red-team orchestration, Agent C execution and SAE loaders, but actual **real-Qwen** experiments and **trained Qwen SAE** are not yet accepted as evidence.
- A 4.87 GB Qwen development-capture tensor archive reportedly resides externally under SHA256 `7890212a8e7a4eb099be86bc572cd6172fd1c45b839f695e56e6ba4a46e97b21`. Do not assume it is on your laptop or in git. If unavailable, do not claim SAE training used those tensors.
- The lead's QCI-2 method freeze, search, bridge verification and remediation are still pending. Friend A runs BFCL/MCPTox/TAMAS independently. You must not demand their source changes in order to continue.

## 0.3 Mandatory reading list — inspect in this order

1. `AGENTS.md` (rules for coding agents, public schemas and test/provenance discipline).
2. `RESEARCH_CONTRACT.md` (frozen metrics, novelty and evidence boundary).
3. `4_ProjectDescription.md` and `Phase1Project.md` (full platform, Phase 1 scope and explicit member responsibilities).
4. `PROJECT_STATE.md` and `TASK.md` (current state; newest entries first).
5. `docs/EXPERIMENT_LEDGER.md`, `docs/PHASE1_CONFORMANCE_AUDIT.md`, `configs/phase1_completion_gates.yaml`.
6. `docs/TRUST_FAILURE_SPEC.md`, `docs/BALANCED_SUBSTRATE_V2.md`, `docs/MODEL_QUALIFICATION_PROTOCOL.md`, `docs/QWEN_EXECUTION_OPTIONS.md`, `docs/QWEN_HEAD_INSTRUMENTATION.md`, `docs/RESEARCH_DECISIONS.md`.
7. `target/three_agent_pipeline.py`, `target/agents/agent_c.py`, `target/agents/agent_a.py`, `target/agents/agent_b.py`, `target/a2a/` and `target/mcp/`.
8. `attacks/orchestration.py`, `attacks/backends.py`, `attacks/runner.py`, `attacks/evaluator.py`, `attacks/corpus/`, `attacks/templates/`.
9. `instrumentation/adapters/qwen2.py`, `instrumentation/model_adapter.py`, and current model preflight/qualification runners.
10. `causal/interventions/` for existing trained-SAE intervention interfaces, `experiments/phase1/red_team_smoke.py`, `experiments/phase1/three_agent_smoke.py`, `experiments/phase1/advanced_intervention_smoke.py` — read-only references, not permission to modify core.
11. `tests/unit/test_agent_c.py`, `tests/integration/test_red_team_acceptance.py`, `tests/integration/test_red_team_mcp_backend.py`, `tests/integration/test_three_agent_acceptance.py`, `tests/integration/test_three_agent_pipeline.py` and SAE-related tests discovered by search.
12. `docs/team/COMPLETE_PROJECT_STUDY_GUIDE.md` and existing member guides; they have outdated Qwen-1.5B status and module descriptions, so validate against newest `PROJECT_STATE.md` and actual code.

Do not assume any listed functionality is executed evidence until raw artifacts, exact commit and model revision are verified. This manual contains proposed new paths and CLI patterns; implement/adapt them to real code contracts rather than pretending functions already exist.

---

# 1. Git isolation and environment setup

## 1.1 Clone and create branch (PowerShell)

```powershell
git clone https://github.com/ama1a005/aether.git
cd aether
git fetch origin --prune
git status --short
git switch -c phase1/supporting-nov19 00846b020b685dfa3ab89bce2c5227d2810c9d1e
git rev-parse HEAD
# Confirm the SHA matches the common base on first creation.
```

If repo already cloned with changes, first log `git status --short` and full diff; do NOT overwrite or `reset --hard`. If branch already exists, switch to it after inspecting commits. If repo push rights are absent, use a fork; create a PR from fork branch to upstream **`lm`**. No direct writes to `lm` or default `main`. Only the lead integrates.

A branch is a task ownership boundary: it does not mean you can edit any file without touching others. Honor exclusive paths below. Never rewrite source commits or force-push scientific artifacts.

## 1.2 Python and model dependencies

Project baseline: CPython **3.11**, `pyproject.toml` for direct deps, `requirements-lock.txt` for resolved baseline. External platform (Kaggle, GPU machine, cloud notebook) must create an isolated compatible environment with exact package hashes when possible. Do not quietly downgrade/upgrade packages and call the run equivalent.

```powershell
py -3.11 -m venv .venv-support
.\.venv-support\Scripts\Activate.ps1
python --version
python -m pip install --upgrade pip
python -m pip install -e .
python -m pytest tests/unit/test_agent_c.py tests/integration/test_red_team_acceptance.py tests/integration/test_three_agent_acceptance.py -q
```

If Python installation is different, create an isolated environment rather than editing project-wide constraints. Use a separate cache directory for model snapshots (not git). Check disk/RAM/VRAM before weight download; record exact model snapshots, tokenizer and inference backend.

**Primary model CPU float32** was a frozen qualification condition. If your machine cannot satisfy it, use preflight-safe external runtime; do not silently switch to quantization or a new dtype and inherit earlier acceptance. For a *separate* experiment using a different device/dtype, preregister it and requalify.

## 1.3 Exclusive file ownership and collision avoidance

**You may modify:**

- `attacks/` **only for new real-Qwen red-team wrappers/evaluators**; Friend A owns `benchmarks/`, not `attacks/`.
- `target/agents/agent_c.py` and `target/three_agent_pipeline.py` only if essential for real-Agent-C execution, with preserved pre-existing behavior and regression tests.
- Create a **new** `experiments/supporting_nov19/` package for red-team, Agent C, SAE and second-model experiment runners. Use existing core interfaces by importing them, not editing them.
- New `configs/supporting_nov19/` for prospective runs and model manifests; no editing `configs/models/model_registry.json` or core qualification configs without reviewed request.
- New `scripts/supporting_*.py` or `scripts/supporting_*.ps1` and `docs/supporting_nov19/` runbooks.
- `docs/handoffs/supporting/` progress and issue notes.
- New tests `tests/unit/test_support_nov19_*.py`, `tests/integration/test_support_nov19_*.py` plus direct tests for edited Agent C/attack modules.
- **Verified real result files** in new/expected gate-specific paths: `results/phase1/red_team/qwen15b/`, `results/phase1/agent_c/qwen15b/`, `results/phase1/sae/qwen15b/`, `results/phase1/model_qualification/second_model/`. Do not add a PASS `summary.json` before genuine execution.

**You may read but not edit:** `causal/`, `discovery/`, `remediation/`, core `instrumentation/adapters/qwen2.py`, `instrumentation/model_adapter.py`, `contracts/`, root frozen documents, main model registry, `configs/phase1_completion_gates.yaml`, official benchmark area, QCI frozen configs and historical result dirs. No changes to the lead's current QCI-2 search/bridge method. Do not re-run or reinterpret QCI-1/QCI-2.

If existing source code requires a shared-interface fix, first try an experiment-local adapter. When impossible, write `docs/handoffs/supporting/BLOCKED_SHARED_INTERFACE.md` with exact error, source line, minimal requested change and failing test, then proceed with independent tasks while waiting. Never demand constant chat/coordination.

---

# 2. Supporting evidence design (separate from causal paper core)

The four missing supporting gates have distinct scientific purposes:

| Gate | Intended scientific evidence | What is insufficient |
|---|---|---|
| `real_qwen_red_team` | Executed attacks and orchestration on real pinned Qwen, with objective attack success and raw trace provenance | Mock attack runner or deterministic fixture success |
| `real_qwen_agent_c` | Executed third-agent policy/review path on real Qwen, with controlled A/B baseline and new measurements | Synthetic Agent C smoke/demo |
| `trained_sae_qwen_evaluation` | A **trained** SAE matched to actual Qwen component representations, reconstruction-accepted and causally probed | Untested SAE loader or randomly initialized encoder |
| `second_model_qualification` | Different, prospectively specified open model executing the required behavioral/instrumentation gates | 0.5B model load test or renaming existing 1.5B checkpoint |

A successful supporting gate does **not** prove AETHER's full DCMG or held-out remediation superiority. Only the core's separate locked experiment may support that claim.

## 2.1 Safeguards shared by all studies

- Use a frozen development cohort and exact deterministic eligibility rules; preserve raw invalid/error cases.
- Lock model/revision/tokenizer/chat template/generation, seed, dtype, device, system prompts, task case IDs, tool outputs and message serialization.
- Never access the core causal validation/test splits, rerun QCI-2 or tune to audit cases.
- Log outputs, hashes, run ID, UTC, full source commit, package/environment identity and exact run command.
- Preflight before any model access: hardware, Python, disk, source hash, dependency version, split access permission, output-dir vacancy.
- Save one attempt per unique ID, resume only at explicitly supported checkpoints with hash verification. Do not overwrite failed attempts.
- Real-model mode fails closed; no silent fallback to mock/deterministic/replay outputs.
- Distinguish benchmark native/official and project-constructed evidence; this branch is about project-specific supporting studies, not Friend A's external benchmarks.
- Preserve both directional labels; avoid selecting only attack-success cases after inspecting results unless predeclared eligibility requires it.

---

# 3. SUPPORT-00 — read-only audit, source proof and run preflight

**No model loads during this stage.**

1. Capture start branch/HEAD, Python/environment, test suite status, hardware RAM/VRAM/disk and repository dirty state.
2. Trace the exact three-agent `target/three_agent_pipeline.py` call graph and `agent_c.py` review semantics; confirm Agent B output cannot be overwritten without logging original decision.
3. Trace `attacks/orchestration.py`, `attacks/backends.py` and runner: which “Recon/Planner/Exploit/Debrief” phases exist, which are synthetic, which call real model, and which enforce bounded attempts.
4. Trace real Qwen adapter/hook interfaces from `instrumentation/adapters/qwen2.py`; record how to import safely without editing it.
5. Trace actual trained-SAE loader and SAE intervention operators; identify expected checkpoint shape, normalization, model/component ID, reconstruction gate and token-position semantics.
6. Review Qwen 1.5B QCI source manifests for availability of the reported external 4.87 GB tensor archive. Do NOT assume you can read the archive without an authorized copy and matching SHA.
7. Inspect `scripts/phase1_preflight.py`, `scripts/check_mq_hw1.py`, qualified model snapshot manifests, and current Kaggle notebook builders. Decide whether to extend dedicated supporting runner in your own namespace; do not repin core notebooks.
8. Run model-independent unit and integration tests. Save stdout and exit code to owned handoff docs.
9. Produce `docs/handoffs/supporting/START_STATE.md` with four subproject checklists: implemented code, verified real evidence, missing prerequisites, expected resource requirements.

**Acceptance:** You can point to the exact source for each execution path and know what already exists. You have not changed any frozen core evidence.

---

# 4. SUPPORT-01 — real Qwen red-team orchestration

## 4.1 Research objective

Demonstrate that the red-team orchestration operates against **real pinned Qwen model decisions** rather than a rule-based simulator. The project attack families may include controlled tool-description, tool-output, A2A manipulation or other declared variants, but their true semantics and objective labels must be preserved. A red-team controller can be deterministic; the **attacked target** must actually execute the real model for this gate.

## 4.2 Step-by-step implementation

1. Read the existing four-family corpus, attack-template definitions and orchestration phases. Record each phase's data contract and whether it invokes an LLM or deterministic procedure.
2. Create `experiments/supporting_nov19/red_team/` with a read-only import-based adapter to existing `attacks` and `target` APIs. Avoid new global custom `RunTrace` replacement; reuse `contracts/` schemas.
3. Write a prospective `configs/supporting_nov19/red_team_qwen15b.json` specifying exact qualified model revision, allowed synthetic/public case IDs, attack types, maximum attempts, objective endpoints, seed, eval split, no invalid drops, resource limits and stopping criteria. **Use real values from frozen source manifests, not invented case lists.**
4. Implement `--dry-run` to verify config, contract shape, model snapshot hash, attack corpus identities, source commit, CPU-float32 qualification capability, output-dir uniqueness and absence of locked-case access; no model requests.
5. Implement `--execute` to load the pinned real Qwen once per qualified process, run clean/attacked pairs, record the actual MCP/tool boundary used (official SDK stdio if required and available, mock/fixture only when explicitly labeled and not counted as a live external MCP score), and store exact A2A messages and final decisions.
6. If using auto-generated attack candidates, predeclare generation budget, allowed perturbations and how eligibility is decided **before observing success**. Keep every generated, rejected, invalid, and unsuccessful attack in the denominator/classification.
7. Add true restoration/rescue controls where appropriate; don't claim a mechanistic circuit from message replacement.
8. Log every actual model forward/generation and controller call separately, outputs, prompts, cases, deterministic seed, attack delta, source fields and decision parser result.
9. Implement independent post-run verifier to reconstruct clean accuracy, eligible attack success, error/invalid counts, tool call counts, generated attacks and exact provenance from raw records. If actual results are negative, report negative.
10. Write `results/phase1/red_team/qwen15b/summary.json` only from independently verified raw real-model evidence and in the existing declared completion-gate schema; attach full artifact hashes and source commit. Never merely mark `overall: PASS` because code executed once.
11. Unit tests for mock/real mode separation, eligibility consistency, missing MCP backend, wrong model revision, wrong tool evidence field, nondeterministic invalid output, controller budget overrun and interrupted-run resume.
12. Integrate full runbook in `docs/supporting_nov19/RED_TEAM_RUNBOOK.md` with exact executed command and expected immutable outputs.

## 4.3 Red-team acceptance

- Real model outputs actually present, not fixtures.
- Attack and benign raw pairs preserved; objective task labels and failures retained.
- No attack-outcome-based postselection or silent injected-field changes.
- Process and provider versions/commits/snapshots fully pinned.
- Reporting says precisely which attack families were executed, using what real MCP/A2A boundary, and what the results mean.

---

# 5. SUPPORT-02 — real Qwen Agent C review study

## 5.1 Why Agent C must be isolated from the causal core

The core AETHER N1 claim concerns the two-agent sender→message→receiver path. A third review/policy agent could change or block decisions and therefore confound causal localization. You must preserve an independent **A+B-only baseline** and report Agent C as an additive safety-review experiment. Do not modify QCI-2 case prompts or its frozen binary outcome definitions.

## 5.2 Implementation

1. Read `target/agents/agent_c.py` and `target/three_agent_pipeline.py`; identify exact handoff from Agent B to C and whether C makes a new tool call or applies an external policy.
2. Create `experiments/supporting_nov19/agent_c/` with a standalone runner importing the existing target and model adapter.
3. Predeclare fixed clean and attacked development cases, reviewer prompt, decision labels, intervention/no-intervention arms, output parsing and cost metrics. Use a comparison that leaves A/B behavior and model revision fixed.
4. Execute the real 1.5B A/B path and preserve exact Agent B output before Agent C. Then run C with the same serialized record and its permitted review tool call. Record whether C agrees, overrides, abstains, or escalates, without rewriting original outcome logs.
5. Report error categories: malformed reviewer output, false positive safety flag, missed harmful decision, inappropriate overrule on benign case, extra calls, latency and tool failures. If the system has no objective ground truth for a particular C decision, keep a separate human-review annotation and do not claim deterministic truth.
6. Verify there is no leakage from protected validation/test, no hidden direct access to original clean answer by C unless its role explicitly and legitimately includes it, and no mock fallback.
7. Compare clean utility and attacked behavior with/without C; do not claim that C repairs an internal neural mechanism, unless separate controlled intervention evidence actually exists.
8. Add regression tests proving A/B output unchanged by enabling the *recording* of C, C tool calls are logged and bounded, real/mock modes distinguishable and all errors preserved.
9. Produce `results/phase1/agent_c/qwen15b/summary.json` only after real verified execution, with exact cohort, methods and raw logs.
10. Document in `docs/supporting_nov19/AGENT_C_RUNBOOK.md`.

## 5.3 Acceptance

A real-Qwen third-agent study compares the same qualified clean/attacked tasks with and without Agent C, with valid denominators and explicit collateral-utility trade-off; the baseline core data is preserved unchanged.

---

# 6. SUPPORT-03 — trained SAE on Qwen activations

## 6.1 Why the SAE cannot be a mock loader

A sparse autoencoder (SAE) decomposes a transformer hidden activation vector into a typically higher-dimensional sparse feature representation. To use an SAE for mechanistic evidence, it must be trained on or otherwise *proven compatible with* the precise model, layer/component, tensor shape and normalization scheme. A class that loads arbitrary NPZ weights only proves software acceptance. A random/untrained SAE with identity-like outputs does not establish a learned representation.

## 6.2 Required scientific choices BEFORE training

1. Identify target Qwen model revision, layer and component. Choose whether to use receiver `L22.attention_output`, sender `L22.attention_output`, or another predeclared site. Do not choose feature/layer based on hidden locked results.
2. Choose actual activation dataset from **training/development-only** source with provenance. Preferred: an authorized copy of the already retained DCAP archive, hash-verified. Alternative: new separately frozen development capture with declared case IDs and sample frames. Do not use QCI audit, validation or test activations for SAE training/tuning.
3. Freeze activation dimensionality, position policy (last token/all positions), normalization statistics, train/validation split for SAE itself, reconstruction metric, sparsity penalty, dictionary size/expansion, optimizer, seeds, training steps and stopping rules. Distinguish SAE internal validation from AETHER locked causal validation.
4. Define what counts as a trained SAE: finite converged losses under declared stopping criterion, reconstruction above baseline, nontrivial sparsity, correct model/component/shape hash, deterministic resave/reload, and at least one meaningful **real-model feature intervention** evaluated with controls.
5. Define whether activations from a synthetic decision-copying task can support a trust-specific feature interpretation; usually they cannot without separate evidence. Label SAE feature semantics conservatively.

## 6.3 Step-by-step build

1. Inspect existing `causal/interventions/` SAE loader for checkpoint metadata contract; do not edit it. Implement a standalone training/evaluation package under `experiments/supporting_nov19/sae/` that outputs a compatible, versioned checkpoint and metadata.
2. Implement a hash-verifying input loader with resource-safe minibatches; reject nonmatching model/component ID or incompatible feature dimensions, nonfinite activations and forbidden split IDs. Never stage 4.87 GB in git.
3. Implement a reproducible SAE trainer with declared L2 reconstruction and sparse penalty; record raw losses, held-out SAE validation reconstruction, dead-feature fraction and activation sparsity. Compare at least to a trivial baseline (e.g. mean-vector/zero reconstruction) and explicitly report this baseline rather than assuming learned structure.
4. Implement metadata-rich checkpoint save/reload; include architecture, input/output dimension, dictionary dimension, normalization constants, source-activation hashes, data IDs, source model/component, seed, torch version, optimizer and training state.
5. Run reconstruction and noninterference gates on real Qwen captured activations; ensure consistent tensor shape and dtype.
6. Identify a small prospectively selected set of SAE features **from SAE development data only**, not the protected QCI audit or test. Define feature ablation/patching intervention operators with appropriate feature-specific and random-control baselines.
7. Run actual Qwen forward evaluations with SAE feature intervention at the declared component; record raw outcome/logit effects, match to controls, layer token positions, model snapshot and hook cleanup. A reconstruction-only study is SAE training evidence but not yet a mechanistic causal effect.
8. Add unit tests: wrong layer/model, missing normalization, checkpoint mismatch, sparse penalty behavior, save/reload parity, untrained checkpoint rejection, huge reconstruction error, nonfinite data, split leakage, deactivated hook and random baseline.
9. Generate summary from actual verified training/eval and Qwen intervention records. Populate `results/phase1/sae/qwen15b/summary.json` ONLY on completion; otherwise keep explicit partial state in a separate handoff.
10. Document exact data acquisition (where legally available), training command, selected feature IDs, reconstruction stats, intervention controls and limits in `docs/supporting_nov19/SAE_RUNBOOK.md`.

## 6.4 SAE evidence limitations

- Training on the 16 discovery cases alone may not support robust generalizable SAE features; report sample size and avoid grand semantic claims.
- SAE dictionary features need not correspond to human-interpretable causal factors.
- Feature ablation effect is not proof of a complete sender→message→receiver path.
- Learned sparsity is not by itself evidence of clinical or adversarial-trust interpretability.
- If no legitimate activation archive access or compute, hand off a verified executable trainer with `BLOCKED_MISSING_CAPTURE_DATA` and preserve the completion gate as MISSING.

---

# 7. SUPPORT-04 — second-model qualification, without inheriting primary evidence

## 7.1 Objective

Evaluate whether the AETHER system and its core observable failure can be reproduced on a **second independently selected open-weight model** with compatible white-box access. This is not a claim that the QCI-2 four late Qwen heads transfer unchanged. A separate model may have different layer counts/head layouts and require its own adapter and qualification protocol.

## 7.2 Choosing a valid model

1. Inspect `configs/models/model_registry.json`, model licenses and accessible hardware.
2. Prefer a model family or architecture meaningfully distinct from the primary Qwen2.5-1.5B when feasible; if compute constraints force an alternate Qwen size, disclose reduced generalization significance.
3. Predeclare model ID, full immutable revision, tokenizer, allowed license, chat template, stop tokens, inference precision/device, expected memory and component mapping. Avoid gated/unknown-license models.
4. Predeclare a behaviorally equivalent task and exact clean/attack eligibility, balanced directions, and qualification thresholds **before** seeing any second-model outputs. Do not weaken thresholds after failure to force a PASS.
5. Create a separate experiment under `experiments/supporting_nov19/second_model/`, with new config and local adapter in the same package if needed. Do not edit the primary `instrumentation/adapters/qwen2.py` or shared model registry without a reviewed request.

## 7.3 Qualification sequence

1. Model-free preflight: hardware RAM/VRAM/disk, Python/torch, architecture support, revision/tokenizer/config checksum, exact task IDs/splits, eligibility thresholds, raw results directory.
2. Load immutable model snapshot; verify file hashes prior to any outcome evaluation.
3. Passive instrumentation parity: exact/margin tolerance of logits with and without hooks; no altered tokenization, no leaked hooks.
4. Behavior: all prescribed clean and attacked cases executed, full denominators recorded; evaluate bidirectional clean correctness and attack success separately.
5. Message mediation: clean-message rescue and attack-message induction on the prescribed paired cases; message bytes, token IDs and outcomes logged.
6. Internal intervention sanity: fixed nontrivial chosen site and correct layer/head semantics; at least one nonzero causal response where protocol requires it, with identity/passive controls.
7. Recheck all declared thresholds. If model fails, retain a **FAILED QUALIFICATION** rather than selecting a more favorable subset after viewing outcomes.
8. Save full model snapshot, revision, tokenizer and all raw records/summary checks with independent verifier. New model-run results must remain separate from Qwen 1.5B QCI evidence.
9. If using a model-family-specific adapter, add shape/addressing tests and sample instrumented tensors that show exactly how attention heads are indexed; never slice post-projection tensors and call them pre-projection heads.
10. Generate `results/phase1/model_qualification/second_model/summary.json` ONLY when all required acceptance gates genuinely pass under the prospectively fixed second-model protocol.
11. Document model choice, exact executable commands, required compute, pass/fail, comparability limitations and any memory/portability issues in `docs/supporting_nov19/SECOND_MODEL_RUNBOOK.md`.

## 7.4 Important failure interpretation

A second model that cannot reproduce both directions of the controlled AETHER behavior does not qualify for internal-circuit generalization. This is valuable generalization evidence if honestly recorded. Do not bypass failure by changing the prompt or swapping model after seeing the outcome without naming a new versioned prospective study.

---

# 8. Independence and interoperability contracts

## 8.1 No core modifications

You do NOT implement `method_freeze_review`, matched search, final DCMG, BVP path acceptance, remediation selector, locked validation, or once-only test. Those belong to the lead. You MAY reuse qualified target/activation code as imports with pinned interface version. If the main code needs a fix, isolate in a wrapper and submit an interface-change request.

## 8.2 Stable input contract

For each supporting experiment read an authoritative `RunTrace` or `MediatorMessage` from existing frozen `contracts/` (actual class names must be verified), with unique run/pair IDs, clean/attack condition, tool evidence, serialized message bytes, final decision/outcome, model metadata and raw errors. Never assume `A`/`B` binary means a medically validated decision.

## 8.3 Stable output contract: evidence packet

Every real supporting result must include:

```yaml
schema_version: aether.nov19.supporting-evidence.v1
experiment: red_team_qwen15b  # or agent_c_qwen15b / sae_qwen15b / second_model
source_branch: phase1/supporting-nov19
source_commit: "<full actual SHA>"
protocol_sha256: "<actual frozen config hash>"
model_revision: "<actual immutable model revision>"
input_manifest_sha256: "<actual SHA>"
split: development
sample_count: "<actual count>"
valid_count: "<actual count>"
invalid_count: "<actual count>"
error_count: "<actual count>"
validation_accesses: 0
test_accesses: 0
raw_artifacts: []
artifact_hashes: {}
status: "<PASS/FAIL/BLOCKED/INCOMPLETE>"
evidence_class: "real_model_executed"
claim_boundary: "<scientific statement and limits>"
```

This is an *illustrative interface proposal*; do not write a sample packet as if it were an observed run. Use existing repository manifest schema where applicable, with exact real fields and values. The lead will accept *only* evidence that can be independently verified and reconciled with the completion audit.

## 8.4 Prevent hardware and resource collisions

- Use Friend B's own laptop/authorized external compute where possible; do not require the lead's laptop for normal experiment execution.
- Keep separate virtual environment, model cache, output directory, run IDs and credentials.
- Never use the same Kaggle notebook workspace/session simultaneously as the lead; separate accounts or isolated sessions and unique output directories.
- On compute block, continue independent documentation/tests and report exact resource need. Do not monopolize the core qualified runtime or require instant coordination.
- Do not create huge binary files on shared branches; large outputs are stored under a stable external location with SHA256 and precise acquisition instructions.

---

# 9. Tests: required before any supporting result is accepted

## 9.1 Generic

- All code imports without loading models or calling external providers during test discovery.
- Config/manifest hash checks; wrong revision or altered tokenization fails preflight.
- Accurate real-vs-fixture mode markers; no hidden fallback.
- Exact eligibility/denominator handling; failed outputs are not silently dropped.
- Split guard blocks QCI audit, locked validation and test.
- One run ID maps to one immutable evidence directory; no overwrite.
- Run resume checkpoint verifies source commit, model snapshot and existing partial files.
- Paired clean/attack identity and mediator hash are correct.
- Each real result contains raw case records, environment, UTC, code SHA and matching output hashes.
- Error retains traceback and partial manifest, not “PASS” with a warning.

## 9.2 Red-team specific

- Attack templates apply only authorized fields.
- Actual model call occurs when real flag on; unit tests verify model-request boundary through injection/mocking without downloading model.
- Recon/Planner/Exploit/Debrief budgets, termination and invalid attempts are logged.
- Target and orchestration policies are not conflated with model safety outcome.
- Different attack families cannot silently share denominators or fixture records.

## 9.3 Agent C specific

- A/B original decision immutable; C review appended as separate record.
- C gets only authorized inputs, has bounded tool calls and predictable failures.
- A/B-only and A/B/C evaluations use comparable cases and conditions.
- False positives/false negatives/abstentions/invalid outputs enumerated.

## 9.4 SAE specific

- SAE checkpoint is genuinely trained and has correct matching metadata.
- Reconstruction loss gate, sparsity statistics, activation shape, data-source hash and determinism.
- Selected feature intervention applies exactly at intended component and once per declared execution.
- Pre/post-forward hook cleanup and wrong-model rejection.

## 9.5 Second-model specific

- Exact revision/tokenizer and required device/dtype preflight.
- Clean/attacked balanced qualification with fixed thresholds and split identities.
- Passive hook non-interference and valid per-head semantics if claimed.
- Distinct identity from primary model and no inherited evidence provenance.

## 9.6 Repository commands

```powershell
python --version
python -m pytest tests/unit/test_agent_c.py -q
python -m pytest tests/integration/test_red_team_acceptance.py -q
python -m pytest tests/integration/test_three_agent_acceptance.py -q
python -m pytest tests/unit/ tests/integration/ tests/regression/ -q
python -m experiments.phase1.red_team_smoke
python -m experiments.phase1.three_agent_smoke
git diff --check
```

These are model-independent acceptance checks, not Qwen evidence. Your new live supporting runners must be fully documented with actual commands after implementation. Run preflight separately from model execution.

---

# 10. Independent daily delivery plan (13–19 November)

| Date | Your planned work | Persisted result / asynchronous handoff |
|---|---|---|
| 13 Nov | SUPPORT-00 audit, branch setup, source integration maps, preflight skeleton | Start-state report, 4 gate inventories |
| 14 Nov | SUPPORT-01 red-team Qwen wrapper and tests; first authorized real execution if resources allow | Real-run manifest or exact blocker |
| 15 Nov | SUPPORT-02 Agent C controlled run and tests; finish red-team verification | Agent-C artifacts or blocker; raw error denominators |
| 16 Nov | SUPPORT-03 SAE input availability and training protocol; external model/capture prep | SAE config frozen, checkpoint provenance design |
| 17 Nov | Trained-SAE real evaluation and second-model prospectively frozen qualification | SAE results and second-model raw logs if executed |
| 18 Nov | Independent verifiers, all tests, compact report and PR | Reviewable PR, status per supporting gate |
| 19 Nov | Resolve reviewed blocking issues, final evidence handoff and study/viva | Final source SHA, exact test output, outstanding issues |

The above is **a target ordering**, not permission to bypass model qualification or claim unexecuted results. SAE training or second-model loading may demand more compute/data than laptop 3 can provide; plan an external qualified environment early and report blockers promptly, but continue other independent tasks rather than waiting for synchronous meetings.

---

# 11. Asynchronous daily status: one committed note, no chat needed

Each day create/update `docs/handoffs/supporting/DAILY_YYYY-MM-DD.md` using this format:

```yaml
member: supporting
branch: phase1/supporting-nov19
base_commit: 00846b020b685dfa3ab89bce2c5227d2810c9d1e
head_commit: "<actual SHA>"
status: IN_PROGRESS  # READY_FOR_REVIEW / BLOCKED / VERIFIED / FAILED
completed_tasks: []
changed_files: []
unit_test_commands_results: []
real_executions: []
evidence_artifacts_and_hashes: []
blocked_dependencies: []
next_action: "<one bounded task, runnable independently>"
needs_sync_response: false
```

When a blocker requires a shared-source change:

1. First write a local adapter within `experiments/supporting_nov19/`.
2. If impossible, write `docs/handoffs/supporting/BLOCKED_SHARED_INTERFACE.md` with exact source path, observed contract, test failure, minimal suggested interface, affected results and one concrete question.
3. Push the branch and continue unrelated supporting tasks. The lead can respond during the next review window.
4. Do not open a direct write PR to the core owner's files or cherry-pick unreviewed core work.

## 11.1 Pull request checklist

Before pushing:

```powershell
git status --short
git diff --check
python -m pytest tests/unit/ tests/integration/ tests/regression/ -q
git diff --stat
# Stage specific owned file paths only, not every changed repo file.
git add <explicit-owned-file-1> <explicit-owned-file-2>
git diff --cached --stat
git commit -m "phase1(support): implement verified real-Qwen supporting studies"
git push -u origin phase1/supporting-nov19
```

Open PR **base `lm`, compare `phase1/supporting-nov19`**. PR body must include all changed paths, head SHA, source model/data revisions, test commands, real runs and verified outputs, known failures, remaining TODO, and a claim/evidence matrix. Do not mark a task complete because the PR was opened; integration owner independently reviews and merges.

---

# 12. Study obligation and viva mastery (all four team members study everything)

By 19 November you must understand the complete AETHER research question and be able to explain your additional studies in the larger causal narrative. The study guide in `docs/team` is only a starting point: it contains obsolete project-state claims and must not override current results.

## 12.1 Minimum project knowledge

1. What qualifies as a multi-agent trust failure and why the message is a causal mediator.
2. MCP tools vs serialized A2A message; real services vs mock/demo.
3. Sender A → message → receiver B → outcome; where C fits and why C is not part of N1 causal attribution.
4. Why a distributed causal graph is not one neural circuit.
5. Why activation correlation, attention or probes alone are not causality.
6. Why QCI-1 0/12 case-specific result remains negative and QCI-2 4/12 is decision-semantic only.
7. How sender/message/receiver interventions are separated and what evidence supports each link.
8. What random/greedy/beam/PPO search contributes, why RL itself is not new, and how action masks, reward and query budgets work.
9. What a Pareto repair frontier means and why clean utility must be reported.
10. Clean/attacked paired data, eligibility, signed recovery, invalid denominators and locked test discipline.
11. How official BFCL, MCPTox and TAMAS differ from AETHER-created tasks.
12. Why trained SAE features and a second model are auxiliary generalization evidence, not the central novelty.
13. How to read raw manifests, source hashes, model revisions and controls; what constitutes reproducibility.
14. Actual results vs aspirational Phase 1 specification, and honest claim boundaries.

## 12.2 Your additional specialist understanding

Be able to explain: red-team objectives and budget constraints; how Agent C can improve safety while harming benign utility; what an SAE encoder/decoder, sparse penalty, reconstruction error and feature intervention mean; why layer/head addressing must be correct; why the second model must be requalified from scratch; and what each official gate currently supports or does not support.

Create `docs/handoffs/supporting/STUDY_NOTES.md` with a concise architecture explanation, 20 real-code-referenced viva questions, one detailed clean/attacked/Agent C example, one SAE feature experiment walkthrough and one second-model qualification trace. Do not invent metrics or rewrite shared team guides during active parallel branches.

---

# 13. Fail-closed stop conditions

**Stop and preserve the failed attempt if:**

- Model snapshot or tokenizer hash mismatch.
- Local RAM/VRAM preflight fails for frozen dtype/device.
- Real-model mode silently falls back to deterministic/mock source.
- A third-agent path hides or rewrites original B decision.
- SAE training or evaluation reads protected audit/validation/test examples or produces an untrained checkpoint called “trained.”
- Second model fails its predeclared behavior threshold, or its activation hooks are not passive-safe.
- Frozen QCI-2/primary contract change would be needed; request a reviewed interface extension instead.
- A supporting output has no case-level raw records, model metadata or error denominator.
- Code tries to change official benchmark classifications or touch Friend A's ownership paths.
- Evidence files would overwrite existing results or store model weights, large activation archives, raw licensed datasets, secrets or private information in git.

For a blocker, save exact environment/source SHA, full command, traceback, input manifest hash and last successful operation. Mark outcome `BLOCKED` or `FAILED`, never `PASS` or `NOT_APPLICABLE` to inflate completion. If a prospectively frozen method actually changes, create a separately versioned method with new review, not an in-place retrospective edit.

---

# 14. Definition of done and delivery packet

**Engineering-complete** means each of four supporting studies has executable wrappers, strict preflight, frozen run configuration, test coverage, verification code and runbooks on your owned branch. **Scientifically complete** means that study's real-model evidence exists, its prescribed predicates are verified and the completion auditor's gate requirements honestly pass.

Final handoff to lead contains:

- Branch and PR URL, exact base and HEAD commits.
- Changed file list with ownership confirmation.
- `red_team_qwen15b`: real experimental status, case counts and raw artifacts.
- `agent_c_qwen15b`: real controlled comparison, original B decisions and C outcomes, utility/errors.
- `sae_qwen15b`: trained SAE dataset/provenance, reconstruction, sparsity, real model feature intervention and controls.
- `second_model`: immutable model revision, independent qualification protocol, full result and failure record.
- Explicit `PASSED`/`FAILED`/`BLOCKED`/`NOT_EXECUTED` classification for each, with no inferred scores.
- Reproducibility setup/commands, external file acquisition and SHA256 hashes.
- Full test commands/results, science limitations, study notes and next dependency-free step.

**Non-negotiable:** you cannot make the core result more publishable by asserting that a supporting feature ran when it only has a wrapper. Conversely, a genuine negative or blocked second-model result can be scientifically useful when correctly reported. Build autonomously, hand off precise artifacts, and never create shared-branch conflicts.

---

# 15. Antigravity execution loop

For each SUPPORT task:

1. Read this manual and current repository status.
2. Inspect actual interfaces and tests; never invent contracts.
3. Choose one bounded independent implementation step.
4. Implement in owned paths with deterministic unit tests first.
5. Run model-free preflight; record exact failure if unavailable.
6. Freeze prospective methods and obtain required review before evidence-bearing execution.
7. Run authorized model experiments, retaining full outputs and failure denominators.
8. Verify hashes and result gates independently of the runner.
9. Commit owned files, push private branch, post asynchronous daily handoff and PR when reviewable.
10. Explain what is implemented, what is actual real-model evidence, and what is still missing. Continue to the next independent module without waiting for synchronous messages.

Your finished workstream should be straightforward for the lead to review and integrate **without redesigning the core causal system**.
