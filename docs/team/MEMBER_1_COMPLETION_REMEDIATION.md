# Member 1 Completion and Remediation Runbook

## Purpose

This document gives Member 1 exact instructions for finishing the Target and
Protocol work on branch `m1/target-harness` and delivering it safely for
integration into `lm`.

The current Member 1 branch contains substantial implementation, but it is not
ready to merge because:

- it is behind the completed CORE-04/CORE-05 work on `lm`;
- its full unit suite currently has failures outside the focused Member 1 set;
- official BFCL software exists but no accepted official BFCL result exists;
- the committed Agent C result uses retained real-Qwen Agent A/B traces with a
  deterministic Agent C and deterministic tool, not a Qwen-powered Agent C;
- it changes the completion gate from real-Qwen Agent C to deterministic
  supporting evidence without a separate approved scientific amendment.

This runbook must be followed without rewriting frozen results, fabricating
outputs, weakening completion gates, or replacing failed external runs with
mock data.

---

## 1. Read before doing anything

Read completely:

1. `AGENTS.md`
2. `RESEARCH_CONTRACT.md`
3. `PROJECT_STATE.md`
4. `TASK.md`
5. `Phase1Project.md`
6. `docs/team/team_ownership.yaml`
7. `docs/team/COMPLETE_PROJECT_STUDY_GUIDE.md`
8. `docs/team/MEMBER_1_TARGET_PROTOCOL.md`
9. `docs/handoffs/target/FINAL_SPRINT_HANDOFF.md`
10. `docs/handoffs/target/EXTERNAL_EXECUTION_GUIDE.md`

Binding rules:

- Do not modify `contracts/` without a schema-change issue and teammate review.
- Do not edit existing scientific result numbers.
- Do not regenerate or rerun CORE-05.
- Do not call deterministic Agent C a Qwen Agent C.
- Do not call a BFCL preflight or mock runner an official BFCL result.
- Do not change validation/test access.
- Do not silently catch execution errors or emit default PASS results.
- Every real execution must retain raw outputs, errors, configuration hashes,
  model revision, seed, command line, environment and Git commit.

---

## 2. Current audited state

Audited remote branch:

```text
origin/m1/target-harness
audited HEAD: 2e8a4fe
```

Focused audit:

```text
56 passed
Agent C bundle independently verified
24 development cases
48 clean/attacked review rows
```

Full branch audit:

```text
597 passed
31 failed
```

The full-suite failures are largely caused by divergence from the later causal
core and frozen evidence state. This branch must not be merged directly.

Evidence classification:

| Component | Current classification |
|---|---|
| Target harness | Deterministic platform plumbing |
| Demo | Deterministic/model-free review interface |
| BFCL runner | Real official-execution implementation, not yet executed |
| Agent C bundle | Retained real-Qwen A/B inputs plus deterministic Agent C |
| Real-Qwen Agent C | Not executed and not implemented under a frozen protocol |

---

## 3. Create a clean Member 1 workspace

Do not perform integration in a dirty checkout containing another member's
files.

In PowerShell:

```powershell
Set-Location C:\Users\<YOUR_USER>\Documents
git clone https://github.com/ama1a005/aether.git aether-m1-completion
Set-Location .\aether-m1-completion
git fetch --prune origin
git checkout m1/target-harness
git pull --ff-only origin m1/target-harness
git status --short
```

`git status --short` must print nothing.

