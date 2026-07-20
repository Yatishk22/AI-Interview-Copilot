from typing import TypedDict
from langgraph.graph import StateGraph, END
from backend.app.agents.resume_agent import ResumeAgent

class GraphState(TypedDict):
    resume_text: str
    resume_analysis: dict
    questions: list
    current_question: int
    responses: list
    report: str

resume_agent = ResumeAgent()

def resume_node(state: GraphState):

    print("\n========== Resume Node ==========")
    resume_analysis = resume_agent.analyze_resume(state["resume_text"])
    state["resume_analysis"] = resume_analysis
    print("Resume analysis completed.")
    return state

workflow = StateGraph(GraphState)
workflow.add_node("resume_node",resume_node)

workflow.set_entry_point("resume_node")
workflow.add_edge("resume_node",END)

graph = workflow.compile()