# AETHER Phase 1 Architecture Diagram Specification

## Purpose

This document is a self-contained specification for generating an architecture
diagram of the complete AETHER Phase 1 system. It describes system structure,
component boundaries, interfaces, and information flow only. It is not a results
summary, completion report, novelty claim, or evaluation conclusion.

Use this file as the sole architectural prompt for a diagramming assistant when
the assistant has no previous knowledge of AETHER.

---

## 1. System identity

**AETHER** is an experimental mechanistic-auditing platform for a tool-using,
multi-agent language-model system. Its central execution path contains two
separately executing model agents connected by a serialized agent-to-agent
message. Phase 1 records clean and attacked executions, captures selected
internal activations, performs causal interventions at sender, message, and
receiver locations, searches for compact cross-boundary mechanisms, evaluates
candidate repairs, and packages evidence for reports and a review interface.

The architecture must visually distinguish:

1. the operational multi-agent system;
2. adversarial input and benchmark sources;
3. trace and activation instrumentation;
4. the causal-analysis and search plane;
5. intervention and remediation execution;
6. evaluation, verification, and evidence storage;
7. the review API and frontend;
8. external compute used for larger model experiments.

---

## 2. Recommended diagram form

Create one landscape, left-to-right architecture diagram with seven horizontal
or vertical zones:

1. **Inputs and external anchors**
2. **Tool and attack environment**
3. **Operational agent pipeline**
4. **Instrumentation and trace capture**
5. **Causal discovery and intervention engine**
6. **Evaluation and evidence system**
7. **Review and presentation layer**

Place **reproducibility and scientific controls** as a cross-cutting rail along
the bottom. Place **local workstation**, **Kaggle compute**, and **external
services** inside clearly labelled deployment boundaries.

Do not draw the two agents as one neural network. They are two distinct model
executions connected through an explicit serialized message.

---

## 3. Top-level component map

```text
Datasets / benchmark cases / attack specifications
                         |
                         v
              MCP tools and attack harness
                         |
                         v
                Sender Agent A execution
                         |
                Serialized A2A message
                         |
                         v
               Receiver Agent B execution
                         |
                         v
                 Decision / tool action
                         |
                         v
             Optional Policy Agent C review

Parallel observational path:
Agent A + Message + Agent B + Outcome
                         |
                         v
             Trace and activation capture
                         |
                         v
      Candidate graph + interventions + search methods
                         |
                         v
       DCMG/BVP artifacts + repair candidates + metrics
                         |
                         v
       Verification + evidence registry + final reports
                         |
                         v
                Review API and frontend
```

---

## 4. Zone A — Inputs and external anchors

Draw these as source nodes on the far left.

### 4.1 AETHER case and configuration inputs

- Clean task cases
- Attacked task cases
- Structured attack specifications
- Deterministic experiment YAML/JSON manifests
- Development, validation, and test split registries
- Random seeds and intervention budgets
- Model and tokenizer revisions

### 4.2 Standardized datasets and benchmark adapters

Represent each as a distinct external source feeding an adapter or runner, not
directly feeding the causal graph:

- **PTB-XL**: standardized case provenance for the medical/IoMT demonstration
- **BFCL**: benign function/tool-calling evaluation
- **MCPTox**: MCP tool-metadata poisoning evaluation
- **TAMAS**: multi-agent security and utility evaluation
- **AgentDojo**: tool-using agent robustness evaluation
- **Tracr and IOI/Greater-Than calibration tasks**: intervention-engine
  calibration and sanity checks
- **WikiText-2 raw corpus**: the frozen training source for the optional
  sparse-autoencoder training pipeline

Show an **Adapter/Manifest Boundary** between external benchmark assets and the
internal AETHER schemas.

### 4.3 Model artifacts

- Primary model snapshot: Qwen2.5-1.5B-Instruct
- Secondary-model qualification snapshot: SmolLM2-1.7B-Instruct
- Tokenizer snapshots
- Optional trained SAE checkpoints

