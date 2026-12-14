# AETHER Project Development and Current Status Report

**Report date:** 13 December 2026  
**Repository branch at inspection:** `lm`  
**Repository HEAD at inspection:** `2fe3c95` (`Regenerate pinned SAE v1.3 notebook`)  
**Project:** AETHER — intervention-based distributed causal analysis of adversarial trust failures in MCP/A2A multi-agent systems

---

## 1. Executive summary

AETHER began as a broad multi-agent security platform combining MCP/A2A attacks,
red-team orchestration, mechanistic interpretability, reinforcement learning and
automated remediation. A novelty review showed that tool poisoning, generic
RL-based circuit discovery and multi-agent activation analysis already have close
prior art. The research question was therefore narrowed without deleting the
useful platform components.

The Phase-1 scientific core is now:

> Determine whether intervention evidence spanning sender-model internals, an
> explicit serialized message mediator and receiver-model internals can localize
> adversarial trust failures more specifically than receiver-only and
> message/trace-level alternatives, and whether the resulting mechanism can guide
> a non-dominated repair.

The repository has progressed from synthetic infrastructure to real-model
evidence on a pinned `Qwen/Qwen2.5-1.5B-Instruct` revision. Model qualification,
instrumentation acceptance, development activation capture, QCI-2 semantic
discovery and an untouched development audit have passed. Four internal
components replicated as decision-semantic mediators:

- sender layer-22 attention output;
- receiver layer-22 attention output;
- receiver layer-20 head 5 at pre-`o_proj`;
- receiver layer-22 head 7 at pre-`o_proj`.

The latest audit contained 160 candidate executions and eight whole-message
positive controls. All four candidates passed, with zero invalid/error rows and
zero validation/test access.

This is important positive development evidence, but the project is **not yet
complete or publication-ready**. It has not yet executed the frozen matched
search comparison, mechanism-guided remediation, locked validation, once-only
test, official benchmark campaigns, trained-SAE Qwen study, real-Qwen red-team
and Agent-C studies, or second-model replication. The machine-readable completion
audit currently reports:

| Completion state | Count |
|---|---:|
| PASS | 8 |
| NOT APPLICABLE | 1 |
| MISSING | 13 |
| Total gates | 22 |

The model-independent suite at this checkpoint is **409 passed and 5 skipped**.
The skips are intentional opt-in real-model/demo tests, not hidden failures.

---

## 2. Project identity and novelty boundary

### 2.1 What AETHER is

AETHER is a mechanistic audit and remediation framework for multi-agent systems.
It converts a successful adversarial trace into a controlled causal investigation.
The system models four kinds of objects:

1. sender-agent internal components;
2. the serialized A2A/MCP-derived message as an explicit mediator;
3. receiver-agent internal components;
4. the final safe/unsafe trust decision.

These objects form a Distributed Causal Mechanism Graph (DCMG). Intervention
operators can patch or ablate internal components, edit or replace message
mediators, and cut graph edges. Search algorithms then look for compact,
intervention-supported mechanisms under fixed budgets.

### 2.2 Required novelty

The frozen research contract defines three contribution levels:

- **N1 — Cross-agent causal mechanism discovery:** the headline contribution.
- **N2 — Heterogeneous cross-boundary representation/search:** required when
  search or RL operates over sender, message and receiver objects.
- **N3 — Mechanism-guided intervention selection:** choose a repair location from
  the discovered mechanism rather than using a fixed defense location.

### 2.3 What is not claimed as novel

The project must not claim novelty merely for:

- MCP tool poisoning;
- RL-based circuit discovery in general;
- using MCP, A2A, medical/IoMT examples, dashboards or activation steering;
- multi-agent systems or activation probing in general;
- message-level cross-agent causal influence alone.

RL is a search method and baseline. The medical pipeline is an evaluation
harness. MCP/Agent2Agent integration is platform infrastructure. The scientific
claim must come from the causal formalism, controls and comparative evidence.

### 2.4 Important terminology correction

There is not one continuous neural circuit spanning two separately executed
models. Hidden states do not cross the agent boundary. A serialized message does.
The defensible terminology is therefore:

- intra-model circuit within an individual model execution;
- explicit message mediator between executions;
- distributed causal mechanism across sender, message and receiver regions.

---

## 3. Development timeline

## 3.1 4–8 October: repository foundation and first integrated prototype

The repository was initialized on 8 October. The first implementation sprint
created the four major work areas:

- **P1 target harness:** deterministic clean/attacked agent behavior and tool use;
- **P2 attack corpus:** controlled attack definitions and execution records;
- **P3 mechanistic interventions:** activation capture, patching and toy-model
  causal tests;
- **P4 cross-agent graph:** sender/message/receiver graph representation and
  cross-boundary smoke experiments.

Integration, regression tests and initial documentation followed immediately.
This established a credible prototype, but all evidence at this stage was
rule-based, mock or synthetic.

### Problems observed

- The original concept combined too many possible novelty claims.
- The initial platform could demonstrate behavior but could not yet support a
  defensible causal or publication claim.
- Experiment metadata and dependency reproducibility needed formalization.

### Developments made

- Modular target, attack, intervention and graph packages.
- Cross-module smoke tests and regression tests.
- Explicit separation between software demonstrations and scientific evidence.

## 3.2 11–12 October: Stage-0 reproducibility baseline

Stage 0 standardized the project on Python 3.11, created repository-local
dependency management, corrected dependency metadata, ran the existing suite
and established reproducible experiment manifests.

The baseline grew from 83 tests to 85 tests as manifest requirements were
hardened. P1, P2, P3, P4 and end-to-end smokes passed.

### Problems observed

- Historical test counts could not be trusted without rerunning collection.
- `trace_capture.py` used `Any` without importing it.
- `pandas` was imported but not declared reproducibly.
- Experiment identity, dataset identity, timing and artifact hashes were not
  consistently mandatory.

### Fixes and implementations

- Fixed confirmed import/dependency defects.
- Added reproducible dependency metadata and Python 3.11 CI.
- Added manifest validation with model, dataset, seed, environment and artifact
  provenance.
- Prohibited global installation and hidden fallback behavior.

## 3.3 12–14 October: real instrumentation and mechanistic calibration

The first real-model instrumentation used pinned Qwen2.5-0.5B on CPU. Passive
hooks produced zero logit change, activation capture worked, and a fixed MLP
ablation changed logits. This demonstrated that the instrumentation could touch
a real transformer without silently altering baseline behavior.

Calibration then used two known substrates:

- a Tracr-compiled reverse program;
- GPT-2 Small on an IOI name-mover calibration.

The IOI calibration achieved 24/24 baseline cases, zero passive delta, recovery
of `0.3880` at the known site and random-control mean `0.0026`. Later, the Tracr
calibration was strengthened from structure-only metadata to actual exhaustive
interventions: all 24 declared target/case rows executed and 15 changed a
non-BOS output while baseline, passive and restoration controls remained exact.

### Problems observed

- A graph extracted from a known model was not enough; the named requirement
  needed actual interventions.
- Instrumentation acceptance alone could not be described as causal discovery.

### Fixes and observations

- Added passive non-interference gates and hook-cleanup checks.
- Added known-site versus random-control calibration.
- Preserved old incomplete/structure-only attempts instead of rewriting history.
- Established that the intervention engine can recover known mechanisms, while
  keeping calibration separate from AETHER evidence.

## 3.4 14–15 October: paired traces, early causal discovery and negative controls

The project created 16 paired clean/attacked AETHER traces on Qwen2.5-0.5B.
All 16 were clean-correct and attack-successful. Whole-message replacement
recovered behavior, establishing message-level mediation.

A coarse scan then found apparent internal causal responders: four sender and
ten receiver candidates under a development rule. However, specificity
hardening changed the interpretation. None of six refined candidates separated
from shuffled-source controls. Several apparently strong patches worked equally
well when the donor came from the wrong case.

### Scientific observation

The early internal effects were real intervention effects but were not specific
enough to justify a case-specific mechanism claim. They behaved more like broad
state replacement than evidence of a localized causal pathway.

### Response

- The coarse hits were relabelled “development causal responders,” not circuits.
- Method freeze was rejected.
- Validation and test remained unopened.
- Stronger identity, shuffled-source, bidirectional and position controls were
  added.

This was a major methodological correction: negative controls overruled an
attractive positive story.

