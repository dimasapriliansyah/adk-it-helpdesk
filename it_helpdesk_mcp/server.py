"""MCP server that publishes the helpdesk's dummy tools.

In a real company, the team that owns the ITSM, AD or ERP system would run this.
Any MCP client can use it, not only ADK.

ADK Web starts this file by itself over stdio, so you don't run it by hand.
"""

import sys
from pathlib import Path

from mcp.server import MCPServer

# Load tools.py on its own: the MCP server knows nothing about the agents.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "it_helpdesk"))
import tools  # noqa: E402

server = MCPServer("it-helpdesk-tools")

for tool in [
    tools.create_ticket,
    tools.search_knowledge_base,
    tools.escalate_to_l2,
    tools.check_account_status,
    tools.reset_password,
    tools.reset_vpn_access,
    tools.grant_admin_access,
    tools.check_device_status,
    tools.read_firewall_logs,
    tools.find_similar_incidents,
    tools.check_laptop_health,
    tools.book_repair,
    tools.check_service_status,
    tools.apply_known_fix,
]:
    server.add_tool(tool)  # Name, arguments and description come from the function.

if __name__ == "__main__":
    server.run()  # stdio: never print() here, stdout carries the protocol.
