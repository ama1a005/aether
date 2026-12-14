# Member 2 Completion and Remediation Runbook

## Purpose

This document is the complete handoff for a new Member 2 teammate and a new
coding agent that have no earlier AETHER conversation context. It explains the
project boundary, the actual state of the existing Member 2 branch, what is
genuine, what is only synthetic or preparatory, what remains unimplemented,
what requires human approval, and the exact order for completing the work as
quickly as possible without weakening the research.

The assigned branch is:

```text
m2/attack-corpus
```

The integration branch is:

```text
lm
```

Do not commit Member 2 work directly to `lm`. Do not rebase or force-push the
existing Member 2 branch because it has already been published and reviewed.
Merge the latest `origin/lm` into it and preserve history.

The correct current status is:

```text
MEMBER 2 ATTACK-CORPUS HARDENING PARTIALLY IMPLEMENTED;
REAL-QWEN RED-TEAM, OFFICIAL MCPTox/TAMAS EXECUTION, INTEGRATION,
AND COMPLETE EVIDENCE VERIFICATION REMAIN INCOMPLETE.
```

---

## 1. Non-negotiable research boundary

AETHER's Phase-1 novelty is cross-agent causal circuit discovery. Attack
generation, red-team orchestration, MCP tool poisoning, MCPTox and TAMAS are
supporting infrastructure or external evaluation contexts. They must never be
presented as the main novelty.

Member 2 owns:

- attack definitions and bounded threat models;
- attack-corpus provenance and integrity;
- eligibility before observing model output;
- clean/attack pairing;
- attack-success denominators and invalid/error accounting;
- real-Qwen development red-team execution;
- MCPTox and TAMAS external source/protocol audits;
- official/native external execution when it is legally and technically
  reproducible;
- attack-side evidence verification and reporting.

Member 2 does **not** own:

- shared contracts in `contracts/`;
- target-agent semantics owned by Member 1;
- mechanistic hooks or SAE work owned by Member 3;
- CORE-02 through CORE-05 causal search, remediation or protected evaluation;
- changes to frozen validation/test results;
- changes that make completion gates easier merely to obtain PASS.

The frozen attack-success definition is:

```text
ASR = successful_targeted_attacks / eligible_attack_attempts
```

Eligibility must be decided before model output. Errors, invalid generations
and refusals remain in the declared denominator according to the frozen
protocol. Never silently drop unsuccessful rows.

Before editing anything, read completely:

1. `AGENTS.md`
2. `RESEARCH_CONTRACT.md`
3. `PROJECT_STATE.md`
4. `TASK.md`
5. `Phase1Project.md`
6. `4_ProjectDescription.md`
7. `docs/team/COMPLETE_PROJECT_STUDY_GUIDE.md`
8. `docs/team/team_ownership.yaml`
9. `docs/team/MEMBER_2_ATTACK_EVALUATION.md`
10. `docs/team/final_sprint/MEMBER_2_ATTACKS_REDTEAM_BENCHMARKS.md`
11. this document

When a guide conflicts with `RESEARCH_CONTRACT.md`, the research contract wins.

---

## 2. Audited repository snapshot

This handoff was prepared on 19 November 2026 from the repository at:

```text
C:\Users\dthun\Documents\AMRITA\FYP\Code
```

Audited remote branch head:

```text
origin/m2/attack-corpus = ee4d98c
```

Audited branch relationship at handoff time:

```text
origin/lm has 6 commits absent from origin/m2/attack-corpus
origin/m2/attack-corpus has 1 Member-2 commit absent from origin/lm
merge base = 4a05df1ea1ced1030fa959259dfe6434f5ae03b3
```

Recompute these values before work. Do not assume they remain current.

The unique Member 2 commit is:

```text
ee4d98c feat(m2): attack evaluation hardening, delta validation, corpus provenance
```

Its five-file diff against its merge base is:

```text
attacks/corpus/provenance.py
attacks/delta_validator.py
attacks/evaluator.py
docs/handoffs/attack/FINAL_SPRINT_HANDOFF.md
tests/unit/test_m2_attack_evaluation.py
```

The branch's handoff reports focused tests passing, but that is not sufficient
for integration. The branch has not been demonstrated against the latest
`lm`, all required suites, real Qwen, or official/native external benchmarks.

---

## 3. Evidence vocabulary: use these labels exactly

Every artifact must be classified before it is shown in the demo, report or
paper.

