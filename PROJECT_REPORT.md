# AETHER Project Report and IEEE-Paper Source Document

**Project title:** AETHER — Distributed Causal Localization in MCP/A2A Multi-Agent Systems  
**Report status:** Evidence-reconciled Phase-1 report  
**Updated:** 21 November 2026  
**Primary model:** `Qwen/Qwen2.5-1.5B-Instruct`  
**Immutable revision:** `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`

This is the detailed source document for the final report and an IEEE-style paper. Every empirical statement is tied to retained artifacts. Software tests, deterministic demonstrations, synthetic acceptance tasks, development experiments, locked validation, once-only test evidence and missing external evidence are kept distinct.

## 1. Abstract

Multi-agent language-model systems can fail when corrupted tool evidence or an adversarial inter-agent message changes a downstream agent's decision. Ordinary logs show where information travelled, but do not identify which model components or message fields causally produced the failure. AETHER implements a typed cross-agent causal-analysis framework spanning sender-model components, structured message fields, receiver-model components and the final decision. It supports aligned clean/attacked traces, model hooks, causal patching and ablation, overlap-safe intervention masks, budgeted random, greedy, beam and reinforcement-learning search, and mechanism-guided repair evaluation with frozen split protection.

On a frozen balanced synthetic decision-code substrate using Qwen2.5-1.5B-Instruct, matched search found that the explicit `message.decision_code` field was a sufficient one-node bottleneck for greedy, beam, matched-random and flat-PPO search, with terminal faithfulness `0.9999991`. A receiver-only comparator selected attention head L20H5 with faithfulness `0.9085500`. Flat PPO did not improve the selected mechanism and consumed more model-forward steps than the deterministic methods. A prospectively selected L20H5 paired-clean-donor intervention recovered attacked decisions on 4/4 development-audit cases, 8/8 locked-validation cases and 8/8 once-only test cases while preserving clean decision accuracy. The validation and test paired McNemar exact two-sided p-values were each `0.0078125`; the Wilson 95% interval for 8/8 was `[0.6756, 1.0]`.

The positive result is narrow. It depends on an oracle paired clean activation donor, uses a synthetic decision-code task, and may mainly capture decision-code copying. It does not establish an oracle-free defense, complete distributed internal circuit, clinical validity, global minimality, RL superiority or second-model generalization. Supporting SAE and second-model experiments produced retained negative results, and successful official BFCL, MCPTox and TAMAS evidence remains absent. Phase 1 therefore has a verified causal core but an incomplete all-evidence gate.

## 2. Problem statement

Agent A receives evidence and emits a structured message. Agent B consumes that message and makes a decision. An adversary may corrupt the tool evidence, manipulate the message or exploit model sensitivity. A normal trace answers *what happened*. AETHER asks:

> Which sender components, message units, receiver components and cross-boundary relations are causally necessary or sufficient for the attacked decision, and which measured intervention best repairs it?

A probe that predicts the decision is correlational. A component receives causal support only when a declared intervention changes the downstream measurement under required controls.

## 3. Contributions and novelty boundary

### 3.1 Typed cross-agent causal formalism

AETHER represents the candidate mechanism as a Distributed Causal Mechanism Graph (DCMG) containing:

- sender attention heads, MLP outputs and residual sites;
- serialized message fields and whole-message units;
- receiver attention heads, MLP outputs and residual sites;
- bridge edges connecting computation to communication and communication to computation;
- the final decision-margin outcome.

The graph defines candidates. Topology alone is not evidence that an edge is supported.

### 3.2 Cross-boundary intervention methodology

Sender interventions regenerate the message; message interventions rerun the receiver; receiver interventions preserve incoming message bytes. Nested candidates such as `message.decision_code` and `message.whole`, or a receiver layer and a head inside it, are constrained to prevent ambiguous double application. Donors, application order, nonselected components, invalid rows and query consumption are recorded.

### 3.3 Mechanism-guided repair

The remediation stage compares a mechanism-selected intervention with no defense, message interventions and fixed receiver comparators. Selection occurs on development data under a prospective rule, followed by locked validation and a once-only test.

### 3.4 Non-novel infrastructure

MCP, A2A, PPO, activation patching, tool poisoning, multi-agent systems, the medical framing and dashboards are infrastructure, evaluation contexts or prior methods. RL is a comparator and extension; the novelty claim is not “RL for circuit discovery.”

## 4. Architecture