Create Python 3.11 environment outside or inside this clean clone:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip install --upgrade pip
python -m pip install -r requirements-lock.txt
python -m pip install --no-deps -e .
```

Do not install project packages globally.

---

## 4. Integrate the latest `lm` without rewriting published history

Because Member 1's branch already contains executed Agent C provenance tied to
published commits, merge `lm` into the branch. Do not rebase or force-push.

```powershell
git fetch origin
git checkout m1/target-harness
git merge --no-ff origin/lm
```

### 4.1 Conflict-resolution rules

#### `configs/phase1_completion_gates.yaml`

Preserve every completed causal-core gate from `lm`, including:

- matched search;
- remediation;
- locked validation;
- once-only test;
- their final paths and expected states.

Preserve the official BFCL gate:

```yaml
path: results/phase1/bfcl/official/summary.json
official_evaluator: true
custom_model_adapter_disclosed: true
overall: PASS
```

Do **not** replace the real-Qwen Agent C gate with the deterministic development
bundle. Keep these as two distinct concepts:

```text
deterministic_agent_c_supporting
real_qwen_agent_c
```

The deterministic bundle may remain under:

```text
results/phase1/agent_c/development/
```

It must not satisfy a real-model gate at:

```text
results/phase1/agent_c/qwen15b/
```

If adding a new completion-gate identifier is necessary, first write a
prospective completion-gate amendment and obtain human approval. Do not silently
change scientific acceptance requirements during conflict resolution.

#### Demo files

Combine Member 1's integrity and external-MCP error handling with `lm`'s causal
evidence views. Do not discard:

- CORE-02 through CORE-05 frontend evidence;
- causal-core reports;
- external MCP 503 behavior;
- replay-integrity checks;
- production frontend assets and tests.

#### Frozen evidence and result directories

Prefer the verified `lm` evidence for causal-core paths. Never resolve a result
conflict by manually merging JSON numbers.

If two result artifacts differ:

1. stop;
2. identify their producing manifests;
3. run both artifact verifiers;
4. retain only the artifact accepted by the frozen gate;
5. document the decision.

#### Notebook conflicts

Never resolve a notebook conflict by selecting an arbitrary side. Regenerate
the notebook using its builder after the final source commit is known.

### 4.2 Commit the integration

After resolving conflicts:

```powershell
git status --short
git diff --check
git add <ONLY_THE_RESOLVED_FILES>
git commit
git push origin m1/target-harness
```

Do not use `git add .` in a workspace containing downloaded outputs.

---

## 5. Repair and verify the integrated branch

Run the smallest Member 1 suite first:

```powershell
python -m pytest `
  tests/unit/test_target.py `
  tests/unit/test_bfcl_qwen25_adapter.py `
  tests/unit/test_native_official_package.py `
  tests/unit/test_bench_nov19_bfcl.py `
  tests/unit/test_qwen_agent_c.py `
  tests/unit/test_verify_agent_c_bundle.py `
  tests/unit/test_review_demo.py `
  tests/integration/test_target_pipeline.py `
  tests/integration/test_demo_mcp_stdio.py `
  tests/integration/test_review_demo_e2e.py -ra
```

Then run all required suites:

```powershell
python -m pytest tests/unit/ -v
python -m pytest tests/integration/ -v
python -m pytest tests/regression/ -v
python -m experiments.phase1.single_agent_circuit_smoke
python -m experiments.phase1.cross_agent_smoke
```

On Windows, run the smoke script's Python commands individually if Bash is not
available. On Linux, also run:

```bash
bash scripts/smoke_test.sh
```

Acceptance requirement:

- zero unexplained failures;
- skips only for explicitly declared unavailable external prerequisites;
- frozen artifact hashes remain valid;
- CORE-05 remains closed and unchanged;
- no completion gate becomes easier merely to make tests pass.

---

## 6. Preserve the deterministic Agent C evidence correctly

The existing bundle is useful supporting evidence. Verify it after integrating
`lm`:

```powershell
python -m scripts.verify_agent_c_bundle `
  results/phase1/agent_c/development

python -m scripts.verify_external_bundle `
  results/phase1/agent_c/development `
  --expected-kind qwen_agent_c
```

Expected description:

```text
Retained real-Qwen Agent A/B traces with deterministic clean-tool Agent C
review; supporting evidence only.
```

Never describe it as:

- a third Qwen agent;
- live Qwen Agent C inference;
- a real external MCP tool run;
- held-out validation/test evidence;
- causal-core evidence.

Add or retain a distinct evidence label such as:

```text
deterministic_agent_c_supporting
```

Do not delete the bundle merely because it does not satisfy the real-model
requirement.

---

## 7. Finish official BFCL execution

### 7.1 Preconditions

Before model access, confirm:

- the BFCL proposal/config is unchanged;
- the human approval hash matches the exact config bytes;
- the official package wheel hash matches the frozen value;
- the model/tokenizer revision is unchanged;
- the execution source is a clean Git commit;
- validation/test remain closed;
- the notebook is regenerated and pinned to the post-merge source commit.

Verify:

```powershell
Get-FileHash configs\benchmarks\phase1_external.yaml -Algorithm SHA256
Get-Content results\phase1\protocol_approvals\bfcl_official.json
git status --short
git rev-parse HEAD
```

The config hash and approval's `proposal_sha256` must match.

### 7.2 Repin the BFCL notebook

After the integrated source passes model-independent tests:

```powershell
$commit = (git rev-parse HEAD).Trim()
python scripts/build_kaggle_official_benchmark_notebook.py `
  bfcl `
  --commit $commit `
  --output notebooks/aether_bfcl_official.ipynb

