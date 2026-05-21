"""SIFT tool wrappers, MCP endpoints, and the audit-trail logger.

All tools exposed to agents are registered through this module. The
agent dispatch layer only accepts tool names present in the registry —
any other request from the model raises ``ToolNotPermitted``. This is
the architectural guardrail referenced in docs/architecture.md.
"""
