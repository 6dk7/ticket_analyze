import csv
import json
from models import TicketRecord


def load_tickets_from_csv(path: str) -> list[TicketRecord]:
    tickets = []

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            ticket = TicketRecord(
                ticket_id=str(row["id"]),
                subject=row["subject"],
                body=row["body"]
            )
            tickets.append(ticket)

    return tickets


def save_tickets_to_json(path: str, tickets: list[TicketRecord]) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(
            [ticket.model_dump() for ticket in tickets],
            file,
            indent=4,
            ensure_ascii=False
        )