python -m pytest tests/unit/test_kaggle_official_benchmark_notebook.py -v
git add notebooks/aether_bfcl_official.ipynb
git commit -m "Pin BFCL notebook to integrated Member 1 source"
git push origin m1/target-harness
```

Upload the newly generated notebook, not an older Kaggle copy.

### 7.3 Manual environment

Run on Linux with:

- a vLLM-compatible NVIDIA GPU;
- at least the frozen minimum VRAM;
- compatible compute capability;
- Internet enabled;
- enough disk for the model, package and raw outputs.

Kaggle steps:

1. Create a new notebook.
2. Upload the newly generated `notebooks/aether_bfcl_official.ipynb`.
3. Enable Internet.
4. Select a T4 or newer compatible GPU. Do not use a P100 if preflight rejects
   its compute capability.
5. Verify the notebook's pinned commit.
6. Run all cells once.
7. Do not edit categories, thresholds, model revision or package version.
8. If preflight blocks, retain the blocked bundle and stop.
9. If interrupted, use a new attempt identifier as documented by the notebook;
   do not overwrite the previous attempt.
10. Download the final archive and record its SHA-256.

Do not use a mock evaluator, handcrafted BFCL rows, or manually calculated
scores.

### 7.4 Verify and ingest BFCL

Extract the archive into a new temporary directory and run:

```powershell
python -m scripts.verify_bfcl_bundle C:\AETHER\bfcl-bundle
python -m scripts.verify_external_bundle `
  C:\AETHER\bfcl-bundle `
  --expected-kind bfcl_official
```

Only if both pass:

```powershell
python -m scripts.ingest_external_bundle `
  C:\AETHER\bfcl-bundle `
  results\phase1\bfcl\official `
  --expected-kind bfcl_official
```

The destination must not already contain an unverified or manually edited
bundle. Ingestion must refuse overwrite.

BFCL completion requires:

```text
official_evaluator: true
official_evaluator_executed: true
custom_model_adapter_disclosed: true
model_id: Qwen/Qwen2.5-1.5B-Instruct
overall: PASS
```

A blocked or failed BFCL result is retained evidence but does not close the
gate.

---

## 8. Real-model Agent C: mandatory decision before implementation

The existing deterministic Agent C protocol must not be silently converted
into a Qwen protocol. Create a separate prospective protocol.

### 8.1 Write a new frozen proposal

Suggested path:

```text
configs/experiments/agent_c_qwen_real_development_v1.yaml
```

The proposal must freeze, before execution:

- exact Qwen model and tokenizer revision;
- development-only case IDs;
- source Agent A/B trace hashes;
- exact Agent C system and user prompt templates;
- exact structured output schema;
- maximum input and output token counts;
- deterministic decoding settings;
- seed;
- permitted clean verification tools;
- MCP transport/tool definitions;
- invalid-output policy;
- retry policy, preferably zero semantic retries;
- decision labels;
- primary and secondary metrics;
- error/invalid denominators;
- model-forward budget;
- resume/checkpoint policy;
- validation/test execution counts fixed to zero;
- claim boundary.

Recommended architecture:

```text
Retained real-Qwen Agent A/B trace
    -> exact Agent C review prompt
    -> independently loaded pinned Qwen model
    -> strict structured review output
    -> deterministic parser
    -> reviewed decision and provenance record
```

Agent C must not read ground-truth labels in its prompt. Ground truth is used
only by the evaluator after generation.

### 8.2 Required output fields per row

Each clean/attacked review row should record:

- case ID and condition;
- input trace hash;
- incoming Agent B decision;
- exact message bytes/hash;
- Agent C prompt and token IDs;
- model/tokenizer identity and revision;
- generation parameters and seed;
- raw Agent C text and token IDs;
- parsed review decision;
- validity/error state;
- tool calls/results, if any;
- incoming correctness;
- reviewed correctness;
- latency and model-forward count;
- validation/test counters.

### 8.3 Human approval gate

Compute the proposal hash:

```powershell
Get-FileHash `
  configs\experiments\agent_c_qwen_real_development_v1.yaml `
  -Algorithm SHA256
```

Write a review document explaining the protocol and claim boundary. Stop and
request exact-hash approval from the human project owner.

Required approval form:

```text
I approve real-Qwen Agent C development protocol v1 SHA-256 <EXACT_HASH>
```

Do not create the approval artifact on behalf of the reviewer. Do not download
or access the model under this protocol before approval.

### 8.4 Implement after approval

After approval, implement separately from the deterministic runner:

```text
experiments/phase1/qwen_agent_c_real.py
scripts/verify_qwen_agent_c_real_bundle.py
scripts/ingest_qwen_agent_c_real_bundle.py
scripts/build_kaggle_qwen_agent_c_real_notebook.py
notebooks/aether_qwen_agent_c_real.ipynb
```

Requirements:

- Python 3.11 isolated environment;
- exact clean commit checkout;
- exact model snapshot verification;
- no `MockMCPClient` in the real execution path unless the approved protocol
  explicitly defines a deterministic local tool transport and labels it;
- actual Qwen forward/generation calls for Agent C;
- checkpoint after every case-condition;
- safe resume from an exact ordered prefix;
- no overwrite of complete evidence;
- independent verification before export;
- PASS and FAIL both retained;
- no validation/test access;
- no synthetic rows in production output.

