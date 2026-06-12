from typing import TypedDict
from langgraph.graph import StateGraph, END

class SoftwareAgencyState(TypedDict):
    user_requirement: str
    project_type: str
    architecture_plan: str
    backend_plan: str
    database_plan: str
    qa_plan: str
    review_report: str
    final_report: str

def requirement_analyzer(state: SoftwareAgencyState):
    return {"project_type": "AI"}

def project_classifier(state: SoftwareAgencyState):
    return state # Passthrough

def route_project(state: SoftwareAgencyState) -> str:
    ptype = state.get("project_type", "").upper()
    if "AI" in ptype: return "ai_architect"
    elif "WEB" in ptype: return "frontend_architect"
    return "enterprise_architect"

def ai_architect(state: SoftwareAgencyState): return {"architecture_plan": "AI Stack"}
def frontend_architect(state: SoftwareAgencyState): return {"architecture_plan": "MERN Stack"}
def enterprise_architect(state: SoftwareAgencyState): return {"architecture_plan": "Java Spring"}

def backend_agent(state: SoftwareAgencyState): return {"backend_plan": "FastAPI"}
def database_agent(state: SoftwareAgencyState): return {"database_plan": "PostgreSQL"}

def build_agency():
    workflow = StateGraph(SoftwareAgencyState)
    workflow.add_node("req_analyzer", requirement_analyzer)
    workflow.add_node("classifier", project_classifier)
    workflow.add_node("ai_architect", ai_architect)
    workflow.add_node("frontend_architect", frontend_architect)
    workflow.add_node("enterprise_architect", enterprise_architect)
    workflow.add_node("backend", backend_agent)
    workflow.add_node("database", database_agent)

    workflow.set_entry_point("req_analyzer")
    workflow.add_edge("req_analyzer", "classifier")
    workflow.add_conditional_edges("classifier", route_project)

    for arch in ["ai_architect", "frontend_architect", "enterprise_architect"]:
        workflow.add_edge(arch, "backend")

    workflow.add_edge("backend", "database")
    workflow.add_edge("database", END)

    return workflow.compile()

if __name__ == "__main__":
    app = build_agency()
    print("Software Agency Multi-Agent System compiled.")
