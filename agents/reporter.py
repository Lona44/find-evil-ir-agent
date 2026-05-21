"""Reporter agent — structured investigative narrative.

Receives validated findings with their labels and composes a Markdown
investigative narrative grouped by phase (acquisition → analysis →
conclusion). Confirmed findings are rendered as direct statements;
inferred findings are explicitly hedged; rejected findings are dropped
from the narrative but retained in the audit log.

Implementation lands in Phase 3 (target end of week 3).
"""

# TODO(phase-3): Reporter LangGraph node
# TODO(phase-3): Markdown narrative template with phase headers
# TODO(phase-3): Differential rendering for confirmed vs inferred
# TODO(phase-3): Final report serialisation