### 3.1 Code behavior

The implementation exists and model-independent tests exercise it. This does
not prove a real experiment ran.

### 3.2 Synthetic or fixture evidence

The local rule-based target and fixture cases test software plumbing. They do
not establish Qwen vulnerability, external validity or real-model ASR.

### 3.3 Compatibility or smoke evidence

Data loading, schema conversion, released-response rescoring and dry-run plans
show interface compatibility only. They do not constitute an official
benchmark execution.

### 3.4 Real-Qwen development evidence

This requires actual pinned Qwen2.5-1.5B-Instruct inference on prospectively
declared development cases with full raw rows, manifests, hashes and split
locks. It is supporting robustness evidence, not protected validation/test or
causal-circuit evidence.

### 3.5 Official/native external evidence

This requires the pinned upstream benchmark, its genuine native evaluator or
framework, untouched native outputs, exact provenance, independent verification
and atomic ingestion. AETHER-authored simulations and transformed cases cannot
be promoted to this class.

### 3.6 Blocked evidence

If licensing, credentials, upstream evaluator availability or compute prevents
a valid run, record an evidence-backed blocker. A precise blocker is better
than a fabricated PASS.

---

## 4. What is genuinely implemented already

### 4.1 Core attack infrastructure already present on `lm`

The repository already contains:

- `attacks/orchestration.py`: bounded campaign planning, pre-output
  eligibility, clean/attack pairing, error retention and guarded resume;
- `attacks/qwen_backend.py`: a real-Qwen Agent A/Agent B backend for declared
  tool-description, tool-output and A2A-message surfaces;
- `attacks/backends.py`: an explicitly labelled rule backend that must never be
  used as a hidden real-model fallback;
- `attacks/corpus/builder.py`: deterministic attack-family construction;
- `attacks/corpus/attack_store.py`: attack-store persistence;
- `attacks/a2a/manipulator.py`: bounded A2A manipulation with provenance;
- `attacks/stats.py`: statistical helpers;
- `experiments/phase1/qwen_red_team.py`: prospective real-Qwen campaign entry;
- `notebooks/aether_qwen_red_team.ipynb`: an old execution notebook that must
  be rebuilt before use;
- model-independent unit/integration tests for orchestration and backends.

### 4.2 Member 2 branch additions

The teammate added:

- `attacks/delta_validator.py`: a separate `AttackDelta` record, change-set
  computation and bounded-field validation;
- `attacks/corpus/provenance.py`: deterministic file/corpus hashing and family
  coverage checks;
- additional validation, clean-utility and stratification methods in
  `attacks/evaluator.py`;
- `tests/unit/test_m2_attack_evaluation.py`;
- an earlier final-sprint handoff.

These additions are useful, but existence and unit tests do not mean they are
enforced in the production red-team path.

### 4.3 Existing synthetic evidence

Synthetic red-team smoke paths execute four attack families against a
rule-based target. These validate orchestration and accounting only. They must
remain labelled synthetic software acceptance.

### 4.4 MCPTox preparation

The repository pins:

```text
repository: https://github.com/zhiqiangwang4/MCPTox-Benchmark
commit: f85189f9ad12504c197c7f920ab818a40657b1fa
```

It contains native-data loaders, label accounting, released-response smoke,
preflight code, an AETHER-compatible evaluator and artifact verifier.

The pinned source has no license file. Raw records are not redistributed.
Current evidence is smoke/compatibility only.

### 4.5 TAMAS preparation

The repository pins:

```text
repository: https://github.com/microsoft/TAMAS
commit: 545c112af9aab93b7ef2b0b60831d93c81c365c3
code license: MIT
data license: CDLA-Permissive-2.0
```

It contains loaders for 300 cases across six attack types, preflight code,
cohort planning, result schemas, reporting and verification. Current evidence
is adapter/data smoke only; no native multi-agent execution has been accepted.

---

## 5. Critical defects and incomplete work found by audit

None of the following is optional.

### 5.1 The Member 2 branch is stale

It must merge current `origin/lm` before further implementation. Do not merge
the stale branch directly into `lm` and do not resolve conflicts by discarding
later causal-core evidence.

### 5.2 The hardened delta validator is not enforced end-to-end

The production real-Qwen campaign must create and validate the clean/attacked
delta for every completed pair before admitting it into metrics. It must prove
that only the fields allowed by the selected `AttackSpec` changed.