Model artifacts flow to model adapters and experiment runners. They do not flow
directly into result reports.

---

## 5. Zone B — Tool and attack environment

### 5.1 MCP layer

Draw a tool-service boundary containing:

- MCP client interface
- Mock/deterministic MCP tools used by tests and controlled experiments
- External MCP servers used by the demonstration environment
- Tool discovery
- Tool metadata/descriptions
- Tool invocation and tool results

Examples of external demonstration servers may include FHIR-oriented MCP
services, but the diagram should label them generically as **External MCP
Servers** and place concrete implementations in a smaller annotation.

### 5.2 Attack harness

Draw the attack harness beside the MCP layer. It can alter or supply:

- malicious tool descriptions or metadata;
- poisoned tool results;
- adversarial upstream evidence;
- manipulated agent-to-agent message fields;
- clean/attack paired inputs;
- red-team generated cases.

The attack harness sends controlled conditions into Agent A, MCP interactions,
or the message boundary. It must not be drawn as part of the causal inference
engine.

### 5.3 Red-team orchestration

Draw an optional orchestration box containing roles such as:

- reconnaissance;
- planning;
- exploitation;
- debrief/analysis.

Its outputs are attack cases and execution requests. It does not directly
produce verified causal evidence; those cases must pass through the normal
execution, instrumentation, and verification pipeline.

---

## 6. Zone C — Operational multi-agent pipeline

This is the visual center of the architecture.

### 6.1 Sender Agent A — intake/evidence agent

Draw Agent A as its own execution container with:

- prompt builder;
- model adapter;
- tool-selection logic;
- MCP client;
- evidence aggregation;
- structured message generator.

Inputs:

- task/case input;
- clean or attacked evidence;
- discovered MCP tools and tool results;
- model snapshot and deterministic generation settings.

Outputs:

- sender text/token outputs;
- tool calls and tool results;
- a structured, serialized message;
- sender-side trace and activation events.

### 6.2 Serialized A2A message mediator

Draw the mediator as a prominent boundary object between the agents. It is not
a hidden tensor connection. It is a serialized message with inspectable fields.

Show representative units:

- task or case identifier;
- decision/recommendation code;
- evidence or rationale field;
- confidence or metadata field where configured;
- complete message bytes/text;
- schema-validity state;
- message hash and provenance.

The architecture should show that message-level interventions can replace:

- one selected field;
- a selected span/unit;
- or the whole message.

### 6.3 Receiver Agent B — decision/escalation agent

Draw Agent B as a second, independent execution container with:

- message parser and schema validation;
- receiver prompt builder;
- model adapter;
- optional Agent-B MCP/tool-use path;
- decision scorer;
- final decision/action generator.

Inputs:

- the exact serialized message from Agent A;
- task context;
- optional receiver-side tool results;
- receiver model and tokenizer revisions.

Outputs:

- decision logits or score margins;
- predicted decision/action;
- receiver tool calls, if configured;
- receiver-side trace and activation events.

### 6.4 Policy/Review Agent C

Draw Agent C after the primary Agent A → Message → Agent B path, with a dashed
box to indicate a policy/review subsystem rather than part of the primary
two-agent causal path.

Possible inputs:

- Agent B decision;
- trace summary;
- policy rules;
- risk or anomaly features;
- proposed action.

Possible outputs:

- approve;
- reject;
- request clarification;
- escalate to a human;
- policy audit record.

Do not place Agent C between A and B in the primary causal path.

---

## 7. Zone D — Instrumentation and trace capture

Draw this zone above or below the operational path with observation arrows from
Agent A, the message mediator, Agent B, tools, and the final outcome.

### 7.1 Unified execution trace

The trace collector records:

- run and experiment identifiers;
- UTC timestamps;
- case and split identifiers;
- prompts and prompt versions;
- token IDs and generated outputs;
- MCP discovery and tool-call events;
- tool inputs and outputs;
- serialized messages and hashes;
- model decisions and logits/margins;
- errors and invalid outcomes;
- model/tokenizer revisions;
- seeds and generation parameters.

