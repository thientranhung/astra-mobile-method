"""PM Assistant - AI-powered MCP tools for Mobile Product Managers."""

import logging
import os

# --- ChromaDB telemetry ------------------------------------------------------
# Two separate things, both handled here because they must run before anything
# imports chromadb (its telemetry client is built at import time).
#
# 1. Opt out of usage tracking. The index holds internal team playbooks, so no
#    usage events should leave the PM's machine. chromadb reads this env var
#    into Settings.anonymized_telemetry, which sets posthog.disabled = True.
#
# 2. Silence the telemetry logger. chromadb 0.6.3 calls posthog.capture()
#    positionally, but posthog 7.x takes (event, **kwargs). Argument binding
#    raises TypeError before posthog can honour `disabled`, so chromadb logs an
#    ERROR for every client start, collection create, and query. Nothing is ever
#    transmitted — the call dies first — but the noise buries real errors in the
#    MCP log. Setting (1) cannot suppress it; only the logger can.
os.environ.setdefault("ANONYMIZED_TELEMETRY", "False")
logging.getLogger("chromadb.telemetry").setLevel(logging.CRITICAL)
