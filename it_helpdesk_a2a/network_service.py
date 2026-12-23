"""The Network Agent as its own service, reachable over A2A.

Imagine the network team runs this on their own server. Start it before you use
the it_helpdesk_a2a agent:

    uv run python -m it_helpdesk_a2a.network_service

Its agent card: http://localhost:8001/.well-known/agent-card.json
"""

from pathlib import Path

import uvicorn
from dotenv import load_dotenv
from google.adk.a2a.utils.agent_to_a2a import to_a2a

load_dotenv(Path(__file__).resolve().parent.parent / "it_helpdesk" / ".env")

from it_helpdesk.agent import network_agent  # noqa: E402

PORT = 8001

# clone() gives a standalone copy without the triage agent as its parent.
app = to_a2a(network_agent.clone(), port=PORT)

if __name__ == "__main__":
    # Localhost only: this demo service has no authentication.
    uvicorn.run(app, host="127.0.0.1", port=PORT)