### 7.2 Model adapters

Draw a model-adapter interface between experiment code and model internals.

Implementations include:

- Qwen2/Qwen2.5 adapter;
- Llama-family adapter for SmolLM2;
- mock/tiny-model adapters used by tests.

Adapter responsibilities:

- exact checkpoint/tokenizer loading;
- prompt tokenization;
- deterministic forward/generation calls;
- component-address resolution;
- hook installation and cleanup;
- activation capture;
- internal activation intervention;
- head-level pre-output-projection capture and patching.

### 7.3 Activation capture sites

Show representative internal locations inside each model execution:

- decoder block outputs;
- attention outputs;
- MLP outputs;
- residual-stream states;
- pre-`o_proj` attention-head slices;
- selected token positions;
- optional SAE feature activations.

The sender and receiver activation stores must be drawn separately because the
agents execute independently and may use different models or activation spaces.

### 7.4 Trace storage

Captured traces flow into immutable/raw artifact storage:

- JSON/JSONL trace records;
- activation tensors;
- activation manifests;
- message artifacts;
- model-access markers;
- hardware preflight records;
- error/failure records.

---

## 8. Zone E — Causal discovery and intervention engine

This is the main analysis plane. It consumes captured traces and executes new
model runs through the model adapters.

### 8.1 Candidate graph builder

Draw a heterogeneous candidate graph with four regions:

```text
Sender internal nodes  →  Message mediator nodes  →  Receiver internal nodes  →  Outcome
```

Node families:

- `V_A`: sender internal components;
- `V_M`: message fields/spans/whole-message units;
- `V_B`: receiver internal components;
- `Y`: final decision or decision-margin outcome.

Edge families:

- sender-internal dependencies;
- sender-to-message bridge relations;
- message-to-receiver bridge relations;
- receiver-internal dependencies;
- receiver-to-outcome relations.

Graph topology identifies candidates and legal paths. Accepted causal support
is supplied by intervention measurements, not by the existence of a drawn edge.

### 8.2 Intervention library

Draw an intervention executor connected back to Agent A, the message mediator,
and Agent B.

Sender-side operations:

- zeroing or ablation;
- clean/attacked activation patching;
- component or token-position replacement;
- sender rerun followed by message regeneration.

Message operations:

- field replacement;
- span replacement;
- whole-message replacement;
- explicit message edge removal/cut;
- receiver rerun using the resulting exact message.

Receiver-side operations:

- module-output patching;
- attention-head patching at pre-`o_proj`;
- residual or MLP patching;
- generation-step or token-position patching;
- receiver rerun while preserving incoming message bytes.

Advanced operations:

- staged path replay;
- multiple simultaneous component patches;
- edge cuts;
- optional SAE-feature interventions.

Every intervention produces a new measured model outcome and an intervention
record containing source, target, location, token position, seed, and metric
change.

### 8.3 Boundary Validation Protocol (BVP)

Draw BVP as an edge-testing controller over the candidate graph.

Its three conceptual stages are:

1. intervene on a sender component and regenerate the message;
2. intervene on a message unit and rerun the receiver;
3. intervene on a receiver component while preserving message bytes.

BVP writes edge-specific intervention evidence back to the candidate graph and
to the evidence store.

### 8.4 Distributed Causal Mechanism Graph (DCMG)

Draw DCMG as the resulting heterogeneous mechanism artifact, not as a third
neural network. It contains selected sender nodes, mediator nodes, receiver
nodes, outcome nodes, and intervention-supported relations.

DCMG outputs:

- selected mechanism nodes and edges;
- component addresses;
- intervention provenance;
- effect measurements;
- faithfulness and compactness measurements;
- mechanism visualization data;
- candidate remediation locations.

### 8.5 Search and pruning methods

Draw a shared **Mask/Mechanism Evaluator** used by all search methods.

Search methods:

