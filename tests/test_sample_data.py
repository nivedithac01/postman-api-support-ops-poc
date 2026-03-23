"""Tests for sample data integrity."""

from sample_data import get_tickets, get_sla_metrics, get_kpi_summary


def test_tickets_not_empty():
    tickets = get_tickets()
    assert len(tickets) > 0, "Should have at least one ticket"


def test_ticket_structure():
    tickets = get_tickets()
    required_keys = {"id", "priority", "category", "summary", "assignee", "status"}
    for ticket in tickets:
        assert required_keys.issubset(ticket.keys()), f"Ticket {ticket.get('id', '?')} missing keys"


def test_sla_metrics_coverage():
    sla = get_sla_metrics()
    assert len(sla) >= 3, "Should have at least 3 SLA metrics"
    for key, value in sla.items():
        assert "%" in str(value), f"SLA metric {key} should be a percentage"


def test_kpi_summary():
    kpis = get_kpi_summary()
    assert "Open Tickets" in kpis
    assert isinstance(kpis["Open Tickets"], int)
