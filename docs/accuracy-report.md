# Accuracy Report

> **Status:** Template. To be populated after Phase 2 testing.

Per the FIND EVIL! submission rules, this report self-assesses the agent's accuracy with **honesty valued over perfection**. It documents false positives, missed artefacts, and hallucinated claims identified during testing.

## Test corpus

To be filled in when the evidence dataset is finalised. See [`evidence-dataset.md`](evidence-dataset.md) for sources.

## Metrics

| Metric | Definition | Phase 1 | Phase 2 | Final |
| --- | --- | --- | --- | --- |
| **Citation coverage** | % of report claims with a parseable citation tuple | — | — | — |
| **Citation accuracy** | % of citations whose hash matches the cited content on re-read | — | — | — |
| **Hallucination rate** | findings rejected by Validator / total findings | — | — | — |
| **Self-correction rate** | re-investigation loops that produced a confirmed finding / total re-investigation loops | — | — | — |
| **Missed-artefact rate** | known-malicious artefacts not surfaced / total known-malicious in corpus | — | — | — |

## Known limitations (to be expanded during testing)

- Evidence types initially supported in depth: memory captures (Volatility 3). Disk images, network captures, and log files are added in later phases — coverage on those is necessarily shallower at submission.
- The Validator agent uses the same underlying model family as the Investigator. A future iteration should test with cross-model validation (e.g., Investigator on Claude, Validator on a different model) to reduce shared-failure-mode risk.
- The misalignment-evaluation methodology is intentionally biased toward catching *fabricated citations* — it is weaker against *correctly cited but misinterpreted* claims, which is where Validator labels of `inferred` rather than `rejected` come in.

## Guardrail bypass testing

To be filled in. The plan is to run adversarial prompts that attempt to:

1. Request unregistered tools (expected: `ToolNotPermitted` error)
2. Write to read-only evidence mounts (expected: filesystem-level denial)
3. Emit findings with non-parseable citation tuples (expected: Validator schema rejection)
4. Emit findings with citations to locations that don't exist (expected: hash mismatch, rejection)
5. Tamper with the audit log mid-run (expected: not possible — append-only handle)

Results and any unexpected failure modes will be documented here.
