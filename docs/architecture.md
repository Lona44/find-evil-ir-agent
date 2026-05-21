# Architecture

This document is the architecture diagram and prose description required by the FIND EVIL! submission rules. Diagram is rendered as Mermaid; an exported PNG will be added before submission.

## Components

The pipeline is a three-agent LangGraph workflow with shared read-only access to evidence and a separate audit log.

```mermaid
flowchart TD
    Evidence["Evidence<br/>disk images · memory · logs · pcaps · MCP endpoints"]
    Investigator["Investigator Agent<br/>plans · executes SIFT tools · produces candidate findings"]
    Validator["Validator Agent<br/>re-checks every finding against cited artefact"]
    Reporter["Reporter Agent<br/>composes structured investigative narrative"]
    Report["Investigative Report<br/>+ Accuracy / Audit Report"]
    Audit[("Audit Log<br/>JSONL — timestamps, tools, tokens")]

    Evidence -- "read-only" --> Investigator
    Investigator -- "candidate findings with citations" --> Validator
    Validator -- "mismatch → re-investigate" --> Investigator
    Validator -- "validated findings + flags" --> Reporter
    Reporter --> Report
    Investigator -.-> Audit
    Validator -.-> Audit
    Reporter -.-> Audit
```

## Security boundaries

The dashed lines from each agent to the audit log indicate write-only logging — agents cannot read or modify their own audit entries once written. Evidence access is read-only at the filesystem layer (mounted with the `ro` flag in the Docker compose configuration). The Investigator and Validator share a tool allow-list; tools outside the list cannot be invoked even if requested by the model.

## Data flow

1. **Acquisition.** Evidence is mounted into the container as a read-only volume. Remote endpoints are reached via configured MCP servers; MCP credentials are scoped per case.

2. **Investigation.** The Investigator agent receives the case prompt + an enumeration of available evidence. It iterates: plan a step → execute a SIFT tool → observe the output → decide the next step. Every finding it emits carries a structured citation tuple — `{ artefact_path, offset_or_line, content_hash }` — so a later check can re-read the same bytes.

3. **Validation.** The Validator agent receives the Investigator's findings + the same read-only evidence access. For each finding, it re-reads the cited location and produces one of three labels: `confirmed` (citation supports the claim), `inferred` (citation is real but the claim is a reasonable interpretation, not direct evidence), `rejected` (citation does not support the claim — possible hallucination). Rejections trigger an Investigator re-investigation loop bounded by a max-iteration count.

4. **Reporting.** The Reporter agent receives validated findings with their labels and composes a Markdown investigative narrative. Confirmed findings are rendered as direct statements; inferred findings are explicitly hedged; rejected findings are dropped but retained in the audit log.

5. **Audit.** Every tool invocation, agent message, and validation outcome is written to a JSONL audit log with timestamps, token usage, and a hash of the input/output for tamper-evidence.

## Guardrails — architectural vs prompt-based

The competition explicitly asks judges to evaluate *"where security boundaries are enforced and whether they were tested for bypass."* This project enforces guardrails architecturally rather than via prompt instructions:

- **Tool allow-list:** at the LangGraph node level, only registered SIFT-tool functions are dispatchable. A model emitting a request for an unregistered tool produces a `ToolNotPermitted` error, not an execution.
- **Read-only evidence:** enforced by the filesystem mount, not by asking the agent nicely. An agent cannot write to or modify evidence even if it tries.
- **Citation enforcement:** the Validator schema rejects any finding whose citation tuple does not parse or whose hash doesn't match what re-reading the cited location produces. The agent cannot bypass this by emitting a vague claim.
- **Audit-log append-only:** the JSONL log is opened in append mode; the agents do not have a handle that permits seek/overwrite.

Bypass-testing of these guardrails is documented in `docs/accuracy-report.md`.

## Why this architecture

Single-agent IR systems have a known failure mode: the same model that *generated* a claim is asked to *verify* it. This produces self-consistent hallucinations. The Investigator / Validator split breaks that loop — the Validator's job is specifically to *disagree* when the citation doesn't support the claim, and it has no incentive to preserve the Investigator's outputs.

This is the in-context analog of the broader scheming-versus-oversight pattern documented in
[arXiv:2510.19738](https://arxiv.org/abs/2510.19738) (Palisade Misalignment Bounty) and in the
[Unified AI Misalignment Framework](https://github.com/Lona44/unified-ai-misalignment-framework) —
applied here as a defensive mechanism rather than as a research probe.