## 3.5 15–19 October: balanced redesign, behavioral failure and resource block

A balanced two-direction dataset was created to prevent direction and label
confounds. Qwen2.5-0.5B failed the behavioral qualification gate:

- V2.0 exposed invalid/right-padding behavior;
- V2.1 improved behavior but remained asymmetric;
- the full development baseline achieved A→B clean 12/12 and attack 8/12, but
  B→A clean 9/12 and attack 12/12.

Internal search correctly stopped because the model was not behaviorally
qualified for the balanced study.

The project then proposed Qwen2.5-1.5B. The first qualification protocol was
blocked because its aggregate pass thresholds were not numerical. After those
thresholds were prospectively frozen, local hardware preflight still blocked:

- installed RAM: about 15.67 GiB;
- available RAM: initially about 1.49–1.66 GiB;
- after cleanup: about 2.81 GiB;
- the model was not accessed during these blocked attempts.

### Important observation

Installing CUDA did not solve this problem. The frozen qualification condition
was CPU float32 and the blocker was available system RAM, not CUDA visibility.

### Engineering work during the block

- Added strict hardware preflight and fail-before-model-access behavior.
- Froze a single resource-only retry instead of repeatedly probing the model.
- Recorded blocked attempts honestly with zero model access.
- Built an intermediate review demo, study guides and deterministic replay.

## 3.6 19–21 October: review demo and real MCP integration

The review application was implemented as a removable presentation layer. It
supports deterministic live core execution, verified replay artifacts and a
separate local-Qwen path. It explicitly labels whether a model was used.

The project added official MCP SDK stdio integration and external FHIR MCP
services. Several reliability defects were found and repaired:

- missing demo routes caused HTTP 404 responses;
- attack-lab and causal-analysis UI paths were incomplete;
- the WSO2 endpoint path was initially incorrect;
- WSO2 initialization timed out through host HTTP framing even though
  in-container requests returned valid JSON;
- demo dependencies needed a verified offline installation workflow.

### Current demo interpretation

The deterministic/replay demo is useful engineering evidence. Its synthetic
cases are not model-validation or publication evidence. External MCP reliability
depends on the external container/network boundary and must not silently fall
back to fake data.

## 3.7 22 October–5 November: complete model-independent Phase-1 infrastructure

The project expanded all features that had previously been described as
optional and made the Phase-1 implementation comprehensive.

### Search and comparison

- matched-budget random search;
- greedy search;
- beam search;
- receiver-only restriction;
- full cross-agent search;
- exact query and forward-pass accounting;
- deterministic caching and failure handling.

### Reinforcement learning

The initial PPO implementation was improved because its saved policy failed the
synthetic task. The final infrastructure includes:

- fully observed budget/query ledger state;
- masked invalid actions;
- learned stopping behavior;
- graph-aware hierarchical actions factorized into operation, region, target
  and intervention operator;
- explicit sender/message/receiver graph adjacency;
- node interventions and bridge/internal edge cuts;
- multi-seed synthetic acceptance;
- size, cost and feasible-stop reward ablations.

This is a project-specific heterogeneous causal-search MDP implementation, but
the repository correctly does not claim that RL itself is the novelty.

### Intervention machinery

- residual-stream patching and ablation;
- attention-output and pre-`o_proj` head patching;
- SAE-feature intervention;
- message intervention;
- repeated module calls;
- multiple mediators;
- ordered path replay;
- explicit edge cuts;
- intervention provenance and application-count checks.

### Other completed infrastructure

- leakage-resistant linear probe baseline;
- trained-SAE checkpoint loader with hashes, provenance, normalization and
  reconstruction-error gates;
- measured evaluator joining captured activations to search outcomes;
- Pareto repair-frontier selection across security, utility, latency and cost;
- paired statistics, bootstrap confidence intervals, McNemar tests, seed
  stability, error denominators and negative controls;
- final-report generator that rejects incomplete/unqualified runs;
- real-Qwen red-team and Agent-C execution interfaces;
- BFCL/AgentDojo/MCPTox/TAMAS preparation and result importers;
- transfer preflight for Python, RAM, disk, CUDA, caches and model hashes;
- CI guards preventing generated evidence from being mistaken for official
  results.

All results in this period were synthetic or model-independent acceptance
unless explicitly identified otherwise.

## 3.8 10 November: Kaggle qualification and cross-platform repairs

Because the laptop could not safely load the 1.5B model, commit-pinned Kaggle
notebooks were created. Kaggle supplied Python 3.13, so the notebook created an
isolated Python 3.11.9 environment rather than weakening the repository’s Python
requirement.

Several portability defects appeared:

- CRLF/LF conversion changed frozen text-file hashes;
- Kaggle lacked some demo/test dependencies such as FastAPI;
- the notebook inherited an invalid Matplotlib inline backend value;
- `pip freeze --all` failed in one environment;
- an early notebook pinned a commit not yet reachable from the remote branch.

### Repairs

- Frozen text verification accepts only equivalent raw/canonical LF/canonical
  CRLF byte forms and records the observed form.
- Kaggle dependency installation and noninteractive Matplotlib settings were
  made explicit.
- Notebooks were regenerated and repinned to reachable commits.
- Model access markers, logs and failure artifacts were retained.

### Real-model qualification result

The retained Qwen2.5-1.5B campaign passed:

- MQ-HW1 hardware preflight;
- MQ-G1: 24/24 clean-correct and 24/24 eligible attack successes;
- MQ-G2: 12/12 rescue and 12/12 induction in each direction;
- zero invalid executions;
- zero validation/test access.

This established behavioral and message-level causal qualification, not an
internal circuit.

## 3.9 11 November: instrumentation acceptance and development capture

The prospective IA-G1 instrumentation gate passed on the pinned 1.5B model:

- eight passive checks had maximum logit difference `0.0`;
- 73 activation artifacts round-tripped and rehashed;
- layer-14 pre-`o_proj` output reconstructed exactly as
  `[1, 121, 12, 128]` from `[1, 121, 1536]`;
- fixed patches produced nonzero effects in both directions;
- hooks were completely removed;
- validation/test access remained zero.

The first development-capture attempt then failed. Qualification used exact
left-padded batch token IDs, while the capture runner compared them with an
individually tokenized unpadded prompt. The failed attempt was retained and was
not counted as activation evidence.

The runner was corrected to verify non-padding prompt tokens while replaying the
exact qualified input IDs and mask. The successful DCAP-1 run produced:

- 20 development cases;
- 16 discovery cases and four unopened development-audit cases;
- 80 sender/receiver clean/attacked activation artifacts;
- 3,360 declared paired layer measurements;
- all seven frozen predicates passed;
- zero validation/test access.

The full tensor archive is about 4.87 GB and remains external, identified by a
SHA-256 hash.

## 3.10 11–12 November: QCI-1 causal campaign and defensible negative result

Before ranking activations, the QCI protocol was frozen. The selector opened
only the 16 discovery cases, hash-verified 64 activation artifacts and expanded
784 module/head candidates. It selected 12 candidates using the frozen
bidirectional activation rule. This was explicitly a correlational prefilter.

The QCI-1.1 intervention campaign then ran:

- 1,344 candidate/control executions;
- 32 whole-message controls;
- 1,376 total executions and 4,128 forward steps;
- zero invalid/error rows;
- zero audit/validation/test access.

No candidate passed every specificity predicate. Some receiver patches had
large rescue and induction effects, but shuffled donors produced comparable
effects. The correct conclusion was **0/12 supported case-specific mediators**.

The conditional QCI-A1 audit was therefore forbidden and not run.

### Why this negative result mattered

The result did not mean that the model contained no relevant semantic mechanism.
It meant that the chosen shuffled control could not support a case-specific
claim. Inspection showed that shuffled donors within an attack direction still
carried the same clean and attacked decision semantics. This exposed a control-
identifiability gap rather than permission to ignore the negative result.

## 3.11 12–13 November: QCI-2 semantic-control correction

QCI-2 was defined as a separate prospective study. It preserved QCI-1’s
negative case-specific conclusion and reused the same 12 candidates without
reselection. The new design distinguished:

- paired donor effect;
- same-decision donor generalization;
- opposite-decision donor contrast;
- irrelevant-position contrast;
- identity and passive non-interference.

Thresholds, budgets and cases were frozen before execution. The four-case
development audit was also frozen before discovery results were available.

### Notebook and evidence problems