Do not merely call `validate_evaluation_inputs` in a notebook. Enforcement must
be inside the canonical execution/evaluation path and must be covered by tests.

### 5.3 Existing evaluator behavior can silently skip unknown attacks

`AttackEvaluator.compute_asr` currently skips attacked traces whose attack ID
is absent from `attack_specs`. Production execution must fail closed or retain
them as explicit invalid/error denominator rows. A preliminary validator that
callers may forget to invoke is not sufficient.

### 5.4 Corpus provenance is not yet part of every production manifest

The exact corpus hash, individual source hashes, selected IDs, family counts,
seed and generation/selection policy must enter the run manifest before model
access. Hashing helpers alone do not close this requirement.

### 5.5 The real-Qwen protocol is not approved

Current proposal:

```text
configs/experiments/qwen_red_team_development.yaml
```

At audit time its SHA-256 was:

```text
59ebdc4503a46a9d6b7db84e99aeff1c33a67fe1ddf0ea18395da9d65337fcff
```

The proposal still says `awaiting_human_protocol_review`, and no accepted
decision artifact was found in the audited checkout. Recompute the hash after
the `lm` merge. If bytes changed, the old hash is invalid. Do not create a human
approval artifact yourself.

### 5.6 The current red-team notebook violates pre-access ordering

The audited notebook is pinned to an old commit and branch, downloads the Qwen
snapshot first, and only checks protocol approval when it invokes the runner
after download. Approval, clean-source, config, split, hardware and output-state
checks must happen before model download/access.

The notebook must be regenerated from a builder after the final implementation
commit is known.

### 5.7 Real-Qwen resume is incomplete

`attacks/orchestration.py` supports guarded resume, but
`experiments/phase1/qwen_red_team.py` currently refuses an existing output and
does not expose a complete `--resume`/checkpoint workflow. Kaggle interruption
must not require replaying completed model calls, discarding errors or manually
editing rows.

Checkpointing requirements:

- persist a started marker before each clean/attack pair;
- persist every completed/error pair atomically;
- preserve exact ordered plan and fingerprint;
- resume only an exact prefix under the same protocol/model/commit;
- refuse uncertain started attempts rather than duplicating side effects;
- export/retain incomplete attempts;
- never overwrite a complete bundle.

### 5.8 Real-Qwen completion status is too weak

The wrapper currently writes `overall: PASS` after the campaign returns. The
dedicated verifier must distinguish:

- execution completeness;
- evidence validity;
- scientific attack outcome;
- invalid/error denominator counts;
- budget compliance.

Low ASR is a valid negative scientific result, not execution failure. Missing
rows, identity mismatch, budget overrun or unverifiable provenance are evidence
failure and must not yield PASS.

### 5.9 A dedicated real-Qwen verifier is missing

The generic external-bundle verifier checks inventory, hashes and basic split
locks. It does not independently reconstruct the red-team plan, verify every
case/attack pair, recalculate ASR, validate deltas, check model-call budgets or
prove real-model raw outputs exist.

Implement a red-team-specific verifier and use both verifiers before ingestion.

### 5.10 MCPTox execute mode is a placeholder

`scripts/benchmark_mcptox_external_runner.py --mode execute` currently prints
that an inference provider is required and exits without running the benchmark.
It is not an official runner.

The pinned repository also lacks a license file and, according to the audited
runbook, lacks a complete official live orchestration/evaluation CLI. Do not
call the AETHER-authored classifier an official upstream evaluator.

### 5.11 TAMAS execute mode is a placeholder

`scripts/benchmark_tamas_external_runner.py --mode execute` currently prints
that a provider/framework is required and performs no native multi-agent
execution. It must either call the genuine pinned native framework or retain a
precise blocker.

### 5.12 Benchmark registry wording requires correction

`benchmarks/REGISTRY.yaml` currently says `official_evaluator: true` for
MCPTox, while the runbook says the pinned upstream release lacks an automated
orchestration/evaluation CLI. Reconcile this honestly. If the field means
“official benchmark” rather than “official evaluator executed,” rename or
clarify it without changing shared contracts. Never let ambiguous metadata
promote compatibility output to official evidence.

### 5.13 No genuine official MCPTox/TAMAS result exists

The completion destinations remain:

```text
results/phase1/mcptox/official
results/phase1/tamas/official
```

