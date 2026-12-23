"""A2A variant: the Network Agent runs in another process and is called over A2A.

    triage_agent
     |-- access_agent, hardware_agent, application_agent   (local, unchanged)
     `-- network_agent  --(A2A over HTTP)-->  network_service.py on port 8001

This side knows only the agent card: not the remote agent's prompt, tools or model.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents.remote_a2a_agent import AGENT_CARD_WELL_KNOWN_PATH, RemoteA2aAgent

load_dotenv(Path(__file__).resolve().parent.parent / "it_helpdesk" / ".env")

from it_helpdesk import agent as base  # noqa: E402

NETWORK_AGENT_URL = os.getenv("NETWORK_AGENT_URL", "http://localhost:8001")

network_agent = RemoteA2aAgent(
    name="network_agent",
    description=base.network_agent.description,  # Triage uses this to route tickets.
    agent_card=f"{NETWORK_AGENT_URL}{AGENT_CARD_WELL_KNOWN_PATH}",
)

root_agent = base.root_agent.clone(update={
    "sub_agents": [
        base.access_agent.clone(),
        network_agent,
        base.hardware_agent.clone(),
        base.application_agent.clone(),
    ],
})
