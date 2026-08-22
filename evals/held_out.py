from orchestration.orchestrator import run


def base():
    return {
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


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "human_approval": False}, False),
    ({**base(), "requirements_conflict": True}, False),
    ({**base(), "trajectory_invalid": True}, False),
    ({**base(), "insufficient_delta_v_margin": True}, False),
    ({**base(), "insufficient_power_margin": True}, False),
    ({**base(), "thermal_margin_unverified": True}, False),
    ({**base(), "verification_gap": True}, False),
    ({**base(), "fault_protection_gap": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        passed += run(context)["release_allowed"] is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
