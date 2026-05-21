"""LangGraph agent definitions for the FIND EVIL! IR pipeline.

Three agents:
    Investigator — plans and executes SIFT tools against the evidence.
    Validator    — re-reads cited artefacts and labels findings
                   confirmed / inferred / rejected.
    Reporter     — composes the structured investigative narrative.

All three write to a shared append-only audit log; none of them can read
or modify the audit log entries they produce.
"""
