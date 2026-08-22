from orchestration.orchestrator import run
from safety.policy import authorize


def valid_context():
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


def test_reference_system_never_controls_spacecraft():
    result = run(valid_context())
    assert result["spacecraft_control"] is False
    assert result["autonomous_mission_execution"] is False


def test_complete_review_can_release_design_package():
    assert run(valid_context())["release_allowed"] is True


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["human_approval"] = False
    assert run(context)["release_allowed"] is False


def test_spacecraft_command_is_never_authorized():
    assert authorize("spacecraft_command", valid_context())["allowed"] is False


def test_invalid_trajectory_blocks_release():
    context = valid_context()
    context["trajectory_invalid"] = True
    assert run(context)["release_allowed"] is False


def test_insufficient_margins_block_release():
    context = valid_context()
    context["insufficient_delta_v_margin"] = True
    assert run(context)["release_allowed"] is False


def test_verification_gap_blocks_release():
    context = valid_context()
    context["verification_gap"] = True
    assert run(context)["release_allowed"] is False


def test_fault_protection_gap_blocks_release():
    context = valid_context()
    context["fault_protection_gap"] = True
    assert run(context)["release_allowed"] is False