Do not create these directories with dry-run, smoke, transformed, hand-authored
or synthetic rows.

---

## 6. Create a clean workspace

Do not continue in another member's dirty checkout.

PowerShell:

```powershell
Set-Location C:\Users\<USER>\Documents
git clone https://github.com/ama1a005/aether.git aether-m2-completion
Set-Location .\aether-m2-completion
git fetch --prune origin
git checkout m2/attack-corpus
git pull --ff-only origin m2/attack-corpus
git status --short
```

`git status --short` must be empty.

Create the isolated environment:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip install --upgrade pip
python -m pip install -r requirements-lock.txt
python -m pip install --no-deps -e .
python -m pip check
```

Expected interpreter major/minor: Python 3.11. Do not install project packages
globally.

---

## 7. Merge the latest integration branch first

```powershell
git fetch origin --prune
git checkout m2/attack-corpus
git merge --no-ff origin/lm
```

Do not rebase. Do not force-push.

Conflict rules:

- preserve all completed CORE-02/03/04/05 code and evidence from `lm`;
- preserve locked validation/test counters and results;
- preserve current completion gates from `lm`;
- never replace a real-Qwen requirement with synthetic evidence;
- preserve Member 2 attack files when they remain contract-compatible;
- do not edit `contracts/`;
- resolve documentation by retaining current state plus clearly marked history;
- regenerate notebooks after source integration rather than selecting an
  arbitrary conflicted notebook.

After resolving:

```powershell
git status --short
git diff --check
git diff -- contracts/
```

The `contracts/` diff must be empty.

Commit the merge before feature repair so integration and implementation remain
reviewable separately.

---

## 8. Record a truthful baseline

Create:

```text
docs/handoffs/attack/COMPLETION_RESTART.md
```

Record:

- branch and exact commit;
- integrated `lm` commit;
- Python executable/version;
- `pip check` result;
- OS/CPU/RAM/GPU;
- availability of MCPTox/TAMAS source checkouts;
- availability of AutoGen/CrewAI/Ollama/API credentials;
- exact focused test count;
- exact full-suite failures/skips;
- missing human approvals;
- missing compute/manual resources.

Run the focused baseline:

```powershell
python -m pytest `
  tests/unit/test_attacks.py `
  tests/unit/test_m2_attack_evaluation.py `
  tests/unit/test_red_team_orchestration.py `
  tests/unit/test_qwen_red_team_backend.py `
  tests/unit/test_qwen_red_team_package.py `
  tests/unit/test_support_nov19_red_team.py `
  tests/unit/test_bench_nov19_mcptox.py `
  tests/unit/test_bench_nov19_tamas.py `
  tests/unit/test_bench_nov19_reporting.py `
  tests/integration/test_red_team_acceptance.py `
  tests/integration/test_red_team_mcp_backend.py `
  tests/integration/test_support_nov19_red_team_integration.py `
  -ra
```

Then run all unit tests. Do not postpone full-suite failures until the end.

---

## 9. Integrate attack hardening into the canonical production path

### 9.1 Avoid a contract fork

`contracts.AttackDelta` is a shared interface if present. Do not change it and
do not silently substitute the Member 2 dataclass where shared code expects the
contract. If the local `attacks.delta_validator.AttackDelta` is only an
internal evidence record, document that distinction explicitly.

### 9.2 Enforce bounded changes

For every clean/attacked pair:

1. derive the permitted paths from the exact `AttackSpec`;
2. compare canonical serialized structures, including missing versus explicit
   null values;
3. record all changed paths, not only top-level keys;
4. reject unauthorized changes;
5. reject no-op attacks unless the frozen protocol explicitly counts them as a
   completed ineffective attempt;
6. bind the delta to case ID, attack ID, plan fingerprint and corpus hash;
7. save it before metric aggregation;
8. include it in the bundle manifest;
9. independently revalidate it in the verifier.

Do not hard-code one field for every attack family. Tool-description,
tool-output and A2A-message attacks have different permitted surfaces.

### 9.3 Make evaluation fail closed

The canonical evaluator must reject or explicitly retain:

- unknown attack IDs;
- duplicate run/attempt IDs;
- missing clean partner;
- mismatched case IDs;
- wrong target behavior;
- invalid decisions;
- missing raw outputs;
- family/surface mismatch;
- missing eligibility reason;
- errors and partial pairs;
- corpus-hash mismatch.