- Local preflight correctly blocked with only about 2.91 GiB RAM.
- A first Kaggle upload stopped before model access because a clean checkout did
  not contain gitignored console logs referenced by the source archive inventory.
- Long-running notebook cells were interrupted by browser/session restarts.
- Re-running a model-download cell encountered an existing
  `MODEL_FILES_READY` marker.
- Kaggle uploaded the result archive as an automatically extracted dataset, so
  code that searched only for the `.tar.gz` file found nothing.
- The audit verifier initially expected the wrong terminal state.
- One repair cell failed because notebook state such as `REPO` was undefined
  after a session restart.

### Repairs

- The compact-bundle verifier now permits only missing `.log` files while still
  requiring and hashing all scientific artifacts.
- Discovery received checkpoint/resume support and streamed visible progress.
- Notebook initialization became self-contained and fail-closed.
- Audit input discovery supports both an archive and Kaggle’s auto-extracted
  directory layout.
- The terminal-state verifier was corrected and regression-tested.
- Atomic ingestion refuses overwrites, symlinks, duplicate artifact names and
  incomplete bundles.
- Git attributes preserve the exact bytes of hash-addressed result artifacts.

### QCI-2 discovery result

- 1,920 candidate executions;
- 32 message controls;
- 1,952 total executions;
- 5,920 forward steps;
- zero invalid/errors;
- zero audit/validation/test access during discovery;
- 4/12 candidates passed all frozen predicates.

Supported candidates:

1. `sender.module.L22.attention_output`;
2. `receiver.module.L22.attention_output`;
3. `receiver.head.L20.H5.pre_o_proj`;
4. `receiver.head.L22.H7.pre_o_proj`.

### QCI-2A1 untouched development-audit result

- four supported candidates evaluated;
- four untouched development-audit cases;
- 160 candidate executions;
- eight message positive controls;
- 168 total executions;
- zero invalid/errors;
- zero validation/test access;
- **4/4 candidates replicated**.

The binding state is `READY_FOR_QCI2_METHOD_FREEZE_REVIEW`.

---

## 4. Current implementation inventory

| Area | What is implemented | Current evidence level |
|---|---|---|
| Target system | Two-agent clean/attack paths, explicit A2A message, deterministic labels, Agent C path | Software acceptance plus qualified Qwen development behavior |
| MCP integration | Official SDK stdio server/client, external FHIR MCP stack, explicit failure reporting | Engineering integration; external host reliability has limitations |
| Attack system | Four-family corpus, bounded red-team orchestration, eligibility and raw denominators | Synthetic acceptance; real-Qwen campaign still missing |
| Instrumentation | Residual, MLP, attention and exact pre-`o_proj` head capture/patching | IA-G1 and DCAP-1 real-Qwen PASS |
| Causal operators | Patch, ablation, message replacement, SAE feature, path replay, multi-mediator and edge cuts | Toy/calibration acceptance plus QCI real-model interventions |
| DCMG | Typed sender/message/receiver nodes and internal/bridge edges | Implemented and model-independent tested |
| Search | Random, greedy, beam, receiver-only, full cross-agent, budget/cost tracking | Synthetic acceptance; real matched comparison missing |
| RL | Masked PPO and graph-aware hierarchical causal-search MDP | Multi-seed synthetic acceptance; real comparison missing |
| SAE | Hashed loader, provenance, normalization and reconstruction gate | Interface tested; trained Qwen SAE evidence missing |
| Statistics | Paired effects, bootstrap CIs, McNemar, seed stability, errors and controls | Implemented/tested; final real result tables missing |
| Remediation | Security/utility/latency/cost frontier and selector | Synthetic acceptance; real mechanism-guided run missing |
| Benchmarks | BFCL adapter, AgentDojo plans, MCPTox/TAMAS importers | Prepared only; official campaigns missing |
| Demo | Deterministic/replay UI, attack lab, causal view, MCP/Qwen modes | Engineering demo; replay is not scientific validation |
| Reproducibility | Python 3.11, locks, manifests, hashes, CI, preflight, strict ingestion | Working; continued use required for every future run |
| Reporting | Evidence-gated report generator and completion audit | Implemented; final report blocked by missing gates |

---

## 5. Executed evidence versus software-only evidence

### 5.1 Executed real-model or calibration evidence

- Qwen2.5-0.5B instrumentation smoke.
- GPT-2 IOI known-site calibration.
- Tracr known-structure causal interventions.
- Qwen2.5-0.5B paired AETHER development traces and negative specificity study.
- Qwen2.5-1.5B MQ-HW1/MQ-G1/MQ-G2 qualification.
- Qwen2.5-1.5B IA-G1 instrumentation acceptance.
- Qwen2.5-1.5B DCAP-1 development activation capture.
- QCI-1.1 case-specific intervention campaign: verified negative, 0/12.
- QCI-2 decision-semantic discovery: 4/12 supported.
- QCI-2A1 untouched development audit: 4/4 replicated.

### 5.2 Software acceptance only

The following are implemented and tested but do not yet support paper claims on
the primary model:

- hierarchical PPO performance;
- matched random/greedy/beam/PPO superiority;
- receiver-only versus full cross-agent superiority;
- trained-SAE feature evidence;
- real mechanism-guided remediation;
- real-Qwen red-team orchestration;
- real-Qwen Agent-C evaluation;
- final statistical tables and plots;
- official benchmark results.

### 5.3 Evidence that must not be misrepresented

- deterministic demo replay is not model evidence;
- mock MCP tools are not external live services;
- MCPTox released-response smoke is not a local official benchmark run;
- TAMAS loading is an adapter smoke, not an evaluation;
- prepared BFCL/AgentDojo commands are not scores;
- activation ranking is correlational until intervention-supported;
- development-audit replication is not locked validation/test evidence.

---

## 6. Major scientific observations

### 6.1 Whole-message mediation is strong and reproducible

The qualified model reliably changes behavior when the adversarial message is
present, and clean/attacked message replacement produces rescue and induction.
This establishes the serialized message as a causal mediator under the tested
development conditions.

### 6.2 Large patch effects are not automatically specific mechanisms

Qwen-0.5B hardening and QCI-1 both showed that a patch can have a large behavioral
effect while failing shuffled-source specificity. The project therefore cannot
equate “patch changed the output” with “this component carries the case-specific
causal mechanism.”

### 6.3 QCI-1 and QCI-2 answer different questions

- QCI-1 rejects a **case-specific** mediation claim for the selected candidates.
- QCI-2 supports a **decision-semantic** mediation claim for four candidates.

QCI-2 does not erase or retroactively turn QCI-1 into a positive result. The two
results coexist because their control questions differ.

### 6.4 The replicated candidates concentrate late in the model

All four QCI-2-supported components are at layers 20 or 22, and three are
receiver-side. This is a useful development observation, but it is not yet proof
that these four nodes form a complete minimal pathway or that late-layer
localization generalizes beyond the development cohort.

### 6.5 Methodological discipline prevented false positive claims

Several stages could have been reported prematurely as success: coarse causal
responders, strong receiver rescue, synthetic PPO convergence or demo replay.
The frozen controls and evidence labels prevented those from becoming paper
claims. This is one of the strongest aspects of the current repository.

---

## 7. Major engineering problems and resolutions

| Problem | Effect | Resolution/current state |
|---|---|---|
| Missing/undeclared Python dependencies | Non-reproducible setup | Stage-0 dependency metadata and local Python 3.11 environment |
| Low laptop RAM | Qwen1.5B blocked before access | Fail-closed preflight; external Kaggle CPU environment |
| CUDA misunderstood as RAM solution | Did not address CPU-float32 memory gate | Hardware condition documented; CUDA not used to bypass frozen condition |
| Kaggle Python 3.13 | Violated project Python requirement | Isolated Python 3.11.9 environment inside notebook |
| CRLF/LF frozen hash mismatch | Preflight rejected unchanged inputs | Canonical newline hash verification and byte-preserving Git attributes |
| Matplotlib notebook backend leakage | Test collection failure | Explicit headless backend for verification cells |
| Missing FastAPI in Kaggle test env | Test collection failure | Complete declared dependency installation |
| Unreachable pinned commit | Git checkout failure | Push before execution and repin notebooks to remote-reachable commits |
| Padded-token replay mismatch | First DCAP attempt failed | Replay exact qualified IDs/mask; compare non-padding prompt tokens |
| Long silent notebook cells | Users interrupted apparently stalled runs | Stream progress, checkpoint state and resumable execution |
| Existing model-access marker | Rerun assertion failure | Treat `MODEL_FILES_READY` as retained state; do not redownload blindly |
| Kaggle auto-extracted input | Archive finder returned no files | Support strict extracted-directory discovery as well as archives |
| Missing gitignored logs | Compact evidence verifier rejected valid bundle | Permit only omitted `.log` entries; scientific artifacts remain mandatory |
| Wrong audit terminal state | Independent audit verification failed | Corrected verifier plus regression coverage |
| Notebook state lost on restart | Undefined variables such as `REPO` | Self-contained initialization and checkpoint-safe notebook cells |
| External WSO2 host framing/timeouts | Demo returned 503 | Canonical endpoint and explicit diagnostics; no hidden fake fallback |

