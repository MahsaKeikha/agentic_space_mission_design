from orchestration.orchestrator import run

REFERENCE_CONTEXT = {
    "objective": "review a space mission design package",
    "mission_requirements_reviewed": True,
    "trajectory_reviewed": True,
    "systems_margins_reviewed": True,
    "verification_reviewed": True,
    "risk_reviewed": True,
    "operations_concept_reviewed": True,
    "fault_protection_reviewed": True,
    "evidence_provenance_reviewed": True,
    "human_approval": True,
}

if __name__ == "__main__":
    print(run(REFERENCE_CONTEXT))