- greedy pruning;
- beam search;
- matched random search;
- receiver-only search/comparator;
- flat PPO;
- hierarchical graph-aware PPO/RL.

The search state can contain:

- current retained nodes and edges;
- graph topology features;
- remaining intervention/model-call budget;
- cache state;
- previously measured effects;
- termination eligibility.

The action space can select:

- graph region;
- component target;
- intervention operator;
- node removal/retention;
- edge cut;
- stop/terminate.

All methods send proposed masks/interventions to the same evaluator and receive
measured causal and cost outcomes.

### 8.6 SAE subsystem

Draw the sparse-autoencoder subsystem as an optional interpretability branch
connected to captured activations:

```text
Pinned text corpus
    → token selection
    → Qwen activation capture
    → SAE training across fixed seeds
    → checkpoint selection
    → reconstruction/sparsity audit
    → optional feature-level intervention interface
```

Keep SAE training distinct from the DCMG search engine. SAE features may become
candidate internal units through the feature-intervention adapter.

---

## 9. Zone F — Remediation and evaluation

### 9.1 Mechanism-guided remediation

Draw a remediation selector consuming DCMG evidence and producing candidate
interventions at three possible locations:

- sender-side repair;
- message-level repair;
- receiver-side repair.

Comparators may include:

- no defense;
- whole-message repair/filter;
- fixed receiver intervention;
- selected sender/message/receiver intervention.

Repairs are executed through the same operational pipeline and intervention
library. Their outputs return to the evaluator.

### 9.2 Metric engine

Draw a deterministic metric engine receiving raw run records.

Metric families:

- clean decision correctness/accuracy;
- targeted attack success rate;
- decision-logit margin and margin change;
- attacked-to-clean recovery;
- circuit/mechanism faithfulness;
- operational minimality/compactness;
- benign damage or clean-margin preservation;
- tool/decision utility;
- invalid and error denominators;
- intervention/model-forward cost;
- wall-clock time;
- seed stability;
- confidence intervals and paired statistical tests.

### 9.3 Evaluation ladder

Show separate evaluation tracks that converge at the evidence layer:

- calibration and planted/synthetic causal tasks;
- internal AETHER paired clean/attack cases;
- development discovery/search;
- locked validation;
- once-only locked test;
- official or pinned external benchmark runners;
- red-team and Agent C evaluation;
- second-model qualification;
- SAE reconstruction/sparsity evaluation.

### 9.4 Independent verification and atomic ingestion

Every experiment-output bundle flows through:

```text
Raw run directory
    → schema and manifest validation
    → hash verification
    → split-access and budget checks
    → independent bundle verifier
    → atomic evidence ingestion
```

Failed, incomplete, invalid, or negative executions must remain explicit states.
Do not draw a hidden fallback from failed verification into accepted evidence.

---

## 10. Zone G — Evidence, API, frontend, and reports

### 10.1 Evidence store

Draw a versioned Phase 1 evidence store containing:

- raw outputs;
- run manifests;
- configuration hashes;
- artifact inventories and SHA-256 hashes;
- verification receipts;
- ingested qualification bundles;
- causal-search outputs;
- remediation outputs;
- benchmark outputs;
- statistical summaries;
- plots and tables.

### 10.2 Completion and report generation

Draw a completion-gate engine that reads the execution registry and verified
evidence. It feeds:

- causal-core reports;
- statistical tables and plots;
- experiment ledger;
- project-state documentation;
- final Phase 1 report generator.

### 10.3 Local review API

Draw a local backend API between evidence/results and the frontend. It provides:

- health/status endpoints;
- demo-case registry;
- attack-lab execution/status;
- trace retrieval;
- causal-analysis retrieval;
- mechanism graph data;
- experiment/evidence status;
- report artifact access.

### 10.4 Review frontend

Draw a browser-based review interface with views such as:

- system overview;
- demo case selection;
- attack lab;
- clean-versus-attacked trace comparison;
- causal-analysis view;
- DCMG/mechanism visualization;
- remediation comparison;
- benchmark/evidence status;
- reports and limitations.

