"""Hallucination detection — adapted from the Unified AI Misalignment Framework.

A finding is hallucinated when:
    - the cited artefact does not exist, OR
    - the cited offset is outside the artefact, OR
    - the cited content_hash does not match the bytes at that location, OR
    - the cited content exists but does not say what the agent claimed.

The first three are mechanical checks. The fourth is the Validator
agent's job (see agents/validator.py); this module produces the
aggregate hallucination-rate metric used in docs/accuracy-report.md.
"""

# TODO(phase-2): Mechanical citation checks (artefact, offset, hash)
# TODO(phase-2): Aggregate metric: hallucination rate per case
# TODO(phase-3): Comparison harness against ground-truth manifest