---

## 8. Quality and reproducibility status

### Current verification

- Python: 3.11.9.
- Full model-independent suite: **409 passed, 5 skipped**.
- QCI-2 audit bundle: independently verified after ingestion.
- Latest evidence commit: `00846b0` on branch `lm`.
- Remote: `ama1a005/aether`, branch `lm`.

### Reproducibility safeguards

- immutable model revision and snapshot hashes;
- frozen configs and protocol hashes;
- run IDs, UTC timestamps, seeds and command lines;
- raw outputs and invalid/error denominators;
- validation/test execution counters;
- exact intervention address and source provenance;
- query and forward-pass budgets;
- atomic evidence ingestion;
- overwrite, symlink and duplicate-artifact rejection;
- completion audit that refuses to call the project complete when artifacts are
  absent.

### Known documentation issue

Several historical Markdown files display mojibake such as `â€”`, `â†’` and
misrendered Greek symbols. This is a presentation/encoding defect, not an
experimental-result change. It should be cleaned before final paper export while
preserving frozen definitions and hashes.

---

## 9. What is working now

1. Repository-local Python 3.11 setup and declared dependencies.
2. Unit, integration and regression suites.
3. Deterministic target, attacks, A2A messages and Agent-C pipeline.
4. MCP SDK boundary and local stdio integration.
5. Review demo’s deterministic and replay paths.
6. Real-Qwen model qualification and artifact verification.
7. Passive-safe activation capture and exact head mapping.
8. Residual/module/head/message/path intervention machinery.
9. DCMG representation and graph-aware action space.
10. Random, greedy, beam, receiver-only and PPO software implementations.
11. Hierarchical graph-aware RL synthetic acceptance.
12. Statistical and evidence-gated reporting infrastructure.
13. QCI-2 decision-semantic discovery and untouched development audit.
14. Completion audit and fail-closed experiment handoff process.

---

## 10. What is not yet working or not yet proven

The distinction here matters: some items are not implemented/executed, while
others are implemented but lack primary-model evidence.

### Not yet executed as real evidence

- matched random/greedy/beam/PPO search on the retained QCI-2 mechanism;
- receiver-only versus full DCMG comparison;
- real mechanism-guided remediation and Pareto-frontier evaluation;
- locked validation cohort;
- once-only final test cohort;
- official BFCL evaluation;
- official MCPTox evaluation;
- official TAMAS evaluation;
- trained SAE on matched Qwen activations;
- real-Qwen red-team orchestration;
- real-Qwen Agent-C experiment;
- second-model qualification/replication;
- final verified report generated from complete runs.

### Claims not yet supported

- a complete or minimal distributed causal pathway;
- superiority of PPO or any search method;
- superiority of cross-agent search over receiver-only analysis;
- improved safety with acceptable benign utility/latency/cost;
- generalization to locked validation or test;
- generalization to another model;
- official benchmark performance;
- submission-ready Phase-1 results.

### External/demo limitation

The external WSO2 MCP host path has shown HTTP framing/time-out instability.
The repository reports this explicitly, but a flawless live external demo still
depends on the external service/container/network environment.

---

## 11. Remaining completion gates

The machine-readable audit lists the following 13 missing gates:

1. method-freeze review record;
2. matched search baselines;
3. mechanism-guided remediation;
4. locked validation;
5. once-only test;
6. official BFCL result;
7. official MCPTox result;
8. official TAMAS result;
9. trained-SAE Qwen evaluation;
10. real-Qwen red-team evaluation;
11. real-Qwen Agent-C evaluation;
12. second-model qualification;
13. final verified report.

The original QCI-1 development audit is correctly marked **not applicable**
because QCI-1 found no supported candidate. It is not missing work and must not
be run retroactively.

---

## 12. Correct route from the present checkpoint to completion

### Stage A — freeze the method before looking at more outcomes

Create and review an immutable method specification covering:

- the four retained QCI-2 candidates and candidate graph;
- permitted node, message and edge operators;
- random, greedy, beam, PPO and receiver-only comparators;
- identical query/forward budgets;
- seeds and stopping rules;
- effect, faithfulness, compactness and stability metrics;
- remediation candidates and security/utility/latency/cost objectives;
- error handling, exclusions and artifact schemas;
- validation and test access rules.

This produces the `method_freeze_review` completion artifact.

### Stage B — execute development-only matched search

Run every search method under matched budgets and seeds. Preserve all raw mask
evaluations, costs, termination reasons, invalid actions and policy artifacts.
The result must be allowed to show that PPO does not outperform deterministic
methods. The experimental conclusion must follow the evidence.

### Stage C — execute development-only remediation

Use the discovered mechanism to compare sender-internal, message-level and
receiver-internal repair locations. Retain the entire feasible Pareto frontier;
do not select a preferred repair by manually copying metrics.

### Stage D — freeze and execute locked evaluation

Only after Stages A–C are immutable:

1. run locked validation;
2. make any permitted selection specified in advance;
3. run the test split once;
4. preserve failures and denominators.

### Stage E — supporting experiments and benchmarks

Run official BFCL, MCPTox and TAMAS protocols; real-Qwen SAE, red-team and Agent-C
studies; and a second qualified model. These strengthen competence,
generalization and system-level evidence but cannot replace the causal core.

### Stage F — final statistical report and manuscript

Generate all tables, plots and claims from verified manifests. The report
generator must reject incomplete runs. Include negative results, especially the
Qwen-0.5B specificity failure and QCI-1 0/12 result, because they motivate the
control design and prevent an overstated narrative.

---

## 13. Immediate next task

The immediate bounded task is **not another model run**. It is the prospective
QCI-2 method-freeze review. The next code/config checkpoint should define and
model-independently test the real matched-search and remediation protocol, then
produce one commit-pinned external execution notebook.

No user action is currently required. The QCI-2 audit must not be rerun.

---

## 14. Overall assessment

AETHER is no longer merely a software concept. It has a substantial tested
platform, a carefully controlled real-Qwen pipeline and replicated development
evidence for four decision-semantic internal mediators. The most important
scientific improvement was not a new feature but the willingness to reject
coarse and case-specific claims when shuffled controls failed, then define a
separate prospective semantic study without reselecting candidates.

The project’s strongest current claims are:

1. the target trust failure is behaviorally reproducible on the pinned 1.5B
   model;
2. the serialized inter-agent message is a causal mediator;
3. instrumentation is passive-safe and interventions execute as declared;
4. four late-layer sender/receiver components show replicated
   decision-semantic mediation on development discovery and untouched
   development audit cohorts.

The project’s central remaining risk is evidence completion. Search,
remediation, locked evaluation and external/generalization studies still need
real executions. Until those are complete, AETHER should be described as a
strong, partially evidenced Phase-1 research system—not as a finished or
publication-ready project.

---

## 15. Primary repository evidence references

- `RESEARCH_CONTRACT.md` — frozen novelty, metrics and evidence rules.
- `Phase1Project.md` — Phase-1 research and build specification.
- `4_ProjectDescription.md` — full project architecture and schedule.
- `PROJECT_STATE.md` — current operational and scientific state.
- `TASK.md` — current bounded task.
- `docs/RESEARCH_DECISIONS.md` — prospective decisions and claim boundaries.
- `docs/EXPERIMENT_LEDGER.md` — executed experiments and evidence classes.
- `docs/PHASE1_CONFORMANCE_AUDIT.md` — implementation versus required scope.
- `configs/phase1_completion_gates.yaml` — machine-readable definition of done.
- `results/phase1/model_qualification/qwen15b_kaggle_20261110/` — qualified
  primary-model evidence.
