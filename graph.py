from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI

from models import AgentState, TicketCategory, TicketSummary, TicketRecord
from prompts import CLASSIFICATION_PROMPT, ANALYSIS_PROMPT
from utils import load_tickets_from_csv, save_tickets_to_json

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0
)

classification_llm = llm.with_structured_output(TicketCategory)
analysis_llm = llm.with_structured_output(TicketSummary)


def load_tickets_node(state: AgentState) -> AgentState:
    try:
        tickets = load_tickets_from_csv(state.input_path)
        state.raw_tickets = tickets
    except Exception as e:
        state.errors.append(f"Load error: {str(e)}")
    return state


def classify_tickets_node(state: AgentState) -> AgentState:
    classified = []

    try:
        for ticket in state.raw_tickets:
            result = classification_llm.invoke(
                CLASSIFICATION_PROMPT.format(
                    subject=ticket.subject,
                    body=ticket.body
                )
            )

            updated_ticket = TicketRecord(
                ticket_id=ticket.ticket_id,
                subject=ticket.subject,
                body=ticket.body,
                department=result.department,
                urgency=result.urgency
            )
            classified.append(updated_ticket)

        state.classified_tickets = classified

    except Exception as e:
        state.errors.append(f"Classification error: {str(e)}")

    return state


def analyze_tickets_node(state: AgentState) -> AgentState:
    analyzed = []

    try:
        for ticket in state.classified_tickets:
            result = analysis_llm.invoke(
                ANALYSIS_PROMPT.format(
                    subject=ticket.subject,
                    body=ticket.body,
                    department=ticket.department,
                    urgency=ticket.urgency
                )
            )

            updated_ticket = TicketRecord(
                ticket_id=ticket.ticket_id,
                subject=ticket.subject,
                body=ticket.body,
                department=ticket.department,
                urgency=ticket.urgency,
                issue_summary=result.issue_summary,
                root_cause=result.root_cause,
                suggested_action=result.suggested_action,
                sentiment=result.sentiment
            )
            analyzed.append(updated_ticket)

        state.analyzed_tickets = analyzed

    except Exception as e:
        state.errors.append(f"Analysis error: {str(e)}")

    return state


def save_results_node(state: AgentState) -> AgentState:
    try:
        save_tickets_to_json(state.output_path, state.analyzed_tickets)
    except Exception as e:
        state.errors.append(f"Save error: {str(e)}")
    return state


def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("load_tickets", load_tickets_node)
    builder.add_node("classify_tickets", classify_tickets_node)
    builder.add_node("analyze_tickets", analyze_tickets_node)
    builder.add_node("save_results", save_results_node)

    builder.set_entry_point("load_tickets")
    builder.add_edge("load_tickets", "classify_tickets")
    builder.add_edge("classify_tickets", "analyze_tickets")
    builder.add_edge("analyze_tickets", "save_results")
    builder.add_edge("save_results", END)

    return builder.compile()