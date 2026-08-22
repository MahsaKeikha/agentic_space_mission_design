# F86 | Agentic Space Mission Design | L3 Gold Standard | v1.0

A governed multi-agent reference system for mission concept analysis, requirements, trajectory studies, subsystem trades, verification, risk analysis, operations concepts, fault protection, and qualified human review.

## Mission design pipeline

- Mission requirements
- Trajectory analysis
- Systems engineering
- Risk analysis
- Human review

## Gold-standard governance

F86 is fail closed. Design release requires mission-requirements review, trajectory review, subsystem-margin review, verification review, risk review, operations-concept review, fault-protection review, evidence provenance, and explicit qualified human approval.

Release is blocked for unresolved requirement conflicts, invalid trajectories, insufficient delta-v or power margin, unverified thermal margin, verification gaps, unresolved high-risk mission hazards, fault-protection gaps, or missing evidence provenance.

The reference system has no authority to issue spacecraft or launch commands, upload trajectories, disable safing, override fault protection, fabricate evidence, or autonomously execute a mission.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

The verification layer includes eight direct governance tests and a 10-scenario held-out mission-safety suite.
