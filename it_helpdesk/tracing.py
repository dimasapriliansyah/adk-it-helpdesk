"""Optional observability: send agent traces to Langfuse.

Tracing turns on only when the Langfuse keys are set in it_helpdesk/.env, so the
demo also runs without Langfuse. ADK Web's own Trace tab keeps working.

Traces contain the full prompts, tool arguments and tool results. Think about
masking personal data before you do this in a real helpdesk.
"""

import os


def setup_tracing() -> bool:
    """Connects ADK to Langfuse. Returns True if tracing is on."""
    if not (os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY")):
        return False

    from langfuse import get_client
    from openinference.instrumentation.google_adk import GoogleADKInstrumentor

    get_client()  # Registers the exporter; reads LANGFUSE_* from the environment.
    GoogleADKInstrumentor().instrument()  # Safe to call twice.
    return True
