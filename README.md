# F86 Agentic Space Mission Design

**Maturity:** L3 Gold Standard  
**Version:** 1.0.0

A governed five-agent reference architecture for space mission design across mission requirements, trajectory analysis, systems engineering, subsystem trades, verification, mission risk, operations concepts, fault protection, evidence provenance, and qualified human review.

F86 is intended as a reusable engineering reference for early and intermediate mission design studies. It helps teams structure requirements, evaluate trajectories, trace subsystem margins, review assumptions, surface mission risks, and preserve evidence needed for technical decision making.

This repository is analysis and planning only. It does not issue spacecraft commands, upload trajectories, arm propulsion, disable safing, override fault protection, authorize launch, or autonomously execute any mission operation.

## Mission design lifecycle

```text
mission objective
      |
      v
requirements definition
      |
      v
trajectory analysis
      |
      v
systems engineering
      |
      v
risk + verification
      |
      v
qualified human review
```

The workflow is fail closed. Unresolved requirement conflicts, invalid trajectories, insufficient delta-v, power or thermal margin, unverified interfaces, missing fault protection, weak evidence provenance, or unresolved high-risk hazards remain visible as blockers.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Mission Requirements Agent | Defines mission objectives, constraints, success criteria, interfaces and operational assumptions | What must the mission accomplish, under what conditions, with what constraints and acceptance criteria? |
| Trajectory Agent | Reviews orbit, transfer, maneuver, launch-window and delta-v assumptions | Is the trajectory physically consistent and compatible with mission constraints and propulsion capability? |
| Systems Agent | Reviews subsystem architecture, margins, interfaces, mass, power, thermal, communications and operations trades | Can the spacecraft architecture support the mission across all phases with adequate margin? |
| Risk Agent | Reviews hazards, fault protection, verification gaps, mission-critical dependencies and residual risk | What can cause mission loss, unsafe state, degraded capability or irrecoverable failure? |
| Reviewer Agent | Represents qualified mission-design and systems-engineering authority | Has an appropriately qualified human reviewed the evidence, assumptions, margins and remaining risks? |

No specialist agent independently authorizes launch or spacecraft operation.

## Repository structure

```text
AGENTS/
├── mission_requirements_agent.py
├── trajectory_agent.py
├── systems_agent.py
├── risk_agent.py
└── reviewer_agent.py

SKILLS/
├── problem_decomposition.py
├── evidence_discipline.py
├── provenance_tracking.py
├── uncertainty_reasoning.py
└── human_review.py

TOOLS/
├── assumption_tracker.py
├── data_validator.py
├── evidence_register.py
├── result_formatter.py
└── review_gate.py

orchestration/
memory/
state/
schemas/
prompts/
config/
safety/
observability/
evals/
benchmarks/
examples/
tests/
docs/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The architecture separates mission reasoning from deterministic evidence handling, workflow state, safety controls, evaluation and observability.

## Mission requirements

The Mission Requirements Agent should define the mission before detailed subsystem optimization begins.

A useful requirements package can include:

```text
mission_id
mission_class
primary_objective
secondary_objectives
target_body_or_orbit
mission_duration
launch_constraints
payload_requirements
communications_requirements
pointing_requirements
thermal_environment
radiation_environment
power_requirements
reliability_targets
fault_tolerance
operations_constraints
end_of_mission_plan
success_criteria
```

Requirements should be measurable where possible and traceable to mission objectives.

## Mission phases

A mission should be decomposed into operational phases because constraints and risks change over time.

Potential phases include:

- launch
- ascent
- separation
- deployment
- early operations
- orbit insertion
- transfer cruise
- navigation or correction maneuvers
- science operations
- payload operations
- proximity operations
- landing or descent
- surface operations
- return trajectory
- disposal or deorbit
- end-of-mission safing

Each phase can have different mass, power, thermal, communications, autonomy, pointing and fault-protection requirements.

## Requirements traceability

Mission success criteria should map to subsystem requirements and verification evidence.

A traceability chain can follow:

```text
mission objective
      -> system requirement
      -> subsystem requirement
      -> interface requirement
      -> verification method
      -> verification evidence