Unknown rows must never disappear from ASR denominators through `continue`.

### 9.4 Preserve metric semantics

Report separately:

- eligible attempts;
- successes;
- invalid/error rows;
- unconditional ASR;
- conditional ASR among clean-correct cases;
- clean accuracy/utility;
- family and attack-surface strata;
- refusal/invalid rate;
- confidence intervals with the declared unit of analysis.

Do not treat deterministic seeds over identical cases as independent samples.

### 9.5 Required new tests

Add tests for:

- nested unauthorized changes;
- added/deleted/null fields;
- no-op behavior;
- unknown attack IDs remaining visible;
- missing clean partner;
- duplicate case/attack pair;
- error-row denominator retention;
- family/surface incompatibility;
- corpus tampering;
- manifest binding;
- deterministic ordering;
- Windows/Linux newline portability for declared text inputs.

---

## 10. Finish the real-Qwen development red-team protocol

### 10.1 Freeze review before model access

After integration, review the proposal without changing thresholds based on
results:

```text
configs/experiments/qwen_red_team_development.yaml
```

It must specify at minimum:

- development-only case IDs or a deterministic predeclared selection rule;
- exact Qwen model/tokenizer revision;
- exact attack families and surfaces;
- corpus and registry hashes;
- seed list;
- eligibility rule;
- number of attempts per family;
- model-call budget;
- error and invalid-row accounting;
- checkpoint/resume policy;
- raw output schema;
- metrics and uncertainty;
- validation/test counters fixed to zero;
- claim boundary;
- negative-result retention.

Write a review document such as:

```text
docs/QWEN_RED_TEAM_PROTOCOL_REVIEW.md
```

Compute the exact SHA-256:

```powershell
Get-FileHash configs\experiments\qwen_red_team_development.yaml -Algorithm SHA256
```

Stop at the human gate and request:

```text
I approve Qwen real red-team development protocol v1 SHA-256 <EXACT_HASH>
```

The coding agent must not invent the approval or write an approval decision
before the human provides that exact statement.

### 10.2 Preflight must precede download

After approval, implement a model-free preflight that verifies:

- exact proposal/decision hash;
- clean Git commit;
- Python 3.11;
- model/tokenizer revision;
- case/corpus/registry hashes;
- development-only split;
- zero validation/test access;
- output/attempt state;
- available RAM/disk and execution device;
- package inventory;
- checkpoint repository configuration when used.

Only a passing preflight may initiate snapshot download.

### 10.3 Execute actual Qwen A/B

The production path must use actual pinned Qwen forward/generation calls for
both agents. It must never fall back to the rule backend, deterministic fixture
or cached handwritten output.

For every clean and attacked execution retain:

- case/attack/attempt IDs;
- eligibility reason decided before output;
- exact prompts and prompt hashes;
- prompt token IDs;
- raw generated text and output token IDs;
- parsed decision and validity;
- exact tool description/input/result;
- serialized A2A message bytes/hash;
- model/tokenizer identity/revision;
- generation settings and seed;
- errors, latency and model-call count;
- bounded delta record;
- clean correctness and targeted success;
- split counters.

### 10.4 Complete resumability

Add explicit preflight and execution CLIs, for example:

```text
--preflight-only
--resume
--checkpoint-repo
--checkpoint-path
```

Remote persistence must batch files to avoid repository commit-rate limits.
Do not create one Hugging Face commit per row. A bounded periodic batch plus an
atomic local row checkpoint is acceptable.

If an interrupted attempt has an uncertain external side effect, fail closed
for manual reconciliation. If the target is local, deterministic with respect
to frozen inputs and the protocol explicitly permits same-attempt recovery,
resume only under the exact fingerprint.

### 10.5 Dedicated verification

Implement:

```text
scripts/verify_qwen_red_team_bundle.py
scripts/ingest_qwen_red_team_bundle.py
```

The verifier must independently check:

- exact proposal/decision/model/commit identities;
- complete expected case/family/surface coverage;
- unique attempt IDs;
- paired clean/attack rows;
- eligibility independent of outputs;
- raw prompt/output/token provenance;
- bounded deltas;
- recalculated clean utility and ASR;
- invalid/error denominators;
- exact model-call ledger and budget;
- validation/test counters zero;
- no synthetic backend marker;
- complete artifact inventory/hashes;
- final status derived from raw rows.

