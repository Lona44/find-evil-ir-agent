"""SIFT tool wrappers — Volatility 3, Plaso, Sleuthkit, tshark, etc.

Each tool is wrapped as a function that accepts structured arguments and
returns a structured result (with a content hash) so the citation tuple
the agent emits can be re-verified by the Validator.

Implementation lands in Phase 1 (Volatility 3 first; others added as
scenarios demand).
"""

# TODO(phase-1): Volatility 3 wrapper (pslist, pstree, malfind, netscan)
# TODO(phase-2): Plaso / log2timeline wrapper
# TODO(phase-2): Sleuthkit wrapper (fls, icat)
# TODO(phase-3): tshark / Zeek wrapper
# TODO(phase-3): MCP endpoint wrapper for remote evidence