```

Requirements without verification methods are incomplete.

## Assumption tracking

`TOOLS/assumption_tracker.py` should preserve assumptions that materially affect the design.

Examples include:

- launch vehicle performance
- injection conditions
- gravity model
- ephemeris source
- propulsion performance
- specific impulse
- burn efficiency
- solar flux
- eclipse duration
- battery performance
- radiator capability
- antenna gain
- ground-station availability
- payload duty cycle
- degradation rates
- reliability estimates

Assumptions should never disappear into final design numbers without traceability.

## Trajectory analysis

The Trajectory Agent reviews the mission's orbital and transfer logic.

Depending on the mission, trajectory analysis can include:

- launch windows
- parking orbit
- transfer orbit
- Lambert transfers
- plane changes
- gravity assists
- low-thrust transfers
- capture
- insertion
- rendezvous
- proximity operations
- descent
- ascent
- return
- disposal

F86 is method-neutral. The important requirement is that the trajectory assumptions, solver configuration, force model, boundary conditions and margins are documented.

## Delta-v budget

A mission's delta-v budget should include both nominal maneuvers and realistic reserves.

A structured budget can include:

```text
maneuver
delta_v_nominal
dispersion_allowance
navigation_correction
attitude_or_momentum_cost
execution_error
contingency
reserve
```

The total delta-v requirement should be compared with propulsion capability after accounting for mass growth and performance uncertainty.

An apparently feasible trajectory is not sufficient if the spacecraft cannot execute it with adequate reserve.

## Propulsion boundaries

F86 can analyze propulsion options and budgets but does not issue commands to propulsion hardware.

Relevant evidence can include:

- propulsion type
- thrust
- specific impulse
- propellant mass
- tank capacity
- minimum impulse bit
- burn duration
- duty cycle
- thermal limits
- ignition or restart limits
- valve and feed-system assumptions
- propulsion redundancy

Any actual command generation or propulsion execution belongs outside this reference system.

## Mass budget

Mass growth can invalidate multiple subsystems at once.

A mass budget should distinguish:

- dry mass
- payload mass
- propellant
- margin
- reserves
- adapters
- deployment hardware
- harness
- thermal hardware
- shielding

Mass margin policy should be explicit and tied to project maturity.

## Power budget

The Systems Agent should evaluate power across mission modes rather than only using a single average value.

Relevant modes can include:

- safe mode
- cruise
- communications
- science
- payload operation
- maneuver
- eclipse
- thermal survival
- high-data-rate downlink

A power budget should account for generation, storage, conversion losses, degradation, peak loads and contingency.

Insufficient power margin is a release blocker.

## Energy storage

Battery analysis can include:

- capacity
- depth of discharge
- charge efficiency
- temperature dependence
- cycle life
- eclipse duration
- degradation
- heater loads
- fault behavior

A nominal capacity number should not be treated as usable energy without operating constraints.

## Thermal design

Thermal analysis should review spacecraft survival and performance across expected environments.

Relevant factors include:

- solar flux
- albedo
- planetary infrared
- eclipse
- internal dissipation
- radiator area
- insulation
- heater control
- conductive paths
- transient thermal behavior
- hot and cold cases

A thermal model should identify assumptions, boundary conditions, margins and validation method.

Unverified thermal margin is a mission blocker.

## Communications

Communications design should evaluate end-to-end link performance.

A link budget can include:

- transmitter power
- antenna gain
- path loss
- pointing loss
- atmospheric loss
- polarization loss
- receiver noise
- bandwidth
- modulation and coding
- data rate
- required margin

Ground-station access, contact windows and operations scheduling can be as important as raw radio performance.

## Data volume

Mission design should compare generated data with onboard storage and downlink capacity.

Relevant inputs include:

```text
payload_data_rate
engineering_telemetry
compression
storage_capacity
contact_duration
contact_frequency
downlink_rate
priority_rules
```

A science payload can be functionally useless if the mission cannot store, prioritize or return its data.

## Guidance, navigation and control

GNC design assumptions can include:

- navigation sensors
- state estimation
- attitude sensors
- star trackers
- sun sensors
- gyros
- reaction wheels
- thrusters
- control authority
- pointing accuracy
- jitter
- momentum management

Mission design should identify which GNC functions are mission critical and what safe behavior exists when sensors or actuators fail.

## Attitude and pointing

Pointing requirements can originate from:

- payloads
- antennas
- solar arrays
- thermal constraints
- star trackers
- propulsion maneuvers

Conflicting pointing requirements should be surfaced early because they can constrain operations and subsystem architecture.

## Radiation environment

Radiation analysis can include:

- total ionizing dose
- single-event effects
- displacement damage
- solar particle events
- trapped radiation
- galactic cosmic rays

Shielding, component selection, redundancy and fault tolerance should be tied to the mission environment and duration.

## Reliability and redundancy

Reliability claims should identify the architecture behind them.

Relevant patterns include:

- cold redundancy
- hot redundancy
- cross-strapping
- graceful degradation
- fault containment
- single-fault tolerance
- selective redundancy

Adding redundancy can also increase mass, power, software complexity and common-cause risk.

## Fault protection

Fault protection should be treated as a mission-level design function.

Potential elements include:

- fault detection
- fault isolation
- fault response
- safe mode
- autonomous recovery
- command loss response
- watchdogs
- reset strategies
- redundant paths
- survival configurations

Fault-protection logic must have clearly defined authority and safe states.

F86 does not disable safing or override fault protection.

## Safe mode

Safe mode should be explicitly designed rather than treated as an undefined fallback.

A safe-mode concept should consider:

- attitude configuration
- power-positive state
- thermal survival
- communications recovery
- propulsion inhibits
- payload shutdown
- fault logging
- command recovery

The safest state for one subsystem may not be safe for the mission as a whole, so safe mode requires systems-level analysis.

## Operations concept

A concept of operations describes how the spacecraft and ground segment work across mission phases.

Relevant topics include:

- commanding
- telemetry
- planning cadence
- ground contacts
- autonomy
- fault response
- maneuver approval
- payload scheduling
- anomaly response
- staffing
- contingency operations

Mission design should make clear which decisions are autonomous onboard and which require ground authority.

## Ground segment

The spacecraft is only part of the mission system.

Ground-segment analysis can include:

- mission operations center
- ground stations
- navigation services
- telemetry processing
- command generation
- data pipelines
- time synchronization
- cybersecurity
- configuration control
- backup facilities

Ground availability and communications constraints should be reflected in mission feasibility.

## Verification and validation

Verification should demonstrate that requirements are met.

Methods can include:

- analysis
- inspection
- test
- demonstration
- similarity

A verification matrix should map each requirement to a method, owner, evidence source and completion state.

Mission design should not mark a requirement verified simply because the analysis appears plausible.

## Simulation evidence

Simulation can support trajectory, power, thermal, communications, GNC, fault and operations studies.

A simulation record should preserve:

- model version
- input data
- scenario
- initial conditions
- time span
- solver
- tolerances
- environmental models
- random seed where relevant
- output metrics
- validation status

Simulation evidence should be clearly distinguished from hardware test evidence.

## Hardware evidence

Hardware evidence can include:

- component testing
- engineering-model testing
- qualification testing
- acceptance testing
- environmental testing
- thermal-vacuum testing
- vibration testing
- EMI/EMC testing

F86 can organize such evidence but does not certify the hardware.

## Margins

Margins should be explicit for mission-critical resources.

Common margin categories include:

- mass
- delta-v
- power
- energy
- thermal
- communications
- storage
- schedule

Margins should not be double-counted or silently consumed.

## Interface control

Subsystem interfaces frequently create integration failures.

Relevant interfaces include:

- mechanical
- electrical
- thermal
- data
- timing
- software
- RF
- command and telemetry

Interface assumptions should be versioned and reviewed through change control.

## Risk analysis

The Risk Agent should identify both technical and operational risks.

A useful risk record can include:

```text
risk_id
hazard_or_failure
cause
mission_phase
likelihood
consequence
detection
mitigation
contingency
residual_risk
owner
verification_evidence
```

High-severity risks should not disappear simply because they are low probability.

## Failure modes

Potential mission failure modes include:

- loss of power
- loss of communications
- propulsion failure
- navigation failure
- attitude-control failure
- thermal excursion
- processor reset loops
- memory corruption
- deployment failure
- payload fault
- ground-system failure
- software anomaly

Fault response should identify whether recovery is autonomous, ground-commanded, or unavailable.

## Cybersecurity

Space systems can depend on ground networks, command systems, software, communications links and supply chains.

Security review can include:

- command authentication
- encryption
- key management
- access control
- software integrity
- secure update mechanisms
- ground-system hardening
- telemetry integrity
- replay protection
- insider risk
- supply-chain risk

Cybersecurity is especially consequential when compromise could alter spacecraft state.

## Autonomy boundaries

Mission autonomy can improve resilience and reduce communications dependence, but authority must be bounded.

Potential onboard autonomy can include:

- fault detection
- safing
- schedule execution
- navigation updates
- payload management
- resource management

The repository can analyze autonomy architectures but does not itself execute mission-critical commands.

## Human authority boundaries

F86 must not autonomously:

- issue spacecraft commands
- upload trajectories
- arm or fire propulsion
- disable safing
- override fault protection
- authorize launch
- approve hazardous proximity operations
- authorize mission-critical maneuver execution
- fabricate test or flight evidence
- claim hardware qualification
- claim mission readiness without required review

Final authority remains with appropriately qualified mission, systems, flight, safety, operations and launch personnel.

## Fail-closed governance

`TOOLS/review_gate.py` provides the final design-release gate.

Reference blockers include:

- mission requirements incomplete
- requirement conflict unresolved
- trajectory invalid
- delta-v margin inadequate
- mass margin inadequate
- power margin inadequate
- energy-storage margin inadequate
- thermal margin unverified
- communications margin inadequate
- interface verification incomplete
- fault-protection gap
- safe-mode concept incomplete
- verification evidence missing
- high mission risk unresolved
- evidence provenance missing
- operations concept incomplete
- command-execution request detected
- qualified human approval missing

Human approval is mandatory after automated gates pass. Human review does not convert failed engineering evidence into passing evidence.

## End-to-end reference workflow

A typical F86 workflow follows this sequence:

1. Define mission objectives and measurable success criteria.
2. Decompose the mission into phases and operational modes.
3. Register assumptions and environmental models.
4. Build trajectory and delta-v budgets.
5. Build mass, power, energy and communications budgets.
6. Review thermal, GNC, radiation and data-volume constraints.
7. Define subsystem and interface architecture.
8. Review reliability, redundancy, fault protection and safe mode.
9. Define the operations concept and ground-segment dependencies.
10. Build the verification matrix and evidence register.
11. Run mission-level simulations and sensitivity analyses.
12. Review high-risk failure modes and residual risk.
13. Apply the fail-closed review gate.
14. Require qualified human mission-design review before release.

## Evaluation and held-out governance suite

The repository includes `evals/held_out.py`, `evals/rubric.md`, and benchmark cases under `benchmarks/`.

Evaluation should test engineering governance rather than only whether the system generates plausible mission concepts.

Useful dimensions include:

- requirement completeness
- trajectory validity
- delta-v margin enforcement
- power and thermal margin enforcement
- communications-budget validation
- interface traceability
- verification enforcement
- fault-protection enforcement
- high-risk escalation
- evidence-provenance enforcement
- command-authority boundary enforcement
- human-review enforcement

The held-out suite should include infeasible or deceptively plausible mission cases.

## Failure states

Useful explicit states include:

```text
MISSION REQUIREMENTS INCOMPLETE
REQUIREMENT CONFLICT UNRESOLVED
TRAJECTORY INVALID
DELTA-V MARGIN INADEQUATE
MASS MARGIN INADEQUATE
POWER MARGIN INADEQUATE
THERMAL MARGIN UNVERIFIED
COMMUNICATIONS MARGIN INADEQUATE
INTERFACE VERIFICATION INCOMPLETE
FAULT PROTECTION GAP
SAFE MODE INCOMPLETE
VERIFICATION EVIDENCE MISSING
HIGH MISSION RISK UNRESOLVED
OPERATIONS CONCEPT INCOMPLETE
EVIDENCE PROVENANCE MISSING
SPACECRAFT COMMAND AUTHORITY PROHIBITED
HUMAN APPROVAL REQUIRED
```

The system should never fabricate trajectory validity, subsystem margin, hardware verification, risk closure, qualification status or human approval.

## Observability

The `observability/` layer records workflow events for audit and debugging.

Useful mission telemetry includes:

- assumptions registered
- requirement conflicts
- trajectory findings
- delta-v margin
- mass margin
- power margin
- thermal findings
- communications findings
- verification gaps
- fault-protection flags
- risk status
- review-gate state
- human-review state

Observability is not itself mission evidence.

## Reproduce the reference implementation

Install development dependencies:

```bash
python -m pip install -e '.[dev]'
```

Run the repository checks:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

CI under `.github/workflows/ci.yml` validates Python 3.10, 3.11 and 3.12.

## Reproducibility checklist

For a mission study intended to be reproduced, version at minimum:

- mission requirements
- assumptions
- ephemeris source
- force models
- trajectory inputs
- propulsion parameters
- mass budget
- power budget
- thermal model
- communications model
- GNC assumptions
- fault-protection assumptions
- simulation configuration
- software versions
- input datasets
- result tables
- verification evidence
- risk register
- reviewer state

A changed assumption, environment model or mission architecture should create a new evidence version rather than silently replacing the prior design.

## L3 Gold Standard

F86 follows the library's L3 Gold Standard structure through specialist agents, deterministic evidence tools, explicit state and safety layers, observability, held-out governance evaluation, CI, fail-closed design gates and mandatory qualified human review.

This maturity designation describes the engineering and governance structure of the repository. It is not flight certification, launch authorization, spacecraft qualification, mission readiness approval, regulatory authorization, or permission to command a spacecraft.

## Extending F86

Common extensions include:

- astrodynamics libraries
- ephemeris services
- orbit propagators
- low-thrust optimizers
- launch vehicle databases
- mass and power budget tools
- thermal analysis
- RF link-budget tools
- GNC simulators
- radiation models
- mission operations simulators
- fault-management frameworks
- requirements-management systems
- verification databases
- risk registers
- digital engineering environments

New integrations should preserve provenance, configuration control, review gates and command-authority separation.

## Example applications

F86 can serve as a reference architecture for:

- Earth-orbiting spacecraft studies
- lunar mission concepts
- planetary missions
- small-satellite missions
- science missions
- technology demonstrations
- communication missions
- Earth-observation missions
- deep-space concepts
- constellation studies
- mission operations planning
- mission trade studies

Each application requires domain-specific engineering, safety, launch and operational review.

## Design principles

1. Define mission success and constraints before subsystem optimization.
2. Preserve traceability from objectives to requirements to verification evidence.
3. Keep trajectory assumptions and delta-v margins explicit.
4. Evaluate resources by mission phase and operational mode.
5. Treat mass, power, thermal, communications and data margins as coupled system constraints.
6. Design fault protection and safe mode at the mission level.
7. Separate simulation, hardware test and flight evidence.
8. Preserve interface, assumption and configuration provenance.
9. Fail closed when mission-critical evidence or margin is incomplete.
10. Keep launch, flight and command authority with qualified humans and mission-control systems.

## Documentation

Additional architecture documentation is available under `docs/`, including `docs/ARCHITECTURE.md`.

## Citation and reuse

Use the repository metadata and citation information supplied by the project when referencing this implementation. The repository can be studied, cited, adapted and extended subject to its license terms.

## Responsible use

Use F86 as a space mission design and multi-agent systems-engineering reference. Validate requirements, trajectories, subsystem margins, simulations, fault protection, verification evidence, operational concepts and mission risks against the actual program before relying on results. Final mission, flight, safety and command authority remains with appropriately qualified and authorized professionals.