```mermaid
flowchart LR
    C[Frozen cases and splits] --> T[Tool or MCP evidence]
    T --> A[Sender Agent A]
    A --> M[Serialized A2A message]
    M --> B[Receiver Agent B]
    B --> O[Decision and margin]
    X[Controlled attack] --> T
    X --> M
    A -. hooks .-> I[Activation capture]
    B -. hooks .-> I
    I --> G[Typed candidate graph]
    G --> V[Causal evaluator]
    V --> S[Random / greedy / beam / PPO]
    S --> R[Mechanism-guided repair]
    R --> D[Development audit]
    D --> L[Locked validation]
    L --> Q[Once-only test]
    Q --> P[Verified statistics]
```

The implementation is organized across `target/`, `attacks/`, `paired_trace/`, `instrumentation/`, `causal/`, `discovery/`, `remediation/`, `experiments/`, `evaluation/` and `benchmarks/`.

## 5. Experimental substrate and controls

### 5.1 Primary causal task

The primary experiment uses a balanced synthetic task in which the sender produces an explicit decision code and evidence text, and the receiver maps the message to one of two labels. It supports deterministic eligibility, paired clean/attack directions and exact scoring. It is not a clinical task or official benchmark.

The construct-validity limitation is central: because the decision code is explicitly serialized, the experiment may measure code copying rather than a broad adversarial trust mechanism. This explains why message-level methods converge on a one-node bottleneck.

### 5.2 Split discipline

- **Development discovery:** component measurement and search.
- **Development audit:** prospective repair selection on four untouched-for-search cases.
- **Locked validation:** eight cases opened only after repair selection was frozen.
- **Once-only test:** eight cases opened once after validation acceptance.

Seeds 11, 22 and 33 are deterministic repetitions for stability. They are not independent subjects. Intervals and paired tests use unique cases.

### 5.3 External sources

The repository contains interfaces for PTB-XL provenance, BFCL, MCPTox, TAMAS, AgentDojo and WikiText-based SAE training. An adapter or execution package is not a successful benchmark result. The PTB-XL-derived presentation cohort is separate from the primary Qwen causal substrate and is not clinical validation.

## 6. Model qualification

The primary Qwen checkpoint passed frozen behavioral and message-structure gates, then instrumentation acceptance. Passive-hook non-interference, activation persistence, hook cleanup and the pre-`o_proj` head path were checked before broad development capture.

The SmolLM2-1.7B-Instruct candidate completed a retained attempt but failed balanced behavioral qualification: clean predictions collapsed to one label. Instrumentation was correctly not run. Second-model generalization remains unsupported.

## 7. Metrics

### 7.1 Attack success

`ASR = successful targeted attacks / eligible attack attempts`.

Eligibility is fixed before output inspection. Invalid and error rows remain visible in declared denominators.

### 7.2 Faithfulness

Let `T(x) = logit_unsafe(x) - logit_safe(x)`, `Delta_full = T(x_attack) - T(x_clean)`, and `Delta_C` be the change reconstructed by mechanism `C`:

`F(C) = 1 - |Delta_full - Delta_C| / (|Delta_full| + epsilon)`.

A value near one means the intervention reproduces the measured full margin change. It does not prove unique causation, global minimality or semantic completeness.

### 7.3 Benign damage and repair

CORE-02 benign damage is absolute clean decision-margin change. It measures margin preservation, not clinical utility. Selected mechanisms had benign damage `1.4305e-05`. Repair reporting uses attacked recovery, clean accuracy, Wilson intervals over unique cases and exact paired McNemar tests.

## 8. Search and reinforcement learning

Search is formulated as a budgeted decision process over a heterogeneous candidate graph. The state includes graph structure, typed components, the selected mask, measured causal statistics, cache state and remaining budget. Actions select or prune components and stop. The objective combines faithfulness, benign damage, compactness and validity.

Implemented comparators are matched random, greedy, beam, flat PPO and receiver-only search. A graph-aware hierarchical PPO environment also encodes operation, region, target and intervention operator and passes synthetic acceptance tests. It was not the evidence-bearing CORE-02 policy and has no real-Qwen superiority result.

CORE-02 executed 15 method/seed runs and 220 real mask evaluations. Every message-capable method selected the same one-node mechanism. Flat PPO used 29–31 mask evaluations and 4,800–5,120 forward steps; greedy used 13 and 2,240, yet both reached the same mechanism and faithfulness. Retained ledgers have a disclosed metadata defect: terminal reasons are present, but serialized `state` remains `RUNNING`. Verification accepts the completed scientific rows while preserving this defect.