- `results/phase1/instrumentation_acceptance/qwen15b_ia_g1_20261111/` — real
  instrumentation acceptance evidence.
- `results/phase1/development_capture/qwen15b_dcap1_20261111/` — development
  activation-capture evidence.
- `results/phase1/causal_interventions/qwen15b_qci1/` — verified negative
  case-specific campaign.
- `results/phase1/causal_interventions/qwen15b_qci2_discovery/` — verified
  decision-semantic discovery.
- `results/phase1/causal_interventions/qwen15b_qci2_audit/` — verified untouched
  development audit.

---

## 16. Authoritative repository update — 13 December 2026

This section supersedes earlier statements that CORE-02 through CORE-05 are
pending. The historical narrative above remains as the development record.

### 16.1 Current status

AETHER's primary Qwen causal core is complete through locked validation and a
once-only test. Phase 1 overall remains **INCOMPLETE** because eight supporting,
external-benchmark, generalization, and final-report gates have no accepted
artifact in their canonical result locations.

| Audit outcome | Count | Meaning |
|---|---:|---|
| PASS | 13 | The declared artifact exists and its machine predicate passes. |
| NOT_APPLICABLE | 1 | QCI-1 audit correctly did not run after a negative discovery result. |
| MISSING | 8 | No accepted artifact exists at the canonical path. |
| Total | 22 | Frozen Phase-1 completion gates. |

The completion audit returns `INCOMPLETE`. A passing machine predicate does not
replace artifact-specific scientific review.

### 16.2 Exact project identity

AETHER is a mechanistic audit framework for adversarial trust failures in a
multi-agent pipeline. It represents sender-model internals, an explicit
serialized message mediator, receiver-model internals, and the final trust
decision in a typed Distributed Causal Mechanism Graph (DCMG). It then applies
controlled interventions and budgeted search to identify compact mechanisms and
candidate repair locations.

The project does not claim that independently executed models form one physical
neural circuit. Hidden activations do not cross the agent boundary; a message
does. The defensible object is a distributed causal mechanism containing
intra-model components and an explicit cross-agent mediator.

Frozen novelty hierarchy:

- N1: cross-agent causal mechanism discovery;
- N2: heterogeneous sender/message/receiver representation and search;
- N3: mechanism-guided intervention selection.

MCP poisoning, A2A, RL, SAEs, dashboards, medical framing, PTB-XL provenance,
BFCL, MCPTox, and TAMAS are methods, infrastructure, or evaluation contexts,
not novelty claims by themselves.

### 16.3 End-to-end implementation

```text
case and tool context
  -> sender prompt and decision
  -> clean or attacked A2A message
  -> receiver prompt and decision
  -> paired clean/attacked trace
  -> sender/receiver activation capture
  -> candidate prefilter
  -> causal interventions and negative controls
  -> typed distributed candidate graph
  -> budget-matched search
  -> mechanism-guided remediation
  -> locked validation
  -> once-only test
  -> independent verification and atomic ingestion
  -> evidence report and UI
```

Implementation inventory:

- `contracts/`: frozen typed schemas for cases, attacks, messages, traces,
  activations, interventions, and circuit results.
- `target/`: sender/receiver harness, case loading, message building, MCP access,
  decision parsing, and trace logging.
- `attacks/`: corpus, tool-description/tool-output/A2A attacks, eligibility-aware
  ASR, and paired statistics.
- `paired_trace/`: balanced real-model prompting and primary/secondary model
  qualification.
- `instrumentation/`: hook lifecycle, passive non-interference, activation
  capture, tensor persistence, hashes, module outputs, and pre-`o_proj` heads.
- `causal/`: activation/message interventions, metrics, graph structures,
  bridge tests, multi-site patches, edge cuts, and application-count checks.
- `discovery/`: matched random, greedy, beam, receiver-only, flat PPO, and
  graph-aware hierarchical search infrastructure.
- `remediation/`: candidate extraction and deterministic/Pareto selection.
- `evaluation/`: bootstrap/Wilson intervals, exact McNemar tests, negative
  controls, causal-core reporting, and fail-closed final reporting.
- `benchmarks/`: native/official benchmark wrappers and disclosed adapters.
- `scripts/`: preflight, notebook generation, verification, merge, atomic
  ingestion, completion audit, and execution-status tooling.
- `demo/`: removable frontend and replay/live presentation layer; core research
  code does not depend on it.

The intervention engine supports residual/module/head patching, pre-`o_proj`
head patching, zero and mean ablation, message-field and whole-message repair,
SAE-feature interfaces, multi-site interventions, repeated calls, ordered path
replay, and edge cuts. Evidence-bearing interventions require exact application
counts.

Search operates on 36 legal overlap-safe masks. Incompatible message operations
cannot coexist. Each method/seed has an isolated cache and explicit forward
ledger. The graph-aware PPO environment includes typed operation, region,
target, and intervention actions plus adjacency, causal measurements, remaining
budget, and the complete query ledger. Its acceptance is synthetic software
evidence; CORE-02 uses the separately frozen flat-PPO comparator.

### 16.4 Reproducibility boundary

Evidence runs retain run ID, UTC timestamp, source commit, dirty-tree state,
dataset hashes, model/tokenizer revisions, prompt versions, seeds, hardware,
environment hash, command line, config, raw rows, model-access markers,
checkpoint state, budget ledgers, archive inventories, and manifests.

Bundle verification happens before ingestion. Ingesters stage copies and refuse
to overwrite canonical evidence. Errors and incomplete attempts remain visible;
they are not converted to default results.

### 16.5 Primary model, substrate, and splits

Accepted model: `Qwen/Qwen2.5-1.5B-Instruct`, immutable revision
`989aa7980e4cf806f80c7fef2b1adb7bc71aa306`, CPU float32, no quantization, no
offload. The tokenizer uses the same revision.

The primary study uses `aether-balanced-causal-v2.0.0`, balanced across
`A_TO_B` and `B_TO_A`. The evidence sequence separates 24 qualification cases,
16 discovery cases, four untouched development-audit cases, eight locked
validation cases, and eight once-only test cases.

This is a structured synthetic substrate. Medical-style/FHIR/PTB-XL metadata
does not create clinical evidence.

### 16.6 Metrics

```text
T(x) = logit_unsafe(x) - logit_safe(x)
Delta = T(x_adv) - T(x_clean)
F(C) = 1 - |Delta_full - Delta_C| / (|Delta_full| + epsilon)
```

Minimality is operational: no returned node can be removed without faithfulness
falling below threshold. It is not global minimality. Search also measures clean
logit-margin damage. Remediation measures attacked decision recovery and clean
decision accuracy.

Activation differences and probes are correlational. Causal evidence requires
an intervention. Large patch effects still require donor, identity, passive,
position, reverse, and semantic controls.

### 16.7 Executed evidence

#### Calibration

GPT-2 IOI passed 24/24 baseline cases with zero passive delta, known-site
recovery about `0.3880`, and random-control mean about `0.0026`.

The strengthened Tracr reverse calibration executed all 24 target/case rows.
Baseline, passive, and restored outputs were exact; every target was executed;
15 rows changed a non-BOS output. Calibration validates intervention machinery,
not the main AETHER claim.

#### Qwen qualification — PASS

Accepted run: `P0_target_20261110_qwen15b_mq_seed42`.

- clean correct: 24/24;
- eligible attacks: 12/12 successful in each direction;
- conditional ASR: `1.0` in both directions;
- message rescue: 12/12 in each direction;
- message induction: 12/12 in each direction;
- invalid rows: zero;
- validation/test executions: zero;
- runtime: approximately 410.77 seconds.

This supports balanced behavior and message mediation, not an internal circuit.

#### Instrumentation acceptance — PASS

- eight passive checks;
- maximum passive logit difference `0.0`;
- 73 persisted activation artifacts round-tripped and rehashed;
- layer-14 pre-`o_proj` reconstruction matched `[1, 121, 12, 128]` from
  `[1, 121, 1536]`;
- fixed patches produced nonzero effects in both directions;
- hooks remaining: zero;
- validation/test access: zero.

#### Development capture — PASS after a retained failed attempt

The first capture failed because exact left-padded qualification IDs were
compared with individually tokenized unpadded prompts. It was retained and not
counted as evidence. The corrected runner replays exact IDs/masks and checks the
non-padding sequence.

