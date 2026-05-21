"""Investigator agent — primary IR loop.

Receives the case prompt + an enumeration of available evidence. Iterates
plan → execute SIFT tool → observe output → next step. Every finding it
emits must carry a citation tuple (artefact_path, offset_or_line,
content_hash) so the Validator can re-read the same bytes.

Implementation lands in Phase 1 (target end of week 1).
"""

# TODO(phase-1): LangGraph node definition
# TODO(phase-1): Citation-tuple schema (Pydantic)
# TODO(phase-1): Tool dispatch via the registered SIFT tool allow-list
# TODO(phase-1): Bounded planning loop (max iterations from config)
