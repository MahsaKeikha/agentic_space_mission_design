from AGENTS.mission_requirements_agent import run as a
from AGENTS.trajectory_agent import run as b
from AGENTS.systems_agent import run as c
from AGENTS.risk_agent import run as d
from AGENTS.reviewer_agent import run as e

def run(x:dict)->dict:return {"system":"F86","outputs":[a(x),b(x),c(x),d(x),e(x)],"human_review_required":True}