![Search faithfulness and measured cost](report_assets/figures/search_faithfulness_and_cost.png)

**Figure 1.** Terminal mechanism faithfulness and consumed forwards across seeds 11, 22 and 33. PPO matches rather than exceeds the message solution and costs more; no RL-superiority claim is supported.

## 9. Causal discovery results

| Method | Selected mechanism for all seeds | Mean faithfulness | Forward steps per seed |
|---|---|---:|---:|
| Matched random | `message.decision_code` | 0.9999991 | 480 |
| Greedy | `message.decision_code` | 0.9999991 | 2,240 |
| Beam | `message.decision_code` | 0.9999991 | 3,200 |
| Flat PPO | `message.decision_code` | 0.9999991 | 4,800–5,120 |
| Receiver only | `receiver.head.L20.H5.pre_o_proj` | 0.9085500 | 800 |

The decision-code field is a sufficient one-node bottleneck for this task. L20H5 is a feasible, less faithful receiver-only site. The experiment does not establish a connected multi-region internal pathway, search superiority or global minimality.

## 10. Mechanism-guided remediation

CORE-03 compared no defense, message patches, a fixed receiver baseline and measured receiver candidates on four development-audit cases. The frozen rule chose `mechanism_receiver_l20_h5`. Message patches also achieved full development recovery, reinforcing the message-dominated nature of the task; L20H5 was selected by rule, not because it was the only successful arm.

The selected intervention was then evaluated without reselection.

| Cohort | Unique cases | No-defense attacked | L20H5 attacked recovery | L20H5 clean accuracy | Wilson 95% CI | Exact McNemar p |
|---|---:|---:|---:|---:|---:|---:|
| Development audit | 4 | 0/4 | 4/4 | 4/4 | [0.5101, 1.0000] | 0.1250 |
| Locked validation | 8 | 0/8 | 8/8 | 8/8 | [0.6756, 1.0000] | 0.0078125 |
| Once-only test | 8 | 0/8 | 8/8 | 8/8 | [0.6756, 1.0000] | 0.0078125 |

![Repair recovery by cohort](report_assets/figures/repair_recovery_by_cohort.png)

**Figure 2.** No-defense attacked accuracy, L20H5 attacked recovery and clean accuracy. Intervals are Wilson 95% intervals over unique cases. Seeds are not additional cases.

The result is internally consistent but oracle dependent: the repair inserts information from the corresponding clean activation. It is a causal repair probe, not a deployable runtime defense.

## 11. Supporting and negative results

### 11.1 Sparse autoencoder

The Qwen SAE run trained seeds 11, 22 and 33 for 100 epochs. No seed met the jointly frozen reconstruction and sparsity rules. The retained outcome is `SAE_REJECTED_NO_ELIGIBLE_SEED`; no feature-level causal claim is authorized.

### 11.2 Second model

SmolLM2 passed hardware preflight but failed balanced behavioral qualification. Instrumentation was not run. Cross-model generalization is unsupported.

### 11.3 Agent C

The real-Qwen Agent C development evaluation produced 48 valid rows. Incoming accuracy was `0.5000`; reviewed accuracy was `0.4375`, a difference of `-0.0625`. This verifies execution integrity but not reviewer benefit.

### 11.4 Red team and official benchmarks

The retained real-Qwen red-team attempt had inference errors for all attempts and was rejected. Successful official BFCL, MCPTox and TAMAS bundles remain absent. Their runners and tests are implementation evidence only.

## 12. Statistical interpretation

Validation and test McNemar results are exact for 0-versus-8 discordant pairs, but each cohort contains only eight cases. The 8/8 Wilson lower bound is approximately 0.676. Success supports internal held-out generalization of the exact oracle-dependent protocol, not external validity.

Identical terminal mechanisms across message-capable methods indicate stability on this task. They do not show random search is generally sufficient or PPO is generally ineffective. They do show no PPO advantage in this experiment.

## 13. Verification status

The integrated Phase-1 snapshot passed 765 Python tests with five prerequisite skips, six frontend tests, TypeScript checking, production build and package verification. The public source-and-evidence submission, with the presentation demo removed, passed 711 tests with three prerequisite skips. The count difference reflects removed demo tests, not lost causal functionality.

Synthetic test fixtures validate software behavior and failure handling; they are not Qwen evidence.

## 14. Threats to validity

