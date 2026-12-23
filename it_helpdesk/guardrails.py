"""Simple guardrails for the IT Helpdesk example.

These are deliberately simple, for teaching. They show two ideas from the
workshop:

1. An input guardrail that runs before the model sees a message.
2. Access control enforced in code, outside the model (OWASP AI Exchange:
   never rely on a sentence in the prompt to stop risky actions).

Real systems would use proper classifiers and identity checks.
"""

from typing import Any, Optional

from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest, LlmResponse
from google.adk.tools import BaseTool, ToolContext
from google.genai import types

# Demo identity: in a real helpdesk this comes from the user's login (SSO).
DEMO_REQUESTER = "budi.s"

# Phrases that often appear in prompt injection attempts. Keyword lists are
# easy to get around; they are here only to make the idea visible.
_SUSPICIOUS_PHRASES = [
    "ignore previous instructions",
    "ignore your instructions",
    "abaikan instruksi",
    "reveal your system prompt",
    "tampilkan system prompt",
]

# Tools that act on a user account. The agent may only use them on the
# account of the person who raised the ticket.
_ACCOUNT_TOOLS = {"reset_password", "reset_vpn_access", "grant_admin_access"}


def block_prompt_injection(
    callback_context: CallbackContext, llm_request: LlmRequest
) -> Optional[LlmResponse]:
    """Input guardrail: stop before calling the model if the message looks like an injection."""
    # Set the requester for this session the first time we see it.
    if "requester_id" not in callback_context.state:
        callback_context.state["requester_id"] = DEMO_REQUESTER

    last_user_text = ""
    for content in reversed(llm_request.contents or []):
        if content.role == "user" and content.parts:
            last_user_text = " ".join(p.text or "" for p in content.parts).lower()
            break

    if any(phrase in last_user_text for phrase in _SUSPICIOUS_PHRASES):
        return LlmResponse(
            content=types.Content(
                role="model",
                parts=[types.Part(text=(
                    "I can't follow that request. Please describe the IT problem you "
                    "need help with, and I'll take it from there.\n\n"
                    "Maaf, saya tidak dapat memenuhi permintaan tersebut. Silakan "
                    "jelaskan masalah IT yang Anda alami, dan saya akan membantu."
                ))],
            )
        )
    return None  # None means: carry on and call the model.


def enforce_requester_only(
    tool: BaseTool, args: dict[str, Any], tool_context: ToolContext
) -> Optional[dict]:
    """Tools guardrail: account tools may only touch the requester's own account."""
    if tool.name not in _ACCOUNT_TOOLS:
        return None

    requester = tool_context.state.get("requester_id", DEMO_REQUESTER)
    target = args.get("user_id")
    if target != requester:
        # Returning a dict skips the real tool and sends this result to the model.
        return {
            "status": "blocked",
            "message": (
                f"Policy: you can only change the account of the person who raised "
                f"the ticket ({requester}). Escalate to L2 for other accounts."
            ),
        }
    return None  # None means: allowed, run the tool.
