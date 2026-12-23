"""MCP variant: the same five agents, but their tools come from an MCP server.

    agent --(MCP)--> server.py --> dummy tools

Only `tools` changes. Instructions, guardrails and routing are the originals
from it_helpdesk/agent.py.
"""

import sys
from pathlib import Path

from dotenv import load_dotenv
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams
from mcp import StdioServerParameters

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / "it_helpdesk" / ".env")  # Reuse the original's API keys.

from it_helpdesk import agent as base  # noqa: E402


def mcp_tools(*names: str, require_confirmation: bool = False) -> McpToolset:
    """Connects to the MCP server and exposes only the named tools (least privilege)."""
    return McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command=sys.executable,
                args=[str(Path(__file__).with_name("server.py"))],
            ),
            timeout=20,
        ),
        tool_filter=list(names),
        require_confirmation=require_confirmation,
    )


access_agent = base.access_agent.clone(update={"tools": [
    mcp_tools("check_account_status", "reset_password", "reset_vpn_access", "escalate_to_l2"),
    # The human approval stays on the agent side; the MCP server doesn't enforce it.
    mcp_tools("grant_admin_access", require_confirmation=True),
]})

network_agent = base.network_agent.clone(update={"tools": [
    mcp_tools("check_device_status", "read_firewall_logs", "find_similar_incidents", "escalate_to_l2"),
]})

hardware_agent = base.hardware_agent.clone(update={"tools": [
    mcp_tools("check_laptop_health", "book_repair", "escalate_to_l2"),
]})

application_agent = base.application_agent.clone(update={"tools": [
    mcp_tools("check_service_status", "search_knowledge_base", "apply_known_fix", "escalate_to_l2"),
]})

root_agent = base.root_agent.clone(update={
    "tools": [mcp_tools("create_ticket", "search_knowledge_base")],
    "sub_agents": [access_agent, network_agent, hardware_agent, application_agent],
})