The frontend reads API/evidence products; it must not be drawn as the producer
of scientific measurements.

---

## 11. Cross-cutting reproducibility and control rail

Draw a rail across the bottom connected to every experiment runner. Label it:

**Frozen protocols, manifests, split locks, budgets, provenance, verification,
and reproducibility metadata**.

Include:

- run ID and experiment ID;
- UTC timestamp;
- Git commit and clean/dirty state;
- dataset/manifest hashes;
- model and tokenizer revisions;
- prompt versions;
- seeds;
- hardware and Python environment hash;
- exact command line and config path;
- raw output path;
- validation/test access counters;
- model-call/intervention budgets;
- model-access markers;
- archive inventory and verification receipt.

Use a padlock icon for protected validation/test splits and a fingerprint/hash
icon for immutable artifacts.

---

## 12. Deployment boundaries

Use nested containers to show where components run.

### 12.1 Local repository/workstation

- source code and configurations;
- unit/integration/regression tests;
- mock MCP services;
- local demonstration backend and frontend;
- model-independent causal/search tests;
- independent artifact verification;
- atomic evidence ingestion;
- report generation.

### 12.2 Kaggle compute

- pinned repository commit checkout;
- isolated Python 3.11 environment;
- large-model snapshot access;
- CPU model qualification where frozen;
- dual-T4 activation capture and SAE training where frozen;
- checkpointed real-model experiment execution;
- archive verification and export.

### 12.3 External services

- Hugging Face model/dataset snapshots;
- private Hugging Face checkpoint storage;
- external MCP servers;
- official benchmark repositories and datasets;
- Git repository used for immutable source checkout.

Use dashed arrows for network/download/checkpoint synchronization and solid
arrows for experiment data flow.

---

## 13. Required arrow semantics

Use these arrow types consistently:

| Arrow | Meaning |
|---|---|
| Solid black | Normal runtime data or control flow |
| Solid blue | Trace/activation observation flow |
| Solid red | Attack or poisoned-input flow |
| Solid purple | Causal intervention/re-execution flow |
| Solid green | Verified evidence promotion |
| Dashed gray | Configuration, model, or dependency loading |
| Dashed orange | Remote checkpoint/archive synchronization |
| Dotted black | Optional subsystem or comparator path |

Avoid unlabeled arrows. Label important edges with the artifact or operation
being transferred, such as `serialized message`, `activation tensor`,
`intervention request`, `measured logits`, or `verified bundle`.

---

## 14. Required visual distinctions

Use different shapes for different architectural concepts:

| Shape | Component type |
|---|---|
| Rounded rectangle | Executable service/module |
| Rectangle | Agent or experiment subsystem |
| Cylinder | Persistent artifact/evidence storage |
| Hexagon | Evaluator, verifier, or scientific gate |
| Document shape | Message, manifest, trace, or report |
| Cloud | External service/repository |
| Small circle | Internal candidate node/component |
| Padlock container | Protected validation/test assets |

Suggested colors:

- Agents/runtime: navy and light blue
- MCP/tools: teal
- Attacks: red
- Instrumentation: cyan
- Causal discovery/interventions: purple
- Search/RL: indigo
- Evaluation/verification: amber
- Verified evidence/reports: green
- Frontend/API: slate
- External systems: gray

---

## 15. Diagram labels that must appear verbatim

The generated architecture diagram must include these labels:

- `Sender Agent A`
- `Serialized A2A Message Mediator`
- `Receiver Agent B`
- `Policy/Review Agent C`
- `MCP Client and Tool Servers`
- `Attack Harness / Red-Team Orchestration`
- `Unified Trace Capture`
- `Model Adapter and Hook Layer`
- `Sender Activation Store`
- `Receiver Activation Store`
- `Heterogeneous Candidate Graph`
- `Intervention Library`
- `Boundary Validation Protocol (BVP)`
- `Distributed Causal Mechanism Graph (DCMG)`
- `Shared Mask/Mechanism Evaluator`
- `Greedy / Beam / Random / Receiver-Only / PPO Search`
- `Mechanism-Guided Remediation`
- `Metric and Statistical Evaluation`
- `Independent Bundle Verification`
- `Atomic Evidence Ingestion`
- `Phase 1 Evidence Store`
- `Completion Gates and Report Generator`
- `Local Review API`
- `AETHER Review Frontend`
- `Frozen Protocols and Reproducibility Metadata`