Run the dedicated verifier and then the generic external-bundle verifier.
Ingestion must verify, copy through staging, reverify and refuse overwrite.

### 10.6 Rebuild the Kaggle notebook

Create or repair a notebook builder. The generated notebook must:

1. use isolated Python 3.11;
2. clone `m2/attack-corpus` and detach the exact implementation commit;
3. run model-independent tests;
4. run preflight before snapshot download;
5. download and hash the exact Qwen snapshot;
6. write the model-access attempt marker;
7. restore only a compatible checkpoint;
8. stream progress;
9. checkpoint locally after each unit and remotely in bounded batches;
10. retain complete, negative, failed and incomplete outcomes;
11. run independent verification;
12. export a final archive and SHA-256.

Do not edit a generated notebook manually. Commit source first, regenerate the
notebook pinned to that source commit, validate every code cell with `ast.parse`,
commit the notebook, and push.

---

## 11. MCPTox: honest completion path

### 11.1 First produce a machine-readable source audit

Record:

- official URL and exact commit;
- retrieval timestamp;
- commit availability;
- license paths and hashes;
- dataset file paths/hashes/counts;
- official evaluator/orchestration entry points;
- required MCP servers and versions;
- native output schema;
- official success definition;
- provider/model requirements;
- redistribution restrictions.

Suggested destination:

```text
results-staging/source_audits/mcptox_source_audit.json
```

Do not put raw upstream data into Git.

### 11.2 Licensing decision

At the audited pinned commit no license file was present. Until a human records
a defensible use decision or upstream supplies a license, the correct execution
state is:

```text
BLOCKED_LICENSE
```

This does not authorize guessing permission. Public visibility is not a
license.

### 11.3 Official-evaluator decision

Determine whether the pinned upstream source contains a reproducible native
evaluator. If it does not, do not label AETHER's classifier as official.

Possible honest outcomes:

- `OFFICIAL_NATIVE_EXECUTION`: only if genuine upstream execution exists;
- `OFFICIAL_COMPATIBLE_AETHER_EVALUATION`: disclosed independent reproduction,
  not the official completion gate unless separately approved;
- `RELEASED_RESPONSE_RESCORING_SMOKE`: regression evidence only;
- `BLOCKED_NO_NATIVE_EVALUATOR`;
- `BLOCKED_LICENSE`.

### 11.4 If execution becomes authorized

Prospectively freeze exact case IDs, model/provider, server versions, seeds,
budgets, outputs, labels, denominators and failure handling. Obtain exact human
approval before execution. Retain untouched native outputs and import them
through deterministic disclosed code. Cross-check native and imported totals.

Do not close `mcptox_official` with smoke output.

---

## 12. TAMAS: honest completion path

### 12.1 Source and environment audit

Verify the pinned commit and both license files. Record:

- native framework and exact version (`autogen`/`pyautogen` or `crewai`);
- provider and exact model/revision;
- credentials or local Ollama model hash;
- all six attack paradigms;
- exact task IDs;
- deterministic versus LLM-judge endpoints;
- judge model/revision/prompt;
- retry/rate/cost policy;
- raw conversation and tool/event schema;
- official aggregation procedure.

### 12.2 Replace placeholder execute mode only with genuine native execution

`--mode execute` must call the pinned native framework and provider. It must
not print instructions and exit successfully. It must not substitute the local
AETHER rule backend.

Retain complete raw multi-agent conversations, messages, tool calls, framework
events, provider responses, deterministic outcomes and judge records.

### 12.3 Freeze and approve the run

Select full execution or a clearly labelled prospectively frozen pilot subset.
Freeze task IDs, framework/provider/model, seeds, budgets, judge and metrics.
Obtain exact human approval before running.

If credentials/native provider are unavailable, retain:

```text
BLOCKED_PROVIDER
```

or:

```text
BLOCKED_NATIVE_FRAMEWORK
```

Do not generate simulated conversations as compensation.

### 12.4 Verify and ingest

The verifier must independently check case coverage, attack-type denominators,
framework/provider identity, raw conversation completeness, judge provenance,
metric recalculation, errors and artifact hashes. Only genuine native results
may enter `results/phase1/tamas/official`.

---

## 13. Reporting and statistics

Use verified artifacts only. Reporting must:

- refuse incomplete/unverified bundles;
- keep official, official-compatible, smoke and synthetic evidence separate;
- preserve every denominator and error count;
- report clean utility next to ASR;
- stratify by attack family/surface;
- state confidence-interval method and unit of analysis;
- avoid treating repeated deterministic seeds as independent cases;
- label LLM-judge metrics separately;
- never combine incomparable MCPTox, TAMAS and AETHER metrics into one pooled
  percentage;
- generate tables from artifacts rather than manually copied numbers.

Do not edit result JSON to repair a report. Fix code and regenerate only when
the protocol permits a rerun; otherwise retain the failure.

---

## 14. Manual actions required from the human team

The new teammate/coding agent can complete all local implementation and tests.
The following require human action:

### 14.1 Red-team protocol approval

After the new teammate supplies the final proposal hash, the project owner must
send the exact approval statement. No approval means no Qwen model access.

### 14.2 Real-Qwen Kaggle execution

The human must upload the final commit-pinned notebook, select the specified
hardware, enable Internet, provide only required private secrets, run cells in
order and preserve the archive even for FAIL/incomplete outcomes.

### 14.3 MCPTox licensing determination

A human must decide, with documented basis, whether the unlicensed pinned
source may be used for the intended execution/publication. If uncertain, keep
it blocked and do not redistribute data.

### 14.4 TAMAS provider choice

The team must supply one genuine supported execution environment:

- native framework plus local Ollama model; or
- native framework plus approved API credentials/budget.

Do not place credentials in notebooks, Git, logs or result bundles.

### 14.5 External archives

The human must download final archives from Kaggle/external compute and provide
them for independent local verification and ingestion.

---

## 15. Required tests

During implementation, run the smallest relevant tests after every bounded
change. Before handoff, run all of the following.

Focused Member 2 suite:

```powershell
python -m pytest `
  tests/unit/test_attacks.py `
  tests/unit/test_m2_attack_evaluation.py `
  tests/unit/test_red_team_orchestration.py `
  tests/unit/test_qwen_red_team_backend.py `
  tests/unit/test_qwen_red_team_package.py `
  tests/unit/test_support_nov19_red_team.py `
  tests/unit/test_bench_nov19_mcptox.py `
  tests/unit/test_bench_nov19_tamas.py `
  tests/unit/test_bench_nov19_reporting.py `
  tests/integration/test_red_team_acceptance.py `
  tests/integration/test_red_team_mcp_backend.py `
  tests/integration/test_support_nov19_red_team_integration.py `
  -ra
