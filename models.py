from pydantic import BaseModel, Field
from typing import List


class TicketCategory(BaseModel):
    department: str = Field(description="Billing / Technical / Account / Other")
    urgency: str = Field(description="Critical / High / Normal / Low")


class TicketSummary(BaseModel):
    issue_summary: str
    root_cause: str
    suggested_action: str
    sentiment: str = Field(description="Angry / Neutral / Satisfied")


class TicketRecord(BaseModel):
    ticket_id: str
    subject: str
    body: str
    department: str = ""
    urgency: str = ""
    issue_summary: str = ""
    root_cause: str = ""
    suggested_action: str = ""
    sentiment: str = ""


class AgentState(BaseModel):
    input_path: str
    output_path: str
    raw_tickets: List[TicketRecord] = Field(default_factory=list)
    classified_tickets: List[TicketRecord] = Field(default_factory=list)
    analyzed_tickets: List[TicketRecord] = Field(default_factory=list)
    errors: List[str] = Field(default_factory=list)