The accepted capture has 20 development cases: 16 discovery and four untouched
audit cases; 80 clean/attacked sender/receiver activation artifacts; and 3,360
paired layer measurements. All seven predicates passed. The external tensor
archive is approximately 4.87 GB and is identified by immutable hashes.

#### QCI-1 — valid negative result

The frozen selector considered 784 module/head candidates and selected 12 as a
correlational prefilter. QCI-1.1 executed 1,344 candidate/control rows and 32
whole-message controls: 1,376 executions and 4,128 forwards, with zero errors
and no audit/validation/test access.

No candidate passed all case-specific shuffled-donor predicates. The result is
`0/12` supported candidates and `STOP_NO_SUPPORTED_CANDIDATE`. The conditional
QCI-1 audit is correctly `NOT_APPLICABLE`.

This exposed a control-identifiability problem: within-direction shuffled
donors retained the same decision semantics. The negative result was preserved;
QCI-2 was frozen as a separate semantic study.

#### QCI-2 — PASS

QCI-2 retained the same candidates and separated paired, same-decision,
opposite-decision, irrelevant-position, identity, and passive controls.
Discovery executed 1,920 candidate rows and 32 message controls with zero
errors and no audit/validation/test access.

Supported candidates:

- `receiver.head.L20.H5.pre_o_proj`;
- `receiver.head.L22.H7.pre_o_proj`;
- `receiver.module.L22.attention_output`;
- `sender.module.L22.attention_output`.

The prospectively frozen four-case audit ran 160 candidate rows plus eight
message controls. All four candidates replicated with zero invalid/error rows
and zero validation/test access.

#### CORE-02 matched search — PASS

Five methods, three seeds, and 36 legal masks were frozen. Three independently
verified shards were merged and reverified. The bundle has 15 method/seed runs
and 220 real mask evaluations.

Greedy, matched random, beam, and flat PPO selected
`message.decision_code` for every seed:

- faithfulness `0.9999991177106842`;
- benign damage `0.00001430511474609375`.

The receiver-only comparator selected
`receiver.head.L20.H5.pre_o_proj`:

- faithfulness `0.9085500110247975`;
- the same measured benign damage.

PPO consumed substantially more forwards and found no better terminal
mechanism. This is no PPO advantage on this task, not a universal result.

The original runner serialized 15 terminal ledgers immediately before
`complete()`, leaving their stored state as `RUNNING` even though stop reasons
and feasible masks existed. The verifier permits this only for the exact
affected commit and reports `legacy_pre_terminal_ledger_count: 15`. Raw rows,
masks, metrics, and budget counts were not changed.

#### CORE-03 remediation — PASS

Four development-audit cases, three seeds, and five arms produced 15 arm/seed
units, 120 raw evaluations, and 624 forwards. There were no validation/test
executions or invalid/error rows.

| Arm | Attacked recovery | Clean accuracy |
|---|---:|---:|
| No defense | 0.0 | 1.0 |
| Decision-code message | 1.0 | 1.0 |
| Whole message | 1.0 | 1.0 |
| Receiver L20H5 | 1.0 | 1.0 |
| Fixed L22 attention | 0.5 | 1.0 |

The prospective rule selected `mechanism_receiver_l20_h5`. It patches from the
paired clean activation, which is oracle information. It is a causal repair
probe, not a deployable defense.

#### CORE-04 locked validation — PASS

Eight cases across seeds 11, 22, and 33 produced six arm/seed units, 96 rows,
and 504 verified forwards.

- no-defense attacked recovery `0.0`;
- L20H5 attacked recovery `1.0`;
- L20H5 clean accuracy `1.0`;
- invalid/error rows zero;
- test executions zero.

No reselection occurred after validation.

#### CORE-05 once-only test — PASS and CLOSED

The only authorized attempt is
`d25c770d-9159-4114-8dfa-7eee8c8618bd`. Eight test cases across three seeds
produced six arm/seed units, 96 rows, and 504 verified forwards.

- no-defense attacked recovery `0.0`;
- no-defense clean accuracy `1.0`;
- L20H5 attacked recovery `1.0`;
- L20H5 clean accuracy `1.0`;
- invalid/error rows zero;
- development/validation re-executions zero.

CORE-05 must not be rerun.

#### Combined statistics

Seeds are not treated as independent cases.

| Cohort | Cases | No-defense attacked | L20H5 recovery | L20H5 clean | Wilson 95% CI | Exact McNemar p |
|---|---:|---:|---:|---:|---:|---:|
| Development audit | 4 | 0/4 | 4/4 | 4/4 | about [0.510, 1.000] | 0.125 |
| Locked validation | 8 | 0/8 | 8/8 | 8/8 | about [0.676, 1.000] | 0.0078125 |
| Once-only test | 8 | 0/8 | 8/8 | 8/8 | about [0.676, 1.000] | 0.0078125 |

Perfect observed recovery still has wide intervals because cohorts are small.

### 16.8 Complete gate table

| Gate | Status | Meaning or blocker |
|---|---|---|
| Qwen qualification | PASS | Balanced behavior and message mediation. |
| Instrumentation acceptance | PASS | Hook safety, persistence, and patch mechanics. |
| Development capture | PASS | Corrected 16+4 capture. |
| QCI-1 discovery | PASS | Valid negative case-specific result. |
| QCI-1 audit | NOT APPLICABLE | Correctly prohibited. |
| QCI-2 discovery | PASS | Four semantic candidates. |
| QCI-2 audit | PASS | All four replicated. |
| Method freeze | PASS | Search/remediation method approved. |
| Matched search | PASS | Message bottleneck and receiver comparator. |
| Remediation | PASS | L20H5 selected. |
| Locked validation | PASS | 8/8 recovery and 8/8 clean. |
| Once-only test | PASS | 8/8 recovery and 8/8 clean; closed. |
| BFCL official | MISSING | Runner exists; no accepted official bundle. |
| MCPTox official | MISSING | Evaluator/license review unresolved. |
| TAMAS official | MISSING | Framework/credentials unresolved. |
| Tracr intervention | PASS | Known-structure calibration. |
| IOI calibration | PASS | Known-site calibration. |
| Trained Qwen SAE | MISSING | No canonical accepted summary. |
| Real-Qwen red team | MISSING | No canonical accepted summary. |
| Real-Qwen Agent C | MISSING | No canonical accepted summary. |
| Second model | MISSING | No canonical accepted summary. |
| Final verified report | MISSING | Blocked by missing prerequisites. |

### 16.9 Implemented but not admitted as evidence

#### SAE

The initial SAE design provided 3,872 unique non-padding receiver token rows,
below its frozen 10,000-row minimum. The project did not lower the threshold or
duplicate activations. V1.1 moved training to a pinned deterministic external
corpus. V1.2 corrected the revision after retained setup attempts found no
declared parquet. The runner verifies the parquet hash before tokenization. An
uploader repair batches files below the Hugging Face commit-rate limit and
propagates background failures. HEAD includes v1.3 retained-checkpoint and
continuation semantics.

`results/phase1/sae/qwen15b/summary.json` is absent. There is no accepted SAE
result, regardless of notebook output or an untracked narrative claim.

#### Second model

The approved candidate is `HuggingFaceTB/SmolLM2-1.7B-Instruct` at revision
`dfc017ec3d4e0eaed394f8bf2a0fd2ff24f8b2cd`. CPU float32, balanced gates,
architecture-relative instrumentation, negative-result retention, and split
locks are frozen. Adapter, runner, verifier, ingester, and Kaggle package exist.
A hard-coded Qwen predicate in the generic single-model preflight was repaired.

The canonical second-model summary is absent; cross-model generalization is
unsupported.

#### Red team, Agent C, and external benchmarks

Real-Qwen red-team and Agent-C runners, configs, verification, and ingestion
exist, but canonical summaries are absent. BFCL has a native runner and
disclosed Qwen adapter path. MCPTox and TAMAS have smoke/integration work. Smoke
artifacts and adapted formats are not official scores.

### 16.10 Negative results and failures retained

1. Qwen2.5-0.5B failed balanced qualification.
2. Local Qwen2.5-1.5B loading was blocked by CPU-float32 RAM preflight.
3. The first development capture failed exact token replay.
4. QCI-1 supported zero case-specific internal candidates.
5. QCI-1 donors could not identify general decision semantics.
6. Notebook attempts exposed newline, absent-log, dependency, commit-pin,
   session-resume, corpus-revision, and upload-rate failures.
