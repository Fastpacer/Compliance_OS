from typing import TypedDict

from langgraph.graph import StateGraph, END

from app.agents.retrieval_agent import RetrievalAgent
from app.agents.compliance_agent import ComplianceAgent
from app.agents.risk_agent import RiskAgent
from app.agents.report_agent import ReportAgent


class ComplianceState(TypedDict):

    query: str

    retrieved_chunks: list

    compliance_analysis: str

    risk_assessment: str

    final_report: dict


def retrieval_node(state: ComplianceState):

    retrieval_agent = RetrievalAgent()

    retrieved_chunks = retrieval_agent.retrieve_context(
        state["query"]
    )

    state["retrieved_chunks"] = retrieved_chunks

    return state


def compliance_node(state: ComplianceState):

    compliance_agent = ComplianceAgent()

    analysis = compliance_agent.analyze(
        query=state["query"],
        context=state["retrieved_chunks"]
    )

    state["compliance_analysis"] = analysis

    return state


def risk_node(state: ComplianceState):

    risk_agent = RiskAgent()

    risk = risk_agent.assess_risk(
        query=state["query"],
        compliance_analysis=state["compliance_analysis"]
    )

    state["risk_assessment"] = risk

    return state


def report_node(state: ComplianceState):

    report_agent = ReportAgent()

    report = report_agent.generate_report(
        query=state["query"],
        retrieved_chunks=state["retrieved_chunks"],
        compliance_analysis=state["compliance_analysis"],
        risk_assessment=state["risk_assessment"]
    )

    state["final_report"] = report

    return state


workflow = StateGraph(ComplianceState)

workflow.add_node(
    "retrieval_agent",
    retrieval_node
)

workflow.add_node(
    "compliance_agent",
    compliance_node
)

workflow.add_node(
    "risk_agent",
    risk_node
)

workflow.add_node(
    "report_agent",
    report_node
)

workflow.set_entry_point(
    "retrieval_agent"
)

workflow.add_edge(
    "retrieval_agent",
    "compliance_agent"
)

workflow.add_edge(
    "compliance_agent",
    "risk_agent"
)

workflow.add_edge(
    "risk_agent",
    "report_agent"
)

workflow.add_edge(
    "report_agent",
    END
)

compliance_workflow = workflow.compile()