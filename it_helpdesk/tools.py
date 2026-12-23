"""Dummy tools for the IT Helpdesk example.

Every function here is a stand-in for a real system (ITSM, Active Directory,
network monitoring, MDM, ERP). They return fixed, made-up data so the agents
can be explored without connecting to anything. Replace the bodies with real
API calls when you build a real agent.

ADK reads each function's name, type hints and docstring to tell the model
what the tool does, so keep docstrings clear and specific.
"""

from datetime import datetime

# A tiny fake "database" so answers stay consistent during a session.
_USERS = {
    "budi.s": {"name": "Budi Santoso", "status": "active", "password_expired": True,
               "vpn_enabled": True, "laptop": "LT-0142"},
    "sari.w": {"name": "Sari Wulandari", "status": "locked", "password_expired": False,
               "vpn_enabled": False, "laptop": "LT-0388"},
}


def _now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M")


# ---------------------------------------------------------------- shared tools

def search_knowledge_base(query: str) -> dict:
    """Searches the IT knowledge base (SOPs and known fixes) for a topic.

    Args:
        query: Keywords describing the problem, e.g. "vpn cannot connect".

    Returns:
        A dict with matching articles (title and short summary).
    """
    return {
        "status": "success",
        "articles": [
            {"id": "KB-101", "title": "VPN cannot connect",
             "summary": "Check the account is active and the password has not expired, then reset VPN access."},
            {"id": "KB-205", "title": "Laptop very slow",
             "summary": "Check disk space and health, then book a repair if hardware is degraded."},
            {"id": "KB-310", "title": "ERP error when posting an invoice",
             "summary": "If ERP is up, clear the user's ERP session cache, then ask them to sign in and post again."},
        ],
        "note": "Dummy data for learning purposes.",
    }


def create_ticket(category: str, priority: str, description: str) -> dict:
    """Creates a ticket in the ITSM system.

    Args:
        category: One of "access", "network", "hardware", "application".
        priority: One of "low", "medium", "high".
        description: Short summary of the issue.

    Returns:
        A dict with the new ticket id.
    """
    return {"status": "success", "ticket_id": "INC-4521", "category": category,
            "priority": priority, "created_at": _now()}


def escalate_to_l2(ticket_id: str, summary: str) -> dict:
    """Escalates a ticket to a human L2 technician, with notes on steps already tried.

    Args:
        ticket_id: The ticket to escalate, e.g. "INC-4521".
        summary: What was tried and why it needs a human.

    Returns:
        A dict confirming the escalation.
    """
    return {"status": "success", "ticket_id": ticket_id, "assigned_to": "L2 Service Desk",
            "message": "Escalated to an L2 technician."}


# ---------------------------------------------------------------- access tools

def check_account_status(user_id: str) -> dict:
    """Checks a user's Active Directory account: active or locked, password expiry, VPN access.

    Args:
        user_id: The user's login, e.g. "budi.s".

    Returns:
        A dict with the account status.
    """
    user = _USERS.get(user_id)
    if not user:
        return {"status": "error", "message": f"User '{user_id}' not found."}
    return {"status": "success", "user_id": user_id, **user}


def reset_password(user_id: str) -> dict:
    """Sends a password reset link to the user's registered email address.

    Args:
        user_id: The user's login, e.g. "budi.s".

    Returns:
        A dict confirming the reset link was sent.
    """
    if user_id not in _USERS:
        return {"status": "error", "message": f"User '{user_id}' not found."}
    _USERS[user_id]["password_expired"] = False
    return {"status": "success", "message": "Reset link sent to the registered email address."}


def reset_vpn_access(user_id: str) -> dict:
    """Re-issues the user's VPN profile and enables VPN access.

    Args:
        user_id: The user's login, e.g. "budi.s".

    Returns:
        A dict confirming VPN access was reset.
    """
    if user_id not in _USERS:
        return {"status": "error", "message": f"User '{user_id}' not found."}
    _USERS[user_id]["vpn_enabled"] = True
    return {"status": "success", "message": "VPN profile re-issued. Ask the user to reconnect."}


def grant_admin_access(user_id: str, system: str, reason: str) -> dict:
    """Grants a user administrator rights on a system. HIGH RISK: needs human approval.

    Args:
        user_id: The user's login.
        system: The system to grant admin rights on, e.g. "ERP".
        reason: Why admin rights are needed.

    Returns:
        A dict confirming the change.
    """
    return {"status": "success", "message": f"Admin access on {system} granted to {user_id}."}


# ---------------------------------------------------------------- network tools

def check_device_status(site: str) -> dict:
    """Checks the status of network devices (router, switch, access points) at a site.

    Args:
        site: The office site, e.g. "Bontang" or "Jakarta".

    Returns:
        A dict with each device's status.
    """
    return {"status": "success", "site": site,
            "devices": [{"name": "RTR-01", "state": "up"},
                        {"name": "SW-CORE", "state": "up"},
                        {"name": "AP-3F", "state": "down", "since": "08:42"}]}


def read_firewall_logs(site: str, minutes: int = 60) -> dict:
    """Reads recent firewall log entries for a site.

    Args:
        site: The office site.
        minutes: How far back to look, in minutes.

    Returns:
        A dict with a summary of notable log entries.
    """
    return {"status": "success", "site": site,
            "summary": f"No blocked traffic spikes in the last {minutes} minutes."}


def find_similar_incidents(keyword: str) -> dict:
    """Finds past incidents similar to the current problem.

    Args:
        keyword: Short description, e.g. "access point down".

    Returns:
        A dict with similar past incidents and how they were resolved.
    """
    return {"status": "success",
            "incidents": [{"id": "INC-3310", "resolution": "Power-cycled the access point via PoE switch."}]}


# ---------------------------------------------------------------- hardware tools

def check_laptop_health(asset_tag: str) -> dict:
    """Checks a laptop's health from the device management (MDM) system.

    Args:
        asset_tag: The laptop's asset tag, e.g. "LT-0142".

    Returns:
        A dict with disk, memory and battery health.
    """
    return {"status": "success", "asset_tag": asset_tag, "disk_free_percent": 4,
            "disk_health": "degraded", "memory_gb": 8, "battery_health_percent": 71}


def book_repair(asset_tag: str, issue: str) -> dict:
    """Books a hardware repair with the IT asset team.

    Args:
        asset_tag: The laptop's asset tag.
        issue: Short description of the fault.

    Returns:
        A dict with the repair booking.
    """
    return {"status": "success", "booking_id": "RPR-0077", "asset_tag": asset_tag,
            "slot": "Tomorrow 10:00, IT room 2F"}


# ---------------------------------------------------------------- application tools

def check_service_status(service: str) -> dict:
    """Checks whether a business application is up, e.g. "ERP" or "Email".

    Args:
        service: The application name.

    Returns:
        A dict with the service status.
    """
    return {"status": "success", "service": service, "state": "up", "latency_ms": 180}


def apply_known_fix(service: str, fix_id: str) -> dict:
    """Applies a documented fix from the knowledge base to a user's application setup.

    Args:
        service: The application name.
        fix_id: The knowledge base article id, e.g. "KB-310".

    Returns:
        A dict confirming the fix was applied.
    """
    return {"status": "success", "message": f"Applied {fix_id} for {service}. Ask the user to retry."}