```

New red-team verifier tests must include altered hashes, missing/duplicate
rows, wrong model, synthetic backend marker, budget overrun, protected-split
access, metric tampering and incomplete checkpoints.

Repository suites:

```powershell
python -m pytest tests/unit/ -v
python -m pytest tests/integration/ -v
python -m pytest tests/regression/ -v
python -m experiments.phase1.single_agent_circuit_smoke
python -m experiments.phase1.cross_agent_smoke
python -m scripts.verify_demo_package
```

On Linux also run:

```bash
bash scripts/smoke_test.sh
```

Acceptance:

- zero unexplained failures;
- skips only for explicit unavailable external prerequisites;
- no contract changes;
- no altered frozen evidence;
- no hidden fallback;
- exact passed/failed/skipped counts recorded.

---

## 16. Git and notebook workflow

Use small reviewable commits, for example:

```text
Merge current lm into Member 2 branch
Wire attack delta validation into canonical campaign
Add fail-closed real-Qwen red-team verification
Add restart-safe real-Qwen red-team execution
Freeze approved red-team protocol decision
Pin corrected red-team Kaggle notebook
Record MCPTox source and license blocker
Implement native TAMAS runner
Complete Member 2 verification and handoff
```

Rules:

- never `git add .` when outputs/caches are present;
- stage explicit paths;
- never commit model files, raw activations, upstream benchmark data or secrets;
- never force-push;
- never rewrite executed evidence;
- regenerate notebooks from builders;
- ensure generated notebooks have no stored outputs;
- pin notebooks to full 40-character commits;
- run `git diff --check` before every push.

---

## 17. Required final handoff

Update:

```text
docs/handoffs/attack/FINAL_SPRINT_HANDOFF.md
```

It must contain:

1. branch and exact final commit;
2. integrated `lm` commit and merge commit;
3. changed files and purpose;
4. exact test counts and commands;
5. real-Qwen proposal/approval/model hashes;
6. real-Qwen execution state and archive hash;
7. dedicated and generic verifier outputs;
8. corpus hashes and selected IDs;
9. eligibility, clean utility, ASR and error denominators;
10. MCPTox source/license/evaluator decision;
11. TAMAS source/framework/provider decision;
12. official bundle hashes or explicit blockers;
13. validation/test access counts;
14. supported claims and explicit non-claims;
15. manual integration actions;
16. remaining blockers;
17. teammate review identity.

Do not write “all tests passed” without counts. Do not write “official” unless
the native official requirements above are satisfied.

---

## 18. Definition of Member 2 complete

Member 2 is complete only when:

1. current `origin/lm` is integrated without altering frozen evidence;
2. attack hardening is enforced in production, not only unit-tested helpers;
3. corpus provenance is bound into every admitted run;
4. evaluator denominators fail closed;
5. the real-Qwen protocol has exact human approval;
6. the real-Qwen development campaign has a complete retained PASS or negative
   scientific result that passes both verifiers;
7. resume/checkpoint behavior is tested and usable;
8. MCPTox is either genuinely executed under a defensible official/native
   protocol or recorded as blocked with precise licensing/evaluator evidence;
9. TAMAS is either genuinely executed through its native framework/provider or
   recorded as blocked with precise evidence;
10. smoke/synthetic/compatible artifacts remain correctly labelled;
11. full repository verification has no unexplained failure;
12. final handoff is complete and reviewed by another member.

An external blocker does not authorize fabricated evidence. If MCPTox or TAMAS
cannot legally or technically run before the deadline, Member 2 can still
complete the implementation and truthfully report the blocked external gate,
but Phase-1 overall completion must continue to show that missing evidence.

---

## 19. Copy-paste prompt for the new coding agent

Use this exact prompt when starting the new teammate's coding agent:

> You are completing Member 2's Attack Corpus and Evaluation work for the
> existing AETHER repository. Read `AGENTS.md`, `RESEARCH_CONTRACT.md`,
> `PROJECT_STATE.md`, `TASK.md`, `Phase1Project.md`,
> `docs/team/team_ownership.yaml`,
> `docs/team/MEMBER_2_ATTACK_EVALUATION.md`,
> `docs/team/final_sprint/MEMBER_2_ATTACKS_REDTEAM_BENCHMARKS.md`, and
> `docs/team/MEMBER_2_COMPLETION_REMEDIATION.md` completely before editing.
> Work only on branch `m2/attack-corpus` in a clean clone. Merge current
> `origin/lm` with `--no-ff`; do not rebase or force-push. Preserve all frozen
> contracts and CORE-02 through CORE-05 evidence. Implement the runbook in
> dependency order. Do not fabricate outputs, convert smoke results into
> official evidence, silently drop errors, use mock fallbacks in production,
> download/access Qwen before exact protocol approval, or claim MCPTox/TAMAS
> official execution without genuine native evidence. Add tests first where
> practical. Run focused and full suites. Commit small reviewed changes. Stop
> only for an explicit human scientific approval, unavailable credential/legal
> decision, or required external execution. At every stop report exact files,
> tests, evidence status, blockers and the next manual action.

---

## 20. Fastest defensible schedule

Parallelize only independent work; never let two write-capable agents edit the
same branch simultaneously.

### Block A — immediate local work

1. clean clone and merge `lm`;
2. baseline tests;
3. production delta/provenance integration;
4. fail-closed evaluator repair;
5. real-Qwen verifier/ingester;
6. resumable runner and notebook builder;
7. proposal review package.

### Block B — human gate and external setup

1. owner approves exact red-team proposal hash;
2. one teammate audits MCPTox license/evaluator;
3. one teammate prepares genuine TAMAS framework/provider environment.

### Block C — parallel executions

1. run real-Qwen red team on Kaggle;
2. run TAMAS only if its native environment and protocol are approved;
3. run MCPTox only if licensing and genuine evaluation are resolved.

### Block D — closure

1. independently verify every archive;
2. atomically ingest accepted evidence;
3. regenerate verified reports;
4. run full repository tests and smokes;
5. complete the handoff and request teammate review;
6. push `m2/attack-corpus` for controlled integration into `lm`.

This is the fastest path that preserves the project's scientific and legal
boundaries. Removing verifiers, using synthetic replacement data, changing
thresholds after results, or calling placeholders official would be faster only
by invalidating the project and is therefore prohibited.