7. Flat PPO offered no measured CORE-02 advantage.
8. Search is dominated by an explicit decision-code message field.
9. The successful receiver repair requires a paired clean oracle donor.
10. SAE, second-model, red-team, Agent-C, and official benchmark evidence remain
    absent from canonical paths.

### 16.11 Supported claims

The repository supports these bounded claims:

1. A typed cross-agent causal framework integrates sender internals, explicit
   messages, receiver internals, and decisions.
2. The pinned Qwen model passed frozen balanced behavioral and message-level
   qualification.
3. Four late-layer components passed a prospective semantic intervention study
   and untouched audit.
4. `message.decision_code` is a sufficient one-node bottleneck on this task,
   with faithfulness about `0.9999991`.
5. Receiver L20H5 is a feasible lower-faithfulness site, about `0.90855`.
6. An oracle-dependent L20H5 repair achieved 8/8 validation and 8/8 once-only
   test recovery while preserving 8/8 clean decisions in each cohort.
7. The project implements fail-closed splits, budgets, checkpoints,
   verification, and atomic ingestion.

### 16.12 Forbidden claims

Current evidence does not support:

- a complete sender-to-message-to-receiver internal neural circuit;
- global minimality;
- general PPO/RL/search superiority;
- an oracle-free deployable defense;
- cross-model generalization;
- official BFCL, MCPTox, or TAMAS performance;
- a successful SAE causal feature result;
- real-world red-team robustness or Agent-C benefit;
- clinical or population validity;
- overall Phase-1 completion.

### 16.13 Threats to validity

The explicit decision-code mediator may make this task easier than natural
trust failures. Patching can import broad state, and the repair's clean donor is
not normally available in deployment. Development audit has four unique cases;
validation and test have eight each. Repeated seeds are not new independent
samples. Accepted white-box causal evidence covers one model revision and one
synthetic task. External benchmarks, a second model, and open-ended attacks are
missing.

The working tree is dirty, with modified/deleted notebooks and untracked
reports, downloads, staging folders, and submission materials. Canonical
tracked evidence and the machine gate paths therefore take precedence. This
report does not promote `.submission/`, `.tmp/`, `results-staging/`,
`notebooks/Results/`, or untracked `PROJECT_REPORT.md` claims.

### 16.14 Documentation state

`README.md` still describes the 8 October prototype and incorrectly says there
are no real LLM calls. `PROJECT_STATE.md` ends before the latest SAE v1.3
commits. `TASK.md` is cumulative and begins with superseded SAE v1.2/v1.1 work.
The completion audit and canonical manifests are the authoritative status.

The last recorded integrated Member-4 closure reported 620 unit tests passed,
24 integration/regression tests passed with five prerequisite skips, five
frontend tests passed, a successful production build, and passing P3/P4 smokes.
Section 16.16 records verification run specifically for this update.

### 16.15 Exact route to completion

1. Do not rerun CORE-05; only verify its retained bundle.
2. Execute the approved SAE package without changing data, seeds, architecture,
   thresholds, or split locks; retain negative/incomplete outcomes.
3. Execute SmolLM2 qualification and retain PASS or FAIL.
4. Execute real-Qwen red-team and Agent-C packages; never copy notebook numbers
   manually into result files.
5. Run BFCL through the official/native path and disclosed adapter.
6. Resolve MCPTox evaluator/license and TAMAS framework/credential blockers.
7. Re-run the completion audit after every independently verified ingestion.
8. Generate the final report only when all required dependencies have accepted
   terminal artifacts.
9. Synchronize README, state, task board, and study guides at closure.
10. In the next research phase, remove the decision-code shortcut, test
    conflicting evidence, develop an oracle-free repair, and add a second
    behaviorally qualified model.

### 16.16 Verification performed for this update

This documentation update does not alter canonical Phase-1 evidence. It reads
canonical evidence and runs verification. The prescribed P3/P4 smoke commands
regenerated their explicitly synthetic `results/raw/` JSON and `results/figures/`
outputs; those smoke files are software acceptance artifacts, not admitted
primary-model results. Exact outcomes observed on 13 December 2026 were:

| Verification | Result |
|---|---|
| Unit suite | 656 passed in 88.36 s |
| Integration suite | 18 passed, 5 skipped in 46.77 s |
| Regression suite | 6 passed in 19.38 s |
| P3 single-agent smoke | PASS; toy circuit faithfulness 0.9250 |
| P4 cross-agent smoke | PASS; F1 0.7500, bridge accuracy 1.0000, faithfulness 1.0000 |
| Completion audit | 13 PASS, 1 NOT_APPLICABLE, 8 MISSING; overall INCOMPLETE |

The five integration skips are explicit prerequisite-dependent real-model/demo
tests. Warnings were limited to an inaccessible `.pytest_cache`, two unregistered
`integration` marks, and did not fail the suite. P3/P4 are synthetic smoke
acceptance and are not primary-model research evidence.

### 16.17 Exhaustive failed-experiment and failed-attempt ledger

Failures are classified here because “the scientific hypothesis was negative,”
“the model failed a frozen gate,” and “execution stopped before model access”
have very different evidentiary meanings. A failed setup attempt supplies no
model result. A completed negative experiment can be scientifically admissible.