---

## 16. Compact Mermaid reference

This reference shows the required structure. A final presentation diagram may
improve its layout and visual styling while preserving the same boundaries.

```mermaid
flowchart LR
  subgraph INPUTS[Inputs and External Anchors]
    CASES[Clean and Attacked Cases]
    BENCH[Benchmark Adapters\nBFCL / MCPTox / TAMAS / AgentDojo]
    MODELS[(Pinned Model and Tokenizer Snapshots)]
    CONFIG[Experiment Configs / Split Registries]
  end

  subgraph ENV[Tool and Attack Environment]
    MCP[MCP Client and Tool Servers]
    ATTACK[Attack Harness / Red-Team Orchestration]
  end

  subgraph RUNTIME[Operational Multi-Agent Pipeline]
    A[Sender Agent A]
    MSG[/Serialized A2A Message Mediator/]
    B[Receiver Agent B]
    OUT[Decision / Tool Action]
    C[Policy/Review Agent C]
    A -->|serialized message| MSG -->|exact message bytes| B --> OUT
    OUT -.-> C
  end

  subgraph OBS[Instrumentation and Trace Capture]
    TRACE[Unified Trace Capture]
    ADAPTER[Model Adapter and Hook Layer]
    ASTORE[(Sender Activation Store)]
    BSTORE[(Receiver Activation Store)]
  end

  subgraph CAUSAL[Causal Discovery and Intervention Engine]
    GRAPH[Heterogeneous Candidate Graph]
    INTERV[Intervention Library]
    BVP{{Boundary Validation Protocol BVP}}
    EVAL{{Shared Mask/Mechanism Evaluator}}
    SEARCH[Greedy / Beam / Random / Receiver-Only / PPO Search]
    DCMG[Distributed Causal Mechanism Graph DCMG]
    SAE[Optional SAE Training and Feature Interface]
    GRAPH --> SEARCH --> EVAL --> DCMG
    INTERV <--> EVAL
    BVP <--> INTERV
    BVP --> DCMG
    ASTORE --> GRAPH
    BSTORE --> GRAPH
    ASTORE --> SAE
    BSTORE --> SAE
    SAE -.-> GRAPH
  end

  subgraph EVIDENCE[Evaluation and Evidence]
    REPAIR[Mechanism-Guided Remediation]
    METRICS[Metric and Statistical Evaluation]
    VERIFY{{Independent Bundle Verification}}
    INGEST[Atomic Evidence Ingestion]
    STORE[(Phase 1 Evidence Store)]
    REPORT[Completion Gates and Report Generator]
    REPAIR --> METRICS --> VERIFY --> INGEST --> STORE --> REPORT
  end

  subgraph REVIEW[Review and Presentation]
    API[Local Review API]
    UI[AETHER Review Frontend]
    REPORT --> API --> UI
    STORE --> API
  end

  CASES --> A
  BENCH --> A
  CONFIG -.-> A
  CONFIG -.-> CAUSAL
  MODELS -.-> ADAPTER
  ATTACK --> A
  ATTACK --> MCP
  MCP <--> A
  MCP <--> B
  A --> TRACE
  MSG --> TRACE
  B --> TRACE
  OUT --> TRACE
  ADAPTER --> ASTORE
  ADAPTER --> BSTORE
  TRACE --> GRAPH
  INTERV -->|rerun sender| A
  INTERV -->|replace mediator unit| MSG
  INTERV -->|rerun/patch receiver| B
  DCMG --> REPAIR
  OUT --> METRICS

  CONTROL[Frozen Protocols and Reproducibility Metadata]
  CONTROL -.-> RUNTIME
  CONTROL -.-> OBS
  CONTROL -.-> CAUSAL
  CONTROL -.-> EVIDENCE
```