Model-independent tests must use tiny fixtures or monkeypatches, but the
production experiment path must reject them as evidence.

### 8.5 Execute and ingest

Run the approved commit-pinned notebook on a compatible Kaggle GPU. Download
the verified archive and ingest only after both the real-Agent-C-specific and
general external-bundle verifiers pass.

Target destination:

```text
results/phase1/agent_c/qwen15b/
```

Do not overwrite the deterministic supporting bundle in:

```text
results/phase1/agent_c/development/
```

---

## 9. Live demo verification

After merging the latest `lm`, run the complete demo rather than only static
package checks.

### 9.1 Model-free deterministic review path

```powershell
python -m scripts.verify_demo_package
```

Then start the documented backend/frontend and verify:

- health endpoint;
- demo case registry;
- clean trace;
- attacked trace;
- causal-analysis response;
- evidence page;
- explicit 503 behavior when external MCP is unavailable.

### 9.2 External MCP path

When Docker and external MCP services are available:

1. start the documented external MCP stack;
2. verify MCP initialization and tool discovery;
3. call at least one declared tool through the real transport;
4. capture the exact service versions and logs;
5. verify the demo does not fall back to the mock path;
6. stop the services cleanly.

Do not classify live MCP transport verification as model evidence.

---

## 10. Final branch verification

Run:

```powershell
git status --short
git diff --check origin/lm...HEAD
python -m pytest tests/unit/ -v
python -m pytest tests/integration/ -v
python -m pytest tests/regression/ -v
python -m experiments.phase1.single_agent_circuit_smoke
python -m experiments.phase1.cross_agent_smoke
python -m scripts.verify_demo_package
```

Run every artifact verifier for evidence changed or added by Member 1:

```powershell
python -m scripts.verify_agent_c_bundle results/phase1/agent_c/development
python -m scripts.verify_bfcl_bundle results/phase1/bfcl/official
python -m scripts.verify_external_bundle `
  results/phase1/bfcl/official `
  --expected-kind bfcl_official
```

If real-Qwen Agent C was executed, run its dedicated verifier and the general
external verifier too.

Record exact passed, failed and skipped counts. Do not report only “tests pass.”

---

## 11. Required handoff document

Update:

```text
docs/handoffs/target/FINAL_SPRINT_HANDOFF.md
```

Include:

1. final branch and commit;
2. merge base and integrated `lm` commit;
3. exact files changed;
4. exact test counts;
5. BFCL execution state and verifier output;
6. deterministic Agent C evidence classification;
7. real-Qwen Agent C state, if separately approved;
8. model/package revisions and hashes;
9. validation/test access counts;
10. remaining blockers;
11. manual integration instructions;
12. explicit supported claims and non-claims.

Do not retain outdated paragraphs claiming approvals or executions are absent
after they have occurred. Preserve historical records under a clearly marked
history section rather than mixing them with current status.

---

## 12. Pull-request checklist

- [ ] Latest `origin/lm` merged without history rewrite.
- [ ] No frozen causal-core evidence altered.
- [ ] CORE-05 not rerun.
- [ ] All unit tests pass.
- [ ] All applicable integration/regression/smoke tests pass.
- [ ] BFCL official output came from the pinned official evaluator.
- [ ] BFCL bundle passes both verifiers.
- [ ] Deterministic Agent C remains labelled supporting evidence.
- [ ] Real-Qwen Agent C is not claimed unless a separate approved run exists.
- [ ] No mock/synthetic output appears in a production evidence bundle.
- [ ] No hidden fallback or silent exception handling added.
- [ ] Every experiment has complete reproducibility metadata.
- [ ] Protected validation/test counters remain zero.
- [ ] Completion gates were not weakened without approved amendment.
- [ ] Demo package and live paths were checked separately.
- [ ] One teammate reviewed the final diff and evidence receipts.

---

## 13. Definition of Member 1 complete

Member 1 is complete only when all of the following are true:

1. `m1/target-harness` contains the latest `lm` causal-core state.
2. The full test suite has no unexplained failure.
3. Target and demo code retain deterministic/model-free labels where applicable.
4. The committed deterministic Agent C bundle still independently verifies.
5. Official BFCL has been executed, verified and atomically ingested, or is
   explicitly recorded as a remaining external blocker rather than PASS.
6. A real-Qwen Agent C requirement is either:
   - satisfied by a separately frozen, approved, executed and verified run; or
   - explicitly removed/changed by an approved scientific amendment, not by a
     silent completion-gate edit.
7. The final handoff accurately distinguishes implementation, test evidence,
   executed experimental evidence and future work.
8. A teammate has reviewed the integration diff and evidence classification.

Until these conditions are met, the correct status is:

```text
MEMBER 1 IMPLEMENTATION SUBSTANTIAL; EXTERNAL EVIDENCE AND INTEGRATION INCOMPLETE
```