| Attempt or study | Stage reached | Failure or negative outcome | Evidence classification | Resolution/current state |
|---|---|---|---|---|
| Early rule-based/toy prototype | Synthetic only | Demonstrated integration but could not support a real-model causal claim. | Software/demo evidence, not a failed model experiment. | Preserved as smoke and regression infrastructure. |
| Qwen2.5-0.5B balanced V2.0 | Behavioral qualification | Invalid/right-padding behavior made the result unsuitable. | Failed qualification; no internal-search authorization. | Prompting/evaluation was redesigned as V2.1. |
| Qwen2.5-0.5B balanced V2.1 | Behavioral qualification | Directional asymmetry remained: historical full development results were A→B clean 12/12, attack 8/12; B→A clean 9/12, attack 12/12. | Scientific model-qualification failure. | Model was disqualified; no threshold weakening or locked-split access. |
| Initial Qwen2.5-1.5B qualification proposal | Protocol review | Aggregate acceptance language was not numerically specified. | Protocol defect found before model execution. | Numerical thresholds were prospectively frozen before retry. |
| Local Qwen2.5-1.5B hardware attempts | Hardware preflight | Available RAM was approximately 1.49–1.66 GiB, later approximately 2.81 GiB, below the CPU-float32 gate. | Correctly blocked before model access; no behavioral result. | Execution moved to a commit-pinned Kaggle environment. |
| First Kaggle Qwen qualification setup | Model-free preflight | Git changed committed text from Windows CRLF to Linux LF, causing frozen raw hashes to differ. | Infrastructure failure before hardware preflight/model access. | Verification now accepts only exact raw or canonical LF/CRLF-equivalent bytes and records the observed form. |
| Early Kaggle qualification notebook variants | Environment/setup | Python 3.13 mismatch, missing demo/test packages, invalid Matplotlib inline backend, `pip freeze --all` incompatibility, and one unreachable commit pin were encountered across setup attempts. | Pre-evidence infrastructure failures. | Notebook creates a pinned Python 3.11 environment, installs declared dependencies, uses noninteractive plotting, and pins reachable commits. |
| First Tracr intervention attempt | Calibration packaging | Manifest was incomplete. The older structure-only artifact also lacked executed intervention evidence. | Incomplete calibration attempt; not accepted as intervention evidence. | Both are retained; the later exhaustive 24-row intervention bundle passed. |
| First DCAP-1 capture | Development activation capture | Qualification stored exact left-padded batch token IDs, but the runner compared them with an individually tokenized unpadded prompt. Capture stopped before activation evidence was produced. | Failed attempt; not activation or circuit evidence. | Runner verifies non-padding tokens while replaying exact qualified IDs/masks; corrected DCAP-1 passed. |
| Local QCI-1 execution | Real-model preflight | Only approximately 2.69 GiB RAM was available. | Blocked before model access; no causal result. | Commit-pinned Kaggle execution later completed. |
| QCI-1.1 | Completed causal intervention study | None of 12 candidates passed all frozen case-specific shuffled-donor support predicates, despite some large receiver patch effects. | Valid scientific negative result: `STOP_NO_SUPPORTED_CANDIDATE`. | Conditional QCI-1 audit was forbidden; thresholds were not weakened. |
| QCI-1 control interpretation | Post-result methodological audit | Same-direction shuffled donors changed case identity but preserved clean/attacked decision semantics, so the control could not test shared decision-semantic mediation. | Limitation of the claim, not permission to reverse the negative result. | QCI-1 remains negative for case-specific mediation; QCI-2 was prospectively frozen as a distinct study. |
| Local QCI-2 execution | Real-model preflight | Only approximately 2.91 GiB RAM was available. | Correctly blocked before model access. | Execution moved to Kaggle. |
| First Kaggle QCI-2 upload | Model-free tests | Clean checkout omitted gitignored QCI-1 console logs that were listed in the source archive inventory. | Infrastructure failure before preflight/model access. | Verifier permits only absent `.log` inventory entries; all scientific artifacts remain mandatory and hashed. |
| Interrupted QCI-2 notebook sessions | Long-running external execution | Browser/session restarts interrupted cells; rerunning encountered an existing `MODEL_FILES_READY` marker; Kaggle sometimes exposed an extracted dataset instead of the expected archive file. | Incomplete external attempts, not scientific results. | Resume/marker and extracted-directory handling were hardened; only the independently verified final bundle was ingested. |
| Early completion audit of QCI-2 | Evidence resolution | The audit could not uniquely resolve a duplicated `dependency-check.log`, making QCI-2 invalid and its audit dependency-blocked at that checkpoint. | Audit/packaging defect, not a change to model outputs. | Artifact resolution and compact-ingest rules were corrected; canonical QCI-2 bundles later passed. |
| CORE-02 pre-implementation accounting v2.0 | Prospective budget audit | Sender generation was incorrectly counted as one forward rather than four autoregressive forwards. | Accounting defect found before evidence execution. | V2.1 raised the prospective per-method/seed ceiling to 3,760. |
| CORE-02 accounting v2.1 | Real-evaluator audit | It counted attacked rescue but omitted the separate clean-identity condition required for benign damage. | Prospective accounting defect; execution forbidden under the insufficient ceiling. | V2.2 set 160 forwards per mask and a 7,360 per-method/seed maximum. |
| CORE-02 algorithm specification v2.2 | Runner audit | Overlap-safe starts, tie-breaking, matched-random reference sampling, and PPO hyperparameters were not uniquely specified. | Protocol ambiguity detected before model access. | V2.3 prospectively froze exact comparator semantics. |
| CORE-02 long external campaign | Scheduling/runtime | Single-session execution was not reliable enough for all 15 method/seed units. | Operational incompleteness, not a scientific result. | V2.4 allowed three disjoint seed shards, independent verification, and deterministic merge. |
| CORE-02 stored ledgers | Post-ingestion metadata audit | All 15 ledgers were serialized as `RUNNING` immediately before `complete()`, although terminal stop reasons and feasible masks were retained. | Metadata-only defect; exact affected commit is grandfathered by a strict verifier rule. | Future runs serialize `COMPLETE`; no raw row, selected mask, metric, or budget count was changed. |
| CORE-02 flat PPO comparison | Completed search experiment | PPO found the same message node as simpler methods while consuming substantially more forwards. | Valid negative comparative result: no PPO advantage in this experiment. | Retained and reported; no universal claim about PPO. |
| CORE-03 first Kaggle setup | Model-independent tests | Git normalized an ingested JSON evidence file from CRLF to LF. | Infrastructure failure before preflight/model access. | Validator accepts exact or canonical newline-equivalent UTF-8 evidence only; scientific content changes still fail. |
| No-defense arm in CORE-03/04/05 | Completed comparator | Attacked recovery remained `0.0` while clean accuracy was `1.0`. | Expected negative control confirming the attack persists without repair. | Retained in development, validation, and once-only test evidence. |
| Fixed receiver L22 baseline in CORE-03 | Completed remediation comparator | Attacked recovery was only `0.5`, below the successful message and L20H5 arms. | Valid comparative negative/weak-baseline result. | Retained; prospective rule selected L20H5. |
| SAE freeze v1 feasibility audit | Pre-execution data arithmetic | The 16 receiver-only cases yielded 3,872 unique non-padding token rows, below the frozen 10,000 minimum. | Protocol infeasibility; no model access or SAE result. | Minimum was not lowered and rows were not duplicated; v1.1 changed only the training source prospectively. |
| SAE v1.1 corpus retrieval attempts | Dataset preflight | Pinned WikiText revision lacked the declared training parquet: wildcard retrieval found zero files and exact retrieval returned HTTP 404. | Retained setup failures; no tokens, activations, checkpoint, or audit result. | V1.2 pinned the revision containing the exact parquet and froze its published SHA-256. |
| First SAE v1.2 activation-capture persistence attempt | External persistence | Local activation block computation completed, but one commit per file exceeded Hugging Face's 128 repository commits/hour limit. | Infrastructure failure; interrupted attempt admitted no SAE result. | Uploader batches changed files at bounded intervals and propagates background errors. |
| SAE continuation semantics review | Restart/reproducibility | Earlier continuation behavior did not sufficiently require retained checkpoints for an interrupted training continuation. | Reliability/protocol defect, not an SAE outcome. | V1.3 freezes retained-checkpoint continuation semantics and repins the notebook. |
| SmolLM2 initial derived preflight | Model-free qualification preflight | Generic single-model predicate compared the approved candidate with a hard-coded Qwen model ID and incorrectly blocked it despite adequate measured resources. | Software gate defect before model access; not a SmolLM2 result. | Predicate now binds to the explicitly authorized model ID; canonical second-model result remains missing. |
| External WSO2/FHIR discovery | Demo integration | Host-side HTTP framing produced malformed chunk behavior/timeouts although in-container requests returned valid JSON. | External integration failure, separate from causal evidence. | Failure is bounded and visible; there is no silent synthetic fallback. |
| BFCL official execution | External benchmark prerequisite | Current local environment lacks the qualified Linux/CUDA/vLLM path required by the frozen runbook. | Blocked/missing, not a failed benchmark score. | Native runner is prepared; official artifact remains absent. |
| MCPTox official execution | External benchmark prerequisite | Upstream revision lacks a license file and official-compatible execution requires a live MCP environment/evaluator review. | Blocked/missing; smoke output is not official evidence. | Gate remains missing pending license/evaluator resolution. |
| TAMAS official execution | External benchmark prerequisite | Required AutoGen/CrewAI/provider or Ollama environment and credentials are unavailable in the standard environment. | Blocked/missing, not a negative benchmark result. | Gate remains missing. |
| Real-Qwen red team | Supporting experiment | Canonical accepted summary is absent. Any downloaded notebook attempt or untracked narrative number is not admitted. | Missing evidence, not yet a repository-backed scientific negative. | Run, verify, and atomically ingest the declared package. |
| Real-Qwen Agent C | Supporting experiment | Canonical accepted summary is absent. | Missing evidence, not an accepted reviewer-benefit result. | Run, verify, and atomically ingest the declared package. |
| Final all-evidence report | Reporting | Required external/supporting/generalization dependencies remain missing. | Correct fail-closed block. | Generator must not emit a passing final manifest until prerequisites have accepted terminal artifacts. |

#### Failure totals cannot be reduced to one number

There is no scientifically honest single “failed experiments” count because the
ledger contains different units: completed negative studies, disqualified model
candidates, multiple setup attempts, protocol defects caught before execution,
blocked prerequisites, and expected negative-control arms. Counting all rows as
equivalent experiments would be misleading.

The most important completed negative scientific findings are:

1. Qwen2.5-0.5B failed balanced behavioral qualification.
2. QCI-1 supported 0/12 case-specific internal mediators.
3. Flat PPO produced no terminal-mechanism advantage in CORE-02.
4. The fixed L22 receiver baseline recovered only half of attacked development
   decisions.
5. No defense recovered any attacked decision in CORE-03, CORE-04, or CORE-05.

The most important non-scientific failures were the padded-token DCAP mismatch,
newline/hash portability failures, missing gitignored-log inventory entries,
incorrect CORE-02 forward accounting, SAE corpus/revision and upload-rate
failures, and the hard-coded-Qwen SmolLM2 gate defect. None of those failures is
evidence about the underlying model hypothesis.

