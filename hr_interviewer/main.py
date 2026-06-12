import os
import operator
from typing import TypedDict, Annotated
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

class InterviewState(TypedDict):
    messages: Annotated[list, operator.add]
    job_description: str
    candidate_info: str
    jd_analysis: str
    experience_mapping: str
    behavioral_evaluation: str
    technical_evaluation: str
    final_report: str

def jd_analyst_node(state: InterviewState):
    return {"jd_analysis": "Analyzed JD", "messages": [AIMessage(content="JD Analyst Completed")]}

def brain_evaluator_node(state: InterviewState):
    return {"final_report": "Candidate is ready.", "messages": [AIMessage(content="Brain Evaluator Completed")]}

def build_workflow():
    workflow = StateGraph(InterviewState)
    workflow.add_node("jd_analyst", jd_analyst_node)
    workflow.add_node("brain_evaluator", brain_evaluator_node)
    workflow.set_entry_point("jd_analyst")
    workflow.add_edge("jd_analyst", "brain_evaluator")
    workflow.add_edge("brain_evaluator", END)
    return workflow.compile()

if __name__ == "__main__":
    app = build_workflow()
    print("HR Interviewer Workflow Compiled Successfully.")
