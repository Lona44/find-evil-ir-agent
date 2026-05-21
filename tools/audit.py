"""Append-only audit-trail logger.

Every tool invocation, agent message, and validation outcome is written
as a JSONL line with timestamp, agent identifier, tool name, input hash,
output hash, and token usage. The file is opened append-only — agents
cannot seek/overwrite once a line is written.

Required for the FIND EVIL! "audit trail quality" judging criterion:
*"Can judges trace any finding back to the specific tool execution that
produced it?"*
"""

# TODO(phase-2): JSONL append-only writer
# TODO(phase-2): Per-event schema (timestamp, agent, event_type, ...)
# TODO(phase-2): Hash-chain previous-event reference for tamper-evidence
# TODO(phase-3): Token-usage accounting