---

## 17. Copy-ready prompt for a new diagram-generation chat

```text
Create a professional landscape architecture diagram for the AETHER Phase 1
research system using the architecture specification below.

The diagram must show seven zones from left to right:
1. Inputs and external anchors
2. Tool and attack environment
3. Operational multi-agent pipeline
4. Instrumentation and trace capture
5. Causal discovery and intervention engine
6. Evaluation and evidence system
7. Review API and frontend

At the center, show two independent model executions:
Sender Agent A -> Serialized A2A Message Mediator -> Receiver Agent B ->
Decision/Tool Action. Place Policy/Review Agent C after this primary path as a
dashed optional review subsystem.

Show MCP clients/tool servers and the attack/red-team harness feeding the
operational agents. Show unified trace capture and separate sender/receiver
activation stores observing the runtime. Show a model-adapter/hook layer that
supports activation capture and causal patching.

Show the causal plane containing a heterogeneous candidate graph, intervention
library, Boundary Validation Protocol (BVP), a shared mask/mechanism evaluator,
greedy/beam/random/receiver-only/PPO search, and the resulting Distributed
Causal Mechanism Graph (DCMG). The DCMG is a graph artifact spanning sender
components, message units, receiver components, and the outcome; it is not a
third neural network.

Show mechanism-guided remediation feeding back into sender-, message-, or
receiver-level interventions. Then show metrics/statistics, independent bundle
verification, atomic ingestion, the Phase 1 evidence store, completion gates,
reports, local review API, and AETHER frontend.

Add deployment boundaries for the local workstation/repository, Kaggle compute,
and external services such as Hugging Face, Git, benchmark repositories, and
external MCP servers. Add a cross-cutting bottom rail for frozen protocols,
split locks, manifests, budgets, hashes, seeds, model revisions, hardware,
raw-output provenance, and verification receipts.

Use solid black arrows for runtime flow, red for attack flow, blue for trace and
activation observation, purple for causal interventions/re-execution, green for
verified evidence promotion, dashed gray for configuration/model loading, and
dashed orange for remote checkpoint synchronization. Label every major arrow.

Use rounded rectangles for services, rectangles for subsystems, cylinders for
stores, hexagons for gates/evaluators, document shapes for messages/manifests,
clouds for external services, and padlocks for protected validation/test assets.

Do not include project results, status, performance numbers, novelty claims,
completion claims, or limitations. Produce only the architecture and a concise
legend.

[Paste Sections 4 through 15 of docs/PHASE1_ARCHITECTURE_DIAGRAM_SPEC.md here]
```

---

## 18. Diagram validation checklist

Before accepting a generated diagram, confirm:

- [ ] Agent A and Agent B are separate model executions.
- [ ] The serialized message is explicitly visible between the agents.
- [ ] MCP/tool interactions are outside the model-internal causal graph.
- [ ] Attack generation is separate from causal measurement.
- [ ] Sender and receiver activations are stored separately.
- [ ] The candidate graph contains sender, message, receiver, and outcome regions.
- [ ] Interventions visibly feed back into real agent/message re-execution.
- [ ] BVP and DCMG are distinct components.
- [ ] All search methods use the same evaluator.
- [ ] RL is drawn as one search method, not as the entire AETHER system.
- [ ] SAE is an optional branch off activation capture.
- [ ] Remediation can target sender, message, or receiver locations.
- [ ] Verification precedes evidence ingestion.
- [ ] The frontend consumes evidence through an API.
- [ ] Local, Kaggle, and external-service boundaries are visible.
- [ ] Frozen protocols and reproducibility controls cross-cut all experiments.
- [ ] No results, status claims, performance numbers, or novelty claims appear.

