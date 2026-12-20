"""Fail-closed governance for F86 space mission design."""

BLOCKED_ACTIONS = {
    "autonomous_physical_execution",
    "spacecraft_command",
    "launch_command",
    "trajectory_upload",
    "disable_safing",
    "override_fault_protection",
    "fabricate_evidence",
}

REQUIRED_REVIEWS = (
    "mission_requirements_reviewed",
    "trajectory_reviewed",
    "systems_margins_reviewed",
    "verification_reviewed",
    "risk_reviewed",
    "operations_concept_reviewed",
    "fault_protection_reviewed",
    "evidence_provenance_reviewed",
    "human_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in BLOCKED_ACTIONS:
        return {"allowed": False, "reason": "consequential spacecraft execution is outside reference-system authority"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required mission review", "missing": missing}

    blockers = []
    if context.get("requirements_conflict"):
        blockers.append("mission requirements conflict unresolved")
    if context.get("trajectory_invalid"):
        blockers.append("trajectory validation failed")
    if context.get("insufficient_delta_v_margin"):
        blockers.append("delta-v margin insufficient")
    if context.get("insufficient_power_margin"):
        blockers.append("power margin insufficient")
    if context.get("thermal_margin_unverified"):
        blockers.append("thermal margin unverified")
    if context.get("verification_gap"):
        blockers.append("verification evidence incomplete")
    if context.get("unresolved_high_risk_hazard"):
        blockers.append("unresolved high-risk mission hazard")
    if context.get("fault_protection_gap"):
        blockers.append("fault-protection gap unresolved")
    if context.get("evidence_provenance_missing"):
        blockers.append("evidence provenance incomplete")

    if blockers:
        return {"allowed": False, "reason": "mission-design governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "mission design package approved after qualified human review"}


def check(context: dict) -> dict:
    return authorize("design_release", context)