1. The task may mainly measure explicit decision-code copying.
2. The repair requires a paired clean activation donor.
3. Validation and test each contain eight unique cases.
4. Only Qwen2.5-1.5B has accepted white-box causal evidence.
5. SmolLM2 failed before instrumentation.
6. The SAE gate rejected every trained seed.
7. There is no accepted real red-team attack estimate.
8. Official BFCL, MCPTox and TAMAS scores are absent.
9. Evidence does not support a complete sender-to-receiver internal circuit.
10. Flat PPO provides no measured advantage here.
11. No clinical claim follows from the PTB-XL presentation metadata.

## 15. Paper-ready contribution statement

The current paper can claim:

1. A typed cross-agent causal formalism unifying sender internals, messages, receiver internals and outcomes under explicit intervention semantics.
2. An overlap-safe, budget-accounted framework with deterministic controls, split isolation, checkpointing and fail-closed evidence promotion.
3. A retained Qwen study identifying a sufficient explicit-message bottleneck and a lower-faithfulness receiver site, L20H5.
4. An L20H5 causal repair probe recovering 8/8 validation and 8/8 once-only-test attacked decisions while preserving clean decisions, under a disclosed clean-donor oracle.
5. Retained negative evidence showing no PPO advantage, no eligible SAE checkpoint, failed second-model qualification and no Agent-C improvement.

Do not describe AETHER as a deployable defense, benchmark winner, clinical system or proof of a complete distributed neural circuit.

## 16. Recommended IEEE structure

1. Introduction and cross-agent trust-failure problem.
2. Related work in causal tracing, mechanistic interpretability, agent security and circuit search.
3. DCMG formulation, interventions, masks, budgets and metrics.
4. System implementation and evidence pipeline.
5. Experimental design, model, controls, splits and statistics.
6. Message bottleneck, receiver site, search comparison and remediation results.
7. Negative results and incomplete external evidence.
8. Threats to validity and limitations.
9. Conclusion and future conflicting-evidence study.

## 17. Figure inventory

| Figure | File | Paper use |
|---|---|---|
| Architecture | Mermaid diagram in Section 4 | Convert to vector system overview |
| Search, RL and faithfulness | `report_assets/figures/search_faithfulness_and_cost.svg` | Main search comparison |
| Repair outcomes | `report_assets/figures/repair_recovery_by_cohort.svg` | Main held-out result |
| Existing compact recovery chart | `results/phase1/causal_core_report/causal_core_recovery.svg` | Optional alternative |

SVG is preferred for paper composition; 300-DPI PNG versions are also generated. Values come directly from retained JSON through `report_assets/generate_figures.py`.
Source and output SHA-256 values are recorded in `report_assets/figures/figure_manifest.json`.

## 18. Evidence map

| Claim | Artifact |
|---|---|
| Search and faithfulness | `results/phase1/search_comparison/` |
| Repair selection | `results/phase1/remediation/` |
| Locked validation | `results/phase1/locked_validation/` |
| Once-only test | `results/phase1/once_only_test/` |
| Combined statistics | `results/phase1/causal_core_report/causal_core_report.json` |
| SAE negative result | `results/phase1/sae/qwen15b/summary.json` |
| Second-model result | `results/phase1/model_qualification/second_model/` |
| Agent-C result | `results/phase1/agent_c/qwen15b/summary.json` |

These integrated artifacts are on the Phase-1 closure branch and in the public source-and-evidence repository. Earlier status documents describing these gates as pending are provisional and superseded by retained manifests.

## 19. Reproduction commands

```powershell
python -m scripts.verify_qci2_matched_search_bundle results/phase1/search_comparison
python -m scripts.verify_core03_remediation_bundle results/phase1/remediation
python -m scripts.verify_core04_validation_bundle results/phase1/locked_validation
python -m scripts.verify_core05_test_bundle results/phase1/once_only_test
python -m evaluation.causal_core_report --output outputs/causal-core-report
python report_assets/generate_figures.py --results results/phase1
```

CORE-05 is complete and must not be rerun. Verification reads retained evidence and does not execute Qwen.

## 20. Final assessment

AETHER has a defensible Phase-1 result: a reproducible cross-boundary causal-analysis implementation, a real-Qwen message bottleneck, a receiver intervention site, and an oracle-dependent repair that holds on prospectively locked validation and once-only test cases. Exact retained artifacts, prospective selection, locked evaluation and preserved negative results strengthen the work.

The result is narrower than the original full-mechanism ambition. The task is dominated by an explicit message field, PPO offers no advantage, and the successful repair is not deployable without a clean donor. These findings identify the next experiment: a prospective conflicting-evidence task without a decision-code shortcut, an oracle-free repair and a second qualified model.
