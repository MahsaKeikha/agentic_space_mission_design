from AGENTS.mission_requirements_agent import run as mission_requirements
from AGENTS.reviewer_agent import run as reviewer
from AGENTS.risk_agent import run as risk
from AGENTS.systems_agent import run as systems
from AGENTS.trajectory_agent import run as trajectory
from safety.policy import authorize


def run(context: dict) -> dict:
    outputs = [
        mission_requirements(context),
        trajectory(context),
        systems(context),
        risk(context),
        reviewer(context),
    ]
    governance = authorize("design_release", context)
    return {
        "system": "F86",
        "outputs": outputs,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "human_review_required": True,
        "spacecraft_control": False,
        "autonomous_mission_execution": False,
    }
