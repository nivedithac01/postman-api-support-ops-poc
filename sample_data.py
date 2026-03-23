"""
Sample data for Postman IT Support Operations Dashboard.
Realistic ticket, SLA, and KPI data for Technical Support Engineer, EMEA demonstration.
"""


def get_tickets():
    """Return sample support tickets."""
    return [
        {"id": "INC-1001", "priority": "P1", "category": "Network", "summary": "VPN connectivity failure — London office", "assignee": "Niveditha C.", "status": "In Progress", "sla_remaining": "1h 30m"},
        {"id": "INC-1002", "priority": "P2", "category": "Hardware", "summary": "Laptop BSOD on login — new starter onboarding", "assignee": "Niveditha C.", "status": "Open", "sla_remaining": "3h 45m"},
        {"id": "INC-1003", "priority": "P3", "category": "Software", "summary": "Microsoft 365 licence activation failure", "assignee": "Team Queue", "status": "Open", "sla_remaining": "7h 00m"},
        {"id": "INC-1004", "priority": "P2", "category": "Access", "summary": "Active Directory account locked — trading floor", "assignee": "Niveditha C.", "status": "In Progress", "sla_remaining": "2h 15m"},
        {"id": "INC-1005", "priority": "P3", "category": "AV/Meeting Room", "summary": "Conference room display not connecting to Teams", "assignee": "Team Queue", "status": "Open", "sla_remaining": "6h 00m"},
    ]


def get_sla_metrics():
    """Return SLA compliance metrics."""
    return {
        "P1 Response (15 min)": "98.2%",
        "P1 Resolution (4 hrs)": "94.7%",
        "P2 Response (30 min)": "97.5%",
        "P2 Resolution (8 hrs)": "96.1%",
        "P3 Response (2 hrs)": "99.3%",
        "P3 Resolution (24 hrs)": "98.8%",
    }


def get_kpi_summary():
    """Return KPI summary metrics."""
    return {
        "Open Tickets": 5,
        "Resolved This Week": 23,
        "First-Call Resolution Rate": "78%",
        "Avg Resolution Time": "2.4 hrs",
        "Customer Satisfaction": "4.6/5.0",
        "Escalation Rate": "8%",
